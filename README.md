# Sidekick for WinMac

Sidekick adds an **S** icon to the in-game phone in story mode. Open it to refill health and armor, toggle God Mode, manage ammo and focus, clear a pursuit, repair a vehicle, add cash, adjust physical attributes or travel to a waypoint. In **Bond & crime**, you can change Jason and Lucia’s relationship and edit their criminal profiles.

**Sidekick 0.1.6 preview** requires a configured [WinMac 0.1.13 release](https://github.com/sahib453/WinMac/releases/tag/v0.1.13), Apple Silicon, Xcode Command Line Tools and your own compatible Series 1.0.2.1 game.

The same ZIP works with **Rosetta 2** and **Native ARM64 (FEX)**. [ARM64 support is experimental](#wine-runtime).

[**Download Sidekick 0.1.6 for Mac**](https://github.com/TrigsC/Sidekick/releases/download/v0.1.6/Sidekick-0.1.6-preview-WinMac-0.1.13.zip) · [SHA-256 checksum](https://github.com/TrigsC/Sidekick/releases/download/v0.1.6/Sidekick-0.1.6-preview-WinMac-0.1.13.zip.sha256) · [Release notes](https://github.com/TrigsC/Sidekick/releases/tag/v0.1.6)

**Updated WinMac and lost the Enable Sidekick checkbox?** [How to get Sidekick back](#after-a-winmac-update).

| WinMac version | Sidekick version | Where to get it |
| --- | --- | --- |
| 0.1.13 | 0.1.6 preview | [Download ZIP](https://github.com/TrigsC/Sidekick/releases/download/v0.1.6/Sidekick-0.1.6-preview-WinMac-0.1.13.zip) · [Release notes](https://github.com/TrigsC/Sidekick/releases/tag/v0.1.6) |
| 0.1.11 | 0.1.5 preview | [Download ZIP](https://github.com/TrigsC/Sidekick/releases/download/v0.1.5/Sidekick-0.1.5-preview-WinMac-0.1.11.zip) · [Release notes](https://github.com/TrigsC/Sidekick/releases/tag/v0.1.5) |
| 0.1.10 | 0.1.4 preview | [Download ZIP](https://github.com/TrigsC/Sidekick/releases/download/v0.1.4/Sidekick-0.1.4-preview-WinMac-0.1.10.zip) · [Release notes](https://github.com/TrigsC/Sidekick/releases/tag/v0.1.4) |
| 0.1.9 | 0.1.3 preview | [Download ZIP](https://github.com/TrigsC/Sidekick/releases/download/v0.1.3/Sidekick-0.1.3-preview-WinMac-0.1.9.zip) · [Release notes](https://github.com/TrigsC/Sidekick/releases/tag/v0.1.3) |

Each installer checks the exact WinMac version. If you don’t see a matching ZIP, you can keep playing without Sidekick.

<p align="center">
  <a href="docs/screenshots/home-screen.jpg"><img src="docs/screenshots/home-screen.jpg" width="32%" alt="The pink Sidekick S icon on the fourth row of the in-game phone"></a>
  <a href="docs/screenshots/quick-actions.jpg"><img src="docs/screenshots/quick-actions.jpg" width="32%" alt="Quick actions, Teleport and Undo side by side, and three cash amounts"></a>
  <a href="docs/screenshots/physical-attributes.jpg"><img src="docs/screenshots/physical-attributes.jpg" width="32%" alt="Physical attributes with strength, cardio and weight controls"></a>
</p>
<p align="center"><em>Home screen · Quick actions · Physical attributes</em></p>

## Wine runtime

Choose **Performance → Wine runtime** in WinMac. If you already installed Sidekick 0.1.6 on WinMac 0.1.13, you can switch runtimes without reinstalling Sidekick. The Rosetta-only note in the bundled guide predates ARM64 testing.

| WinMac runtime | Sidekick 0.1.6 status |
| --- | --- |
| Rosetta 2 | Tested · Recommended for first-time setup |
| Native ARM64 (FEX) | Tested · Experimental |
| Native ARM64 (CrossArch) | Untested |

**Trying FEX?** Set up Native ARM64 Wine in WinMac first. Make a separate manual save before switching because WinMac shares saves by default. Start with **Play → Lighting → No rays (fill)**. In testing, the first launch with hardware rays showed a black screen and GPU timeouts. Hardware rays worked on a later run with cached shaders.

On an M5 Pro running macOS 27.2.1, we verified the phone menu, God Mode, ammo and focus toggles, full armor, rolling backups and save/reload of relationship and criminal profile changes. The test used scripted controls and required local Wine and FEX setup workarounds. Combat immunity, controller input and extended play remain unverified on ARM64.

## Install

1. Make a separate manual save. Quit the game and WinMac.
2. Download the ZIP for your WinMac version from the table above. Extract it in Finder and keep the **Support** folder beside the commands.
3. Double-click **Install or Update Sidekick.command**. Choose the folder containing both **WinMac.app** and **setup.sh**. Wait for the installer to finish.
4. Open **WinMac.app** and choose a [Wine runtime](#wine-runtime) under **Performance**. Go to **Play**, check **Enable Sidekick** and start the game.
5. In free roam press D-pad Up or the Up Arrow. Select **S** on the fourth row.

The preview is unsigned. Read the guide included in your ZIP or the [0.1.6 Mac installation guide](package/Read%20Me.txt) for the verification prompt, controls, backups and troubleshooting.

## Bond & crime

In free roam, open **Sidekick → Bond & crime** below Physical attributes. Jason and Lucia share one relationship score. Select **−** or **+** to adjust it by five points within the current story limits.

Each character has a separate criminal profile. Select **+** on Jason’s or Lucia’s row to improve it toward **Professional**, or **−** to move toward **Psycho**. Use **Apply** to confirm or **Reset** to discard pending changes. To end an active chase, use **Clear wanted** on the main screen.

**Make a separate manual save first.** The game can autosave the relationship and both criminal profiles after you select **Apply**. **Reset** only discards pending edits.

## One rolling backup

Before each supported launch with **Enable Sidekick** checked, WinMac copies your existing saves and verifies every file. Only then does it replace the previous automatic backup. If copying or verification fails, startup stops and your previous backup stays intact. Turning Sidekick off or uninstalling it leaves the backup alone.

WinMac 0.1.13 shares saves across runtimes by default. Check **System → Saves** for the folder. A custom `data_dir` or `WINMAC_DATA_DIR` takes precedence. WinMac keeps migration copies in `Backups`, separately from Sidekick’s rolling backup.

**Keep a separate manual save.** The backup captures the start of your most recent session. If you save a change you regret, restore the backup **before launching with Sidekick again**. Cash, stats and story progress can persist.

**Upgrading from 0.1.2 or earlier?** Move any automatic backups you want to keep outside `sidekick-backups` before your first launch with Sidekick enabled. Once the new copy is verified, Sidekick removes older automatic copies, including those made by previous versions.

To restore, quit the game and WinMac. In the title’s data folder, move the current `saves` folder somewhere safe. Copy the entire `saves` folder from `sidekick-backups/before-<timestamp>/` into its place. [How to find the backup](package/Read%20Me.txt)

## Updates and removal

### After a WinMac update

WinMac’s **Update & Restart** replaces the launcher and removes Sidekick. The **Enable Sidekick** checkbox and the phone’s **S** icon disappear. Your story saves and existing Sidekick backups stay in place. You don’t need to restore a save or run the old uninstaller.

1. Check the WinMac version at the bottom of the launcher sidebar.
2. Open [Sidekick Releases](https://github.com/TrigsC/Sidekick/releases) and find a ZIP whose filename ends in your exact WinMac version. For example, WinMac **0.1.13** needs a ZIP ending in `-WinMac-0.1.13.zip`.
3. **No matching ZIP yet?** You can keep playing without Sidekick. Wait for a compatible release. Leave the old launcher and patch files in the updater’s backup folder.
4. Once a matching ZIP is available, quit the game and press **⌘Q** in WinMac. Extract the ZIP and run **Install or Update Sidekick.command**. Choose the updated folder containing **WinMac.app** and **setup.sh**.
5. Reopen that **WinMac.app**, go to **Play** and check **Enable Sidekick**. Start the game and look for **S** on the phone in free roam.

If you need Sidekick for your next session, check for a matching ZIP **before** updating WinMac. Choose **Later** if one isn’t available.

### Updating Sidekick on the same WinMac version

Quit the game and WinMac. Extract the new matching ZIP and run **Install or Update Sidekick.command** on the same WinMac folder. The installer replaces the previous Sidekick version.

### Removing Sidekick

Quit the game and WinMac. Run **Uninstall Sidekick.command** from the matching download and choose the same WinMac folder.

## What’s included

The package contains a source patch, local installer, compatibility manifest, documentation and license notices. It uses WinMac’s build tools on your Mac. The patch references build-specific offsets, identifiers, interface names and verification hashes. It reads the required resources from your own installation at runtime. It includes no game binaries, game assets, save data or prebuilt launcher.

The live body preview uses approximate Sidekick presets. The game's own character loading can change the appearance. This is an unofficial, independent story mode project. It has no affiliation with the game developer, publisher or WinMac project.

## Compatibility checks

[WinMac compatibility](.github/workflows/compatibility.yml) runs daily, on pushes to main, on pull requests and on demand in GitHub Actions. It verifies the official WinMac ZIP checksum, checks the launcher version and source files, applies the patch in a temporary folder and compares the results to the installer manifest. A new WinMac version requires review even if the patch still applies.

Run `python3 -I tools/check_winmac.py` for the same release checks or pass `--archive /path/to/WinMac.zip` for a local source check. The workflow has read-only repository access. It never runs the game, uploads builds or publishes releases. Test the launcher and phone on a Mac with a separate story save before releasing.

## Build a release

Run `python3 tools/release.py` from the repository root to produce the player ZIP and SHA-256 checksum in `dist/`. Only the listed package files enter the ZIP. Use `python3 tools/release.py --check` for a read-only check of the package and Git file list.

Review [Sidekick.patch](package/Support/Sidekick.patch) against a clean WinMac 0.1.13 source tree. The Rust and Swift tests are included in the patch. The installed feature guide and research credits are in `docs/sidekick.md` inside WinMac.

## License

[GPL-3.0-or-later](LICENSE). See [credits](package/Support/Credits.txt), [WinMac notices](package/Support/NOTICE) and the [Kerosene license](package/Support/Kerosene-LICENSE.txt).
