<?php
/**
 * Shell-free auto-deploy for cPanel accounts without SSH/Terminal.
 *
 * Checks the latest commit on GitHub (branch main). If it changed, downloads the
 * repository zip, and copies its public/ folder into public_html.
 * Only files that this script itself deployed earlier are ever deleted
 * (tracked in a manifest), so other files in public_html are left alone.
 *
 * Cron (every 10 minutes):
 *   /usr/local/bin/php /home/ecopergolaus/deploy/pull.php >/dev/null 2>&1
 * Force a deploy:  php pull.php --force
 */
$REPO   = 'mansoormeraj07/ecopergolaus';
$BRANCH = 'main';
$HOME   = getenv('HOME') ?: dirname(__DIR__);
if (!is_dir($HOME . '/public_html')) $HOME = dirname(__DIR__);
$WEB    = $HOME . '/public_html';
$STATE  = $HOME . '/deploy/state.json';
$LOG    = $HOME . '/logs/ecopergola-deploy.log';
$force  = in_array('--force', $argv ?? [], true);

if (PHP_SAPI !== 'cli') { http_response_code(403); exit; }
@mkdir(dirname($LOG), 0755, true);
function logm($m) { global $LOG; file_put_contents($LOG, date('Y-m-d H:i:s') . " $m\n", FILE_APPEND); }
function http_get($url, $ua = 'ecopergola-deploy') {
    $ch = curl_init($url);
    curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => true, CURLOPT_TIMEOUT => 120,
        CURLOPT_USERAGENT => $ua, CURLOPT_HTTPHEADER => strpos($url, 'api.github.com') !== false ? ['Accept: application/vnd.github+json'] : []]);
    $body = curl_exec($ch); $code = curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
    return $code === 200 ? $body : false;
}

$lock = fopen(sys_get_temp_dir() . '/ecopergola-deploy.lock', 'c');
if (!flock($lock, LOCK_EX | LOCK_NB)) exit(0);

$state = is_file($STATE) ? json_decode(file_get_contents($STATE), true) : ['sha' => '', 'files' => []];
$info = http_get("https://api.github.com/repos/$REPO/commits/$BRANCH");
if ($info === false) { logm('could not reach GitHub API'); exit(1); }
$sha = json_decode($info, true)['sha'] ?? '';
if (!$sha) { logm('no sha'); exit(1); }
if ($sha === $state['sha'] && !$force) exit(0);

$zipData = http_get("https://codeload.github.com/$REPO/zip/$sha");
if ($zipData === false) { logm("zip download failed for $sha"); exit(1); }
$tmp = sys_get_temp_dir() . '/ecop_' . substr($sha, 0, 8);
@mkdir($tmp, 0700, true);
file_put_contents("$tmp/repo.zip", $zipData);
$zip = new ZipArchive();
if ($zip->open("$tmp/repo.zip") !== true) { logm('bad zip'); exit(1); }

// 1) Mirror remote images listed by the build, before the new HTML goes live
$prefix = preg_replace('#/.*$#', '', $zip->getNameIndex(0)) . '/';
$remote = json_decode((string)$zip->getFromName($prefix . 'public/assets/remote-images.json'), true) ?: [];
$mirrored = 0;
foreach ($remote as $local => $url) {
    if (strpos($local, '/assets/img/r/') !== 0 || strpos($local, '..') !== false) continue;
    $dest = $WEB . $local;
    if (is_file($dest) && filesize($dest) > 1000) continue;
    @mkdir(dirname($dest), 0755, true);
    $bin = http_get($url, 'Mozilla/5.0 (ecopergola.us image mirror)');
    if ($bin !== false && strlen($bin) > 1000) { file_put_contents($dest, $bin); @chmod($dest, 0644); $mirrored++; }
    else logm("image mirror failed: $url");
}
if ($mirrored) logm("mirrored $mirrored images");

// 2) Copy public/ into the web root
$new = [];
for ($i = 0; $i < $zip->numFiles; $i++) {
    $name = $zip->getNameIndex($i);
    // strip "<repo>-<sha>/" prefix, keep only public/
    $rel = preg_replace('#^[^/]+/#', '', $name);
    if (strpos($rel, 'public/') !== 0) continue;
    $rel = substr($rel, 7);
    if ($rel === '' || substr($rel, -1) === '/') continue;
    if (strpos($rel, '..') !== false) continue;
    $dest = "$WEB/$rel";
    @mkdir(dirname($dest), 0755, true);
    $data = $zip->getFromIndex($i);
    if (!is_file($dest) || md5_file($dest) !== md5($data)) file_put_contents($dest, $data);
    @chmod($dest, 0644);
    $new[] = $rel;
}
$zip->close();
if (count($new) < 10) { logm('suspiciously few files, aborting'); exit(1); }

// remove files we deployed before that no longer exist
foreach (array_diff($state['files'] ?? [], $new) as $old) {
    $p = "$WEB/$old";
    if (is_file($p)) @unlink($p);
}
@unlink("$tmp/repo.zip"); @rmdir($tmp);
@mkdir(dirname($STATE), 0755, true);
file_put_contents($STATE, json_encode(['sha' => $sha, 'files' => $new, 'at' => date('c')]));
// 3) Tell Bing/Yandex (IndexNow) about the site's URLs
$keyFile = glob($WEB . '/' . str_repeat('[0-9a-f]', 32) . '.txt');
$sm = @file_get_contents($WEB . '/sitemap.xml');
if ($keyFile && $sm && preg_match_all('#<loc>([^<]+)</loc>#', $sm, $mm)) {
    $payload = json_encode(['host' => 'ecopergola.us', 'key' => basename($keyFile[0], '.txt'),
        'keyLocation' => 'https://ecopergola.us/' . basename($keyFile[0]), 'urlList' => $mm[1]]);
    $ch = curl_init('https://api.indexnow.org/indexnow');
    curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => $payload, CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 30, CURLOPT_HTTPHEADER => ['Content-Type: application/json; charset=utf-8']]);
    curl_exec($ch); logm('IndexNow ping: HTTP ' . curl_getinfo($ch, CURLINFO_HTTP_CODE) . ' (' . count($mm[1]) . ' URLs)'); curl_close($ch);
}
logm('deployed ' . substr($sha, 0, 7) . ' (' . count($new) . ' files)');
echo "deployed $sha\n";
