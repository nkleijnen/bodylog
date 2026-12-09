# Body Log: put it on your phone (home-screen app + Google Health sync)

This folder is the whole app. It contains no personal data. Your data stays on your phone.

## Part 1. Host the app (GitHub Pages, free, about 10 minutes)
Use a personal GitHub account and your personal phone, not a work account.
1. Sign up at github.com (or log in).
2. Tap **+ → New repository**. Name it `bodylog`, set it to **Public**, and create it.
3. Tap **uploading an existing file**. Drag in ALL files from this folder (index.html, manifest.webmanifest, sw.js and the four icon PNG files). Tap **Commit changes**.
4. Go to **Settings → Pages**. Under "Build and deployment" choose **Deploy from a branch**, branch **main**, folder **/ (root)**, and press **Save**.
5. After about a minute your app is at `https://YOUR-USERNAME.github.io/bodylog/`. Open it on your phone.

## Part 2. Move your data across
1. In your CURRENT Body Log: **Data → Backup → export JSON**. Save the file.
2. Open the new web address on your phone: **Data → Backup → import** and pick that file.
3. From now on always use the web address or the home-screen icon.

## Part 3. Home-screen icon
- iPhone (Safari): Share → **Add to Home Screen**.
- Android (Chrome): menu → **Install app** (or Add to Home screen).

## Part 4. Google Health sync (one-time setup, about 15 minutes)
1. Go to console.cloud.google.com and create a project called `Body Log`.
2. **APIs & Services → Library**: search "Google Health API" and press **Enable**.
3. **Google Auth Platform** (OAuth consent screen): app name Body Log, your email as support email. Audience: **External**, status **Testing**. Under **Test users** add your own Google email.
4. **Data Access → Add or remove scopes**: add these three Google Health scopes:
   - `.../auth/googlehealth.activity_and_fitness.readonly`
   - `.../auth/googlehealth.sleep.readonly`
   - `.../auth/googlehealth.health_metrics_and_measurements.readonly`
5. **Clients → Create client → Web application**. Under **Authorized JavaScript origins** add `https://YOUR-USERNAME.github.io` (no path, no slash at the end). Create it and copy the **Client ID**.
6. In the app: **Data → Google Health sync**, paste the Client ID, tap **Connect and sync**, and sign in. Google shows an "unverified app" warning. Choose Advanced, then continue. This is normal for your own test app.

After that the app syncs by itself when you open it (at most every 30 minutes). Use **Sync now** on the Health tab if needed.

## Good to know
- While the app is in Testing mode Google asks you to sign in again about once a week.
- Your Google account must be linked to Google Health (the old Fitbit account moved to Google).
- If a sync shows a problem line, copy that line. It names the exact data type that failed.
- To update the app later, upload the new index.html over the old one in GitHub.
