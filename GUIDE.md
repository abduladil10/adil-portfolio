# Putting this portfolio on GitHub with your Hostinger domain

Replace `uxadil.com` with your real domain and `abduladil10` with your GitHub username.

## Part 1: Publish the folder to GitHub (GitHub Desktop, already installed)

1. Open **GitHub Desktop** and sign in with your GitHub account.
2. **File > Add Local Repository...** and choose the folder `adil-portfolio-site` in your home folder. It is already a git repository with one commit.
3. Click **Publish repository**. Name it `adil-portfolio`. Untick "Keep this code private" (GitHub Pages on a free account needs a public repo). Click **Publish**.

## Part 2: Turn on GitHub Pages

1. On github.com open the repo, then **Settings > Pages**.
2. Under **Build and deployment**, set Source to **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**.
3. Wait about 2 minutes. The site appears at `https://abduladil10.github.io/adil-portfolio/`.
   Note: that address is a sub-folder, so the site only renders correctly on your custom domain (Part 3), not on this address.

## Part 3: Point your Hostinger domain at GitHub

In Hostinger: **Domains > your domain > DNS / Nameservers > DNS records**. Delete any existing `A` record for `@` and any `CNAME` for `www`, then add:

| Type | Name | Value |
|------|------|-------|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | abduladil10.github.io |

If Hostinger has its website builder or parking page connected, disconnect it first.

Then in GitHub **Settings > Pages > Custom domain**, type `uxadil.com` and **Save**. When the DNS check turns green (minutes to a few hours), tick **Enforce HTTPS**.

## Part 4: Updating the site later

The site is an export of your published Framer site. To change it:

- Easy way: edit in Framer, publish, ask Claude to re-run the export, then in GitHub Desktop write a summary and click **Commit to main**, then **Push origin**.
- Small text edits can also be made directly in the HTML files.

All images, fonts and page scripts are stored in this repo, so the site does not load them from Framer. A few small things still call Framer: the "Made in Framer" badge and its analytics script. They are left in place on purpose. Test the badge after you change or cancel your Framer plan before relying on it.
