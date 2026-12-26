# Setup

This package is a draft. It does not publish or change your existing profile.

1. Back up the current contents of your GitHub profile repository, `Nithin-Bhargav-07/Nithin-Bhargav-07`. Review its existing files and Pages settings before copying anything.
2. Copy `README.md`, `index.html`, `generate.py`, `assets/` and `.github/workflows/update-profile.yml` into that repository, preserving paths. `game/` is not needed.
3. The checked-in SVGs are labelled setup previews. Under Actions, enable workflows if needed and run **Update profile visuals** once. The workflow uses GitHub's built-in token and writes generated files to the repository. It runs daily. If push fails, check Actions workflow permissions and branch protection; do not disable protections without understanding them. The GraphQL API call must succeed before files are changed.
4. In repository Settings → Pages, choose the appropriate deployment branch and root folder. `index.html` is the playable game. For a profile repository named `Nithin-Bhargav-07`, the expected project-site address is `https://nithin-bhargav-07.github.io/Nithin-Bhargav-07/`; confirm the URL in Pages settings and update the README if needed. Publishing may overwrite an existing user site; review Pages settings first.
5. Play on desktop and mobile, then review your profile on light and dark themes. The README uses separate real links; the image is an autopilot animation, not an interactive game.

Customize the selected projects and copy in README.md. The game is self-contained and does not send or store scores. The game targets are invented arcade objects, not actual repositories or real contribution data. The animated contribution chart uses real data only after the workflow succeeds.
