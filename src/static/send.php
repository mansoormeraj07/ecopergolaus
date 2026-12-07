<?php
/**
 * ecopergola.us enquiry form handler.
 * Sends the enquiry to the company inbox with PHP mail() (cPanel's Exim).
 * Change recipients here if needed.
 */
$TO   = 'info@ecopergola.ae';
$CC   = 'info@ecosmartline.com';          // set to '' to disable the copy
$FROM = 'website@ecopergola.us';          // must be on this domain for SPF/DKIM

header('X-Robots-Tag: noindex');
$wantsJson = isset($_SERVER['HTTP_ACCEPT']) && strpos($_SERVER['HTTP_ACCEPT'], 'application/json') !== false;

function done($ok, $err = '') {
    global $wantsJson;
    if ($wantsJson) {
        header('Content-Type: application/json');
        echo json_encode(['ok' => $ok, 'error' => $err]);
    } else {
        header('Location: ' . ($ok ? '/thank-you/' : '/contact/?error=1'), true, 303);
    }
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /contact/', true, 303); exit; }

function field($k, $max) {
    $v = isset($_POST[$k]) ? trim((string)$_POST[$k]) : '';
    $v = str_replace(["\r", "\0"], '', $v);
    return mb_substr($v, 0, $max);
}

// Spam checks: honeypot, too-fast submit, link spam
if (field('website', 200) !== '') done(true);
$ts = (int) field('ts', 20);
if ($ts > 0 && (microtime(true) * 1000 - $ts) < 2500) done(true);

$name    = preg_replace('/[\n]+/', ' ', field('name', 80));
$phone   = preg_replace('/[^0-9+()\-\s]/', '', field('phone', 30));
$email   = field('email', 120);
$area    = preg_replace('/[\n]+/', ' ', field('area', 80));
$service = preg_replace('/[\n]+/', ' ', field('service', 80));
$message = field('message', 3000);
$pageRef = isset($_SERVER['HTTP_REFERER']) ? substr($_SERVER['HTTP_REFERER'], 0, 200) : '';

if ($name === '' || strlen(preg_replace('/\D/', '', $phone)) < 7) done(false, 'Please add your name and a phone number.');
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) done(false, 'That email address looks incomplete.');
if (preg_match_all('/https?:\/\//i', $message) > 2) done(true);

// Simple rate limit: 5 per IP per hour
$ip = $_SERVER['REMOTE_ADDR'] ?? '0';
$rl = sys_get_temp_dir() . '/ecop_rl_' . md5($ip);
$hits = array_filter(@json_decode(@file_get_contents($rl), true) ?: [], function ($t) { return $t > time() - 3600; });
if (count($hits) >= 5) done(false, 'Too many messages from this connection.');
$hits[] = time(); @file_put_contents($rl, json_encode(array_values($hits)));

$subject = 'Website enquiry (ecopergola.us): ' . ($service ?: 'General') . ' - ' . $name;
$body  = "New enquiry from ecopergola.us\n\n";
$body .= "Name:     $name\nPhone:    $phone\nEmail:    $email\nArea:     $area\nService:  $service\n\n";
$body .= "Message:\n$message\n\n";
$body .= "Page:     $pageRef\nIP:       $ip\nTime:     " . gmdate('Y-m-d H:i') . " UTC\n";
$wa = preg_replace('/\D/', '', $phone);
if ($wa) $body .= "WhatsApp: https://wa.me/$wa\n";

$headers  = "From: Eco Pergola Website <$FROM>\r\n";
if ($email !== '') $headers .= "Reply-To: " . preg_replace('/[\r\n<>]/', '', $name) . " <$email>\r\n";
if ($CC !== '') $headers .= "Cc: $CC\r\n";
$headers .= "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n";

$ok = @mail($TO, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers, '-f' . $FROM);

// Keep a local copy in case mail delivery fails (outside public_html)
$logDir = dirname($_SERVER['DOCUMENT_ROOT']) . '/enquiries';
if (!is_dir($logDir)) @mkdir($logDir, 0700, true);
@file_put_contents($logDir . '/' . date('Y-m') . '.log', $body . "\nmail_ok=" . ($ok ? 1 : 0) . "\n------\n", FILE_APPEND | LOCK_EX);

done($ok, $ok ? '' : 'The email could not be sent.');
