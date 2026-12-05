# REDLINE 3.0 — install guide (no coding needed)

Your profile repo is `samaardeepsingh1806/samaardeepsingh1806`. Keep it. Do not create a new one.

## 1. What to replace and what to keep
**Replace** (same names as before): README.md, typing-intro.svg, section-divider.svg, developer-identity.svg, tech-arsenal.svg, experience-timeline.svg, project-showcase.svg, certifications.svg, currently-learning.svg, connect-linkedin.svg, connect-github.svg, redline-footer.svg, and `.github/workflows/snake.yml`.
**Keep, do not overwrite:** `redline-hero.svg` (your robot artwork). It is not in this ZIP on purpose.
**New folders:** `projects/`, `analytics/`, `logos/`, `tools/`, `hero/` and the new `.github/workflows/analytics.yml`.

## 2. Upload the files
1. Unzip the package on your computer.
2. In your repo click **Add file → Upload files**.
3. Drag in the loose `.svg` files and `README.md`, then the folders `projects`, `analytics`, `logos`, `tools`, `hero`. (Dragging a folder keeps its structure. Do not drag `redline-hero.svg`, `preview`, `INSTALL.md` unless you want them.)
4. Commit to `main`.

## 3. Workflow files (the hidden folder)
`.github` is hidden on many computers, so create it in the browser:
1. **Add file → Create new file**. In the name box type `.github/workflows/snake.yml` (typing `/` makes folders).
2. Paste the contents of `snake.yml` and commit. Repeat with `.github/workflows/analytics.yml`.
If you can see hidden folders, you can drag `.github` in instead.

## 4. Allow the workflows to save files
**Settings → Actions → General → Workflow permissions → Read and write permissions → Save.**

## 5. Run them once
1. Open the **Actions** tab. If asked, click "I understand my workflows, go ahead and enable them".
2. Pick **Generate GitHub analytics → Run workflow**. About a minute later the four cards in `analytics/` are replaced with your real data.
3. Pick **Generate contribution snake → Run workflow**. This creates the `output` branch with `snake.svg`.
Until those runs finish, the analytics cards say "AWAITING FIRST ACTIONS RUN" and the snake image is empty. After that both refresh on their own (analytics daily, snake every 12 hours).

## 6. Optional: animate your hero
Your hero stays as it is. To add the moving reflections, scan line and rings on top of it, either
- run `python3 tools/enhance_hero.py redline-hero.svg` on a local copy of your file and upload the result, or
- open `redline-hero.svg` on GitHub, click the pencil, paste the contents of `hero/hero-overlay.svgfrag` just before the last `</svg>`, and commit.
A backup is made by the script. If it looks wrong, restore the backup.

## 7. Check the result
Open `github.com/samaardeepsingh1806` in a normal window and a private window. Click each project card, LinkedIn and GitHub. Check the page in light and dark mode and on your phone.
