# Sidekick for WinMac

Sidekick adds an **S** icon to the in-game phone in story mode. Open it to refill health and armor, toggle God Mode, manage ammo and focus, clear a pursuit, repair a vehicle, add cash, adjust physical attributes or travel to a waypoint. In **Bond & crime**, you can change Jason and Lucia’s relationship and edit their criminal profiles.

**Sidekick 0.1.8 preview** targets [WinMac 0.1.20](https://github.com/sahib453/WinMac/releases/tag/v0.1.20). Use the ZIP ending in `-WinMac-0.1.20.zip`. For WinMac 0.1.19, keep using Sidekick 0.1.7.

You’ll need Apple Silicon, Xcode Command Line Tools, a configured WinMac installation and your own compatible Series 1.0.2.1 game. **Sidekick builds the engine locally.** [Check the build tools](#build-tools) before installing. The first Sidekick launch can take several minutes. Turning it off lets WinMac use the ready-built engine again if installed.

**Lost the Sidekick switch after updating WinMac?** [How to get Sidekick back](#after-a-winmac-update).

| WinMac version | Sidekick version | Where to get it |
| --- | --- | --- |
| 0.1.20 | 0.1.8 preview | [Download ZIP](https://github.com/TrigsC/Sidekick/releases/download/v0.1.8/Sidekick-0.1.8-preview-WinMac-0.1.20.zip) · [SHA-256](https://github.com/TrigsC/Sidekick/releases/download/v0.1.8/Sidekick-0.1.8-preview-WinMac-0.1.20.zip.sha256) · [Release notes](https://github.com/TrigsC/Sidekick/releases/tag/v0.1.8) |
| 0.1.19 | 0.1.7 preview | [Download ZIP](https://github.com/TrigsC/Sidekick/releases/download/v0.1.7/Sidekick-0.1.7-preview-WinMac-0.1.19.zip) · [SHA-256](https://github.com/TrigsC/Sidekick/releases/download/v0.1.7/Sidekick-0.1.7-preview-WinMac-0.1.19.zip.sha256) · [Release notes](https://github.com/TrigsC/Sidekick/releases/tag/v0.1.7) |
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

In WinMac 0.1.20, choose **Settings → Speed and memory → Wine runtime**. One Sidekick installation works across runtimes. Start with **Rosetta 2** if you’re setting up WinMac for the first time. **Native ARM64 (FEX or CrossArch)** is experimental and requires separate setup in WinMac. Make a manual save before switching runtimes because they share saves by default.

For initial testing, use Metal and turn off hardware rays under **Settings → Picture → Lighting**. Keep **Settings → While you play → In-game settings (F10)** on and choose **PC** or **Legacy** in **Controls → Control layout**.

On WinMac 0.1.20 with an M5 Pro, scripted tests with a copied save opened the phone, switched God Mode on and off, equipped full armor and verified the rolling backup under Rosetta 2, FEX and CrossArch. These short tests used Metal with hardware rays off. Combat immunity, controller input and long sessions were outside this check.

## Build tools

**Already building WinMac from source?** You can skip this step if your tools are current.

**Using the ready-built engine?** Keep it installed. Sidekick compiles a separate engine when enabled. The ready-built download alone doesn’t include the compiler. On a Mac with [Homebrew](https://brew.sh) and Xcode Command Line Tools, open Terminal in the WinMac folder containing `setup.sh` and run these commands for Rosetta 2.

```sh
brew install rustup llvm lld mingw-w64
/opt/homebrew/opt/rustup/bin/rustup target add x86_64-pc-windows-gnullvm
```

Run the second command from that folder so Rust uses WinMac’s pinned toolchain. For ARM64, complete WinMac’s Native ARM64 setup too. On a fresh WinMac installation, you can instead choose **Setup → Build it from source instead** before installing the engine. WinMac hides that option once the engine is installed.

## Install

1. Make a separate manual save. Quit the game and WinMac.
2. Get the matching ZIP from the table above or your local build. Extract it in Finder and keep the **Support** folder beside the commands.
3. Double-click **Install or Update Sidekick.command**. Choose the folder containing both **WinMac.app** and **setup.sh**. Wait for the installer to finish.
4. Open **WinMac.app** and choose a [Wine runtime](#wine-runtime) in Settings. On the **Play** page, turn on **Sidekick** just below the banner, then click **Play**. Changing performance goals or loading saved configs preserves the switch.
5. In free roam press D-pad Up or the Up Arrow. Select **S** on the fourth row.

The preview is unsigned. Read the guide included in your ZIP or the [0.1.8 Mac installation guide](package/Read%20Me.txt) for the verification prompt, controls, backups and troubleshooting.

## Bond & crime

In free roam, open **Sidekick → Bond & crime** below Physical attributes. Jason and Lucia share one relationship score. Select **−** or **+** to adjust it by five points within the current story limits.

Each character has a separate criminal profile. Select **+** on Jason’s or Lucia’s row to improve it toward **Professional**, or **−** to move toward **Psycho**. Use **Apply** to confirm or **Reset** to discard pending changes. To end an active chase, use **Clear wanted** on the main screen.

**Make a separate manual save first.** The game can autosave the relationship and both criminal profiles after you select **Apply**. **Reset** only discards pending edits.

## One rolling backup

Before each supported launch with **Sidekick** turned on, WinMac copies your existing saves and verifies every file. Only then does it replace the previous automatic backup. If copying or verification fails, startup stops and your previous backup stays intact. Turning Sidekick off or uninstalling it leaves the backup alone.

WinMac 0.1.20 shares saves across runtimes by default. Check **Setup → Saves** for the folder. A custom `data_dir` or `WINMAC_DATA_DIR` takes precedence. WinMac keeps migration copies in `Backups`, separately from Sidekick’s rolling backup.

**Keep a separate manual save.** The backup captures the start of your most recent session. If you save a change you regret, restore the backup **before launching with Sidekick again**. Cash, stats and story progress can persist.

**Upgrading from 0.1.2 or earlier?** Move any automatic backups you want to keep outside `sidekick-backups` before your first launch with Sidekick enabled. Once the new copy is verified, Sidekick removes older automatic copies, including those made by previous versions.

To restore, quit the game and WinMac. In the title’s data folder, move the current `saves` folder somewhere safe. Copy the entire `saves` folder from `sidekick-backups/before-<timestamp>/` into its place. [How to find the backup](package/Read%20Me.txt)

## Launcher won’t open

If startup stalls, check for a macOS folder-access prompt. Keep the complete WinMac folder together. If needed, test a fresh copy in a writable folder outside Documents, Desktop and Downloads, such as a Games folder in your home folder. Check that unmodified WinMac opens there before installing Sidekick. Keep your existing installation and saves until you’ve confirmed the new copy works.

## Updates and removal

### After a WinMac update

WinMac’s **Update & Restart** replaces the launcher and removes Sidekick. The **Sidekick** switch and the phone’s **S** icon disappear. Your story saves and existing Sidekick backups stay in place. You don’t need to restore a save or run the old uninstaller.

1. Check the WinMac version at the bottom of the launcher sidebar.
2. Open [Sidekick Releases](https://github.com/TrigsC/Sidekick/releases) and find a ZIP whose filename ends in your exact WinMac version. For example, WinMac **0.1.13** needs a ZIP ending in `-WinMac-0.1.13.zip`.
3. **No matching ZIP yet?** You can keep playing without Sidekick. Wait for a compatible release. Leave the old launcher and patch files in the updater’s backup folder.
4. Once a matching ZIP is available, quit the game and press **⌘Q** in WinMac. Extract the ZIP and run **Install or Update Sidekick.command**. Choose the updated folder containing **WinMac.app** and **setup.sh**.
5. Reopen that **WinMac.app**, go to **Play** and turn on **Sidekick**. Start the game and look for **S** on the phone in free roam.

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

Review [Sidekick.patch](package/Support/Sidekick.patch) against a clean WinMac 0.1.20 source tree. The Rust and Swift tests are included in the patch. The installed feature guide and research credits are in `docs/sidekick.md` inside WinMac.

## License

[GPL-3.0-or-later](LICENSE). See [credits](package/Support/Credits.txt), [WinMac notices](package/Support/NOTICE) and the [Kerosene license](package/Support/Kerosene-LICENSE.txt).
