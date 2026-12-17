# Sidekick for WinMac

Sidekick adds an **S** icon to the in-game phone in story mode. Open it to refill health and armor, toggle God Mode, manage ammo and focus, clear a pursuit, repair a vehicle, add cash, adjust physical attributes or travel to a waypoint.

**0.1.2 preview** requires a configured [WinMac 0.1.9 release](https://github.com/sahib453/WinMac/releases/tag/v0.1.9), Apple Silicon, Xcode Command Line Tools and your own compatible Series 1.0.2.1 game.

[**Download Sidekick 0.1.2 for Mac**](https://github.com/TrigsC/Sidekick/releases/download/v0.1.2/Sidekick-0.1.2-preview-WinMac-0.1.9.zip) · [SHA-256 checksum](https://github.com/TrigsC/Sidekick/releases/download/v0.1.2/Sidekick-0.1.2-preview-WinMac-0.1.9.zip.sha256) · [Release notes](https://github.com/TrigsC/Sidekick/releases/tag/v0.1.2)

## Install

1. Make a separate manual save. Quit the game and WinMac.
2. Download the Sidekick preview ZIP from **Releases**. Extract it in Finder and keep the **Support** folder beside the commands.
3. Double-click **Install or Update Sidekick.command**. Choose the folder containing both **WinMac.app** and **setup.sh**. Wait for the installer to finish.
4. Open **WinMac.app → Play**, check **Enable Sidekick** and start the game.
5. In free roam press D-pad Up or the Up Arrow. Select **S** on the fourth row.

The preview is unsigned. Read the [Mac installation guide](package/Read%20Me.txt) for the verification prompt, controls, backups and troubleshooting. Sidekick backs up existing saves before play. Cash, stats and story progress can persist after you disable or uninstall it.

## Updates and removal

Run the new ZIP’s installer against the same folder to update Sidekick. WinMac upgrades replace Sidekick, so check compatibility before upgrading WinMac. To remove Sidekick, quit both apps and run **Uninstall Sidekick.command** from the matching download.

## What’s included

The package contains a source patch, local installer, compatibility manifest, documentation and license notices. It uses WinMac’s build tools on your Mac. The patch references build-specific offsets, identifiers, interface names and verification hashes. It reads the required resources from your own installation at runtime. It includes no game binaries, game assets, save data or prebuilt launcher.

The live body preview uses approximate Sidekick presets. The game's own character loading can change the appearance. This is an unofficial, independent story mode project. It has no affiliation with the game developer, publisher or WinMac project.

## Build a release

Run `python3 tools/release.py` from the repository root to produce the player ZIP and SHA-256 checksum in `dist/`. Only the listed package files enter the ZIP. Use `python3 tools/release.py --check` for a read-only check of the package and Git file list.

Review [Sidekick.patch](package/Support/Sidekick.patch) against a clean WinMac 0.1.9 source tree. The Rust and Swift tests are included in the patch. The installed feature guide and research credits are in `docs/sidekick.md` inside WinMac.

## License

[GPL-3.0-or-later](LICENSE). See [credits](package/Support/Credits.txt), [WinMac notices](package/Support/NOTICE) and the [Kerosene license](package/Support/Kerosene-LICENSE.txt).
