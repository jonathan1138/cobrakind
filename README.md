# Cobra Kind

A two-sided marketplace. What people want sits on the left; what people have sits on the right. Every item has its own market.

It's a static site: one `index.html` plus JSON data in `data/`. There's no build step and no backend yet.

## Run it locally

The data loads with `fetch`, so serve the folder instead of double-clicking `index.html`:

```
python3 -m http.server 8765
```

Then open http://localhost:8765.

## Put it on GitHub

### Option A: upload through the GitHub website (no tools needed)

1. Sign in at github.com and click **New repository**.
2. Name it, for example `cobrakind`.
   - Public or Private both work.
   - Leave "Add a README" unchecked, since this folder already has one.
   - Click **Create repository**.
3. On the next page, click **uploading an existing file**.
4. Unzip the backup on your computer. Open the unzipped folder and drag everything inside it into the browser window: `index.html`, `README.md`, `HANDOFF.md` and the `data` and `img` folders.
   - Chrome and Edge keep the folders intact.
   - If your browser flattens the folders, use Option B instead.
5. Type a message like "First upload" and click **Commit changes**.

### Option B: command line

You need git, from git-scm.com. The `gh` tool is optional.

```
cd path/to/unzipped/site
git init
git add .
git commit -m "Cobra Kind: first upload"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/cobrakind.git
git push -u origin main
```

Create the empty repository on github.com first, using step 2 of Option A. Replace `YOUR-USERNAME` with your GitHub username. When git asks for a password, use a personal access token, not your GitHub password.

### Option C: let Claude do it

Link GitHub in claude.ai under **Settings > Connectors**. Then, in a chat, ask Claude to create the repository and push this folder.

## Turn it into a live website (GitHub Pages, free)

1. In the repository, go to **Settings > Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, then **main** and **/ (root)**, and click **Save**.
3. After about a minute the site is live at `https://YOUR-USERNAME.github.io/cobrakind/`.

GitHub Pages requires a public repository on a free account.

## Notes

- Member activity (posts, watchlist, collections, member markets, admin reviews) is saved in each visitor's browser only. Sharing it between people needs a database and sign-in, which is the next stage.
- Data sources and licenses are listed in `HANDOFF.md`. Check the Funko data terms before a public launch.
