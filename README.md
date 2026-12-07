# ecopergola.us

Static, SEO-focused website for **Eco Pergola** (Eco Pergola Technical Services LLC, Al Quoz, Dubai),
the third domain alongside ecopergola.ae and ecosmartline.com.

## How it works

```
src/data.py        all page content (pergolas, services, areas, guides, projects)
src/build.py       generator -> writes the finished site into public/
src/assets/        CSS, JS, icons
src/static/        .htaccess, send.php (contact form mailer), favicon
public/            built site; this folder is what goes live
deploy/deploy.sh   server script: git pull + rsync public/ -> ~/public_html
```

Edit `src/data.py`, run `python3 src/build.py`, commit and push to `main`.
(If you only push `src/`, the GitHub Action rebuilds `public/` for you.)
The cPanel cron job runs `deploy/deploy.sh` every 10 minutes and publishes any new commit.

## cPanel setup used on this account (no SSH)

The hosting account has no shell, so deployment is `deploy/pull.php` (pure PHP):
it checks the latest commit on `main`, downloads the zip from GitHub and copies `public/`
into `~/public_html`. Cron Jobs entry (every 10 minutes):

```
*/10 * * * * /usr/local/bin/php $HOME/deploy/pull.php >/dev/null 2>&1
```

Copy `deploy/pull.php` to `~/deploy/pull.php` on the server once. Log: `~/logs/ecopergola-deploy.log`.
The previous PHP site was moved to `~/old-site-2026-12-07/` (plus a zip backup).

## Alternative setup with SSH (one time)

1. **Terminal** (or SSH):
   ```bash
   mkdir -p ~/repos && cd ~/repos
   git clone https://github.com/mansoormeraj07/ecopergolaus.git
   bash ~/repos/ecopergolaus/deploy/deploy.sh --force
   ```
   (Without Terminal: cPanel → Git Version Control → Create → clone URL above, path `repos/ecopergolaus`.)
2. **Cron Jobs** → add, every 10 minutes:
   ```
   */10 * * * * /bin/bash $HOME/repos/ecopergolaus/deploy/deploy.sh >/dev/null 2>&1
   ```
3. **SSL/TLS Status** → run AutoSSL so https works (the .htaccess forces https).
4. **Email Deliverability** → make sure SPF and DKIM are valid for ecopergola.us, so the
   form's emails (from website@ecopergola.us) reach info@ecopergola.ae.

Deploy log: `~/logs/ecopergola-deploy.log`. Form submissions are also logged to `~/enquiries/`.

## Contact form

`send.php` emails to `info@ecopergola.ae` with a copy to `info@ecosmartline.com`.
Change `$TO` / `$CC` at the top of `src/static/send.php`.

## Google Search Console

Add the property `ecopergola.us` (Domain property via DNS TXT in cPanel → Zone Editor is best).
For the URL-prefix HTML tag method, set the repository variable `GSC_TOKEN` (Settings → Variables)
to the token, or run `GSC_TOKEN=xxxx python3 src/build.py`. Then submit `https://ecopergola.us/sitemap.xml`.

## Content rules

Only real facts about the business: no invented reviews, ratings, prices or credentials.
Images: the company's own photos (served from ecopergola.ae) and Unsplash-licensed stock.

See `docs/SEO-PLAN.md` for the content schedule.
