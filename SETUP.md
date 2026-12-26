# Setup and verification

This is a local draft adapted from the supplied moli-vvw archive. It does not modify your GitHub profile.

1. Back up your existing `Nithin-Bhargav-07/Nithin-Bhargav-07` repository. Copy this folder's README.md, assets, images, scripts, and .github directory to the root of the repository. The .github folder is hidden in many file managers. Review existing workflows and branch protections before merging.
2. The supplied images/contriboom files are explicitly a temporary autopilot preview from a public contribution snapshot dated 26 December 2026. They are not Contriboom's bombing animation. Enable Actions, run `Update contribution arena` manually, and confirm the job commits newly generated `game.svg` and `game-static.svg` to both theme directories. Contriboom produces the actual bombing animation with your own contribution data. It is an automatic replay, not a player-controlled shooter.
3. The workflow uses third-party `ststyin/Contriboom@v1.0.0` and requests contents:write plus the built-in GitHub token. Review that action and consider pinning it to a verified commit SHA before enabling. Branch protections and workflow write restrictions can prevent publishing. Scheduled refresh occurs at 00:23 UTC / 05:53 IST.
4. Run `python scripts/build_profile_skin.py` after updating identity or colors in that file; it outputs and validates the theme images. Featured project cards are prebuilt assets; replace them to customize those descriptions.
5. Validate README in both GitHub theme modes. The generated project cards currently use one dark palette in both modes. Visual previews and GitHub's rendering can differ. Confirm link targets and your own comfort describing each project.

The supplied telemetry generator and its workflow were removed: they could display synthetic demo data after API failures. The original source header credits GitSkins/Furina-he and is retained. No independent license for all supplied code was identified in the archive; respect upstream project terms when publishing.
