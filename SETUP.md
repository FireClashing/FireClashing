# Set up your profile README (5 minutes)

GitHub shows this repo's README on your profile **only if the repo is named exactly like your username**.

1. On GitHub click **New repository**. Name it `FireClashing` (exactly). Set it to **Public**. Do not add a README or .gitignore. Create it.
2. In this folder run:
   ```
   git init -b main
   git add .
   git commit -m "Profile README"
   git remote add origin https://github.com/FireClashing/FireClashing.git
   git push -u origin main
   ```
3. Chess card: open the repo's **Actions** tab, choose **Update chess card**, click **Run workflow**. It fills `assets/chess.svg` and then refreshes every 3 hours. (If the first run fails with a permissions error: Settings > Actions > General > Workflow permissions > Read and write.)
4. Open `github.com/FireClashing` and check the profile.
5. Optional: uncomment the TryHackMe and LinkedIn badges in `README.md` and put your names in. You can delete this file afterwards.

Notes
- The stats cards come from public services (github-readme-stats, streak-stats). They are free but sometimes slow or rate limited, so a card may occasionally fail to load. Everything else (banner, chess card, skills, achievements) is self-contained in this repo.
- Private-repo contributions only count in the stats if you enable "Private contributions" on your profile.
