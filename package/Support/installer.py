"""Local installer for the WinMac release folder. Requires Apple's command line tools."""
from pathlib import Path
import hashlib
import json
import os
import plistlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
STATE = 'tools/.sidekick'
APP = 'WinMac.app'
LOCK = '.winmac-update'  # WinMac also creates this exclusively during its update.
EXE = 'Contents/MacOS/WinMac'
M = json.loads((HERE/'manifest.json').read_text())
VERSION = M['version']
WM = M['winmac']


def require(ok, why):
    if not ok:
        raise ValueError(why)


def digest(path):
    if not path.exists():
        return None
    require(path.is_file(), f'Expected a file at {path}')
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_path(root, name):
    p = root / name
    require(p.resolve() == p and not p.is_symlink(), f'Unexpected link at {p}')
    return p


def verify(root, expected):
    for name, sha in expected.items():
        require(digest(check_path(root, name)) == sha,
                f'{name} differs from the expected copy. Keep your edits and use a matching release.')


def app_hash(app):
    require((app/EXE).is_file() and os.access(app/EXE, os.X_OK), 'WinMac launcher is missing.')
    files = {}
    for p in sorted(app.rglob('*')):
        require(not p.is_symlink(), f'Unexpected link in {app}')
        if not p.is_dir() and p.name != '.DS_Store':
            files[str(p.relative_to(app))] = digest(p)
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def stopped(root):
    processes = subprocess.check_output(['/bin/ps','-axww','-o','comm='], text=True)
    for proc in processes.splitlines():
        proc = proc.strip()
        if proc.endswith('/WinMac.app/Contents/MacOS/WinMac'):
            require(Path(proc).resolve() != root/APP/EXE, 'Quit WinMac with Command-Q, then try again.')
        require(Path(proc).name.lower() != 'winmac.exe', 'Quit the game, then try again.')


def copy_file(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, dst)


def copy_app(src, dest):
    # Keep the original resources and bundle identity. Only the launcher code changes.
    for f in src.rglob('*'):
        if f.is_file():
            copy_file(f, dest/f.relative_to(src))


def apply(stage, name):
    argv = ['/usr/bin/git', 'apply', '--whitespace=nowarn']
    subprocess.run(argv + ['--check', str(HERE/name)], cwd=stage, check=True)
    subprocess.run(argv + [str(HERE/name)], cwd=stage, check=True)


def build(stage):
    print('Building the WinMac launcher locally. This may take a minute…', flush=True)
    swift = ['Launch', 'Bindings', 'Controls', 'Update', 'Session', 'Style', 'SetupGuide', 'DualSense', 'App',
             'CommunityModel', 'Community', 'Catalogue', 'ConfigFacts', 'Engine', 'SetupSteps',
             'BenchmarkModel', 'BenchmarksPage', 'OpenApps', 'PlayPage', 'SettingsPage', 'SwitchesPage']
    files = ['tools/macos/launcher/'+n+'.swift' for n in swift]
    # Keep compiler caches outside the update lock. File providers can recreate
    # empty cache directories in Documents after a successful installation.
    with tempfile.TemporaryDirectory(prefix='Sidekick-') as folder:
        work = Path(folder)
        subprocess.run(['/usr/bin/swiftc','-target','arm64-apple-macosx15.0','-O',
                        '-module-cache-path',str(work/'cache'), *files, '-o', str(work/'WinMac')],
                       cwd=stage, check=True)
        # Sign outside Documents to avoid Finder metadata on the bundle.
        signed = Path(folder)/APP
        copy_app(stage/APP, signed)
        copy_file(work/'WinMac', signed/EXE)
        subprocess.run(['/usr/bin/codesign','--force','--sign','-', signed], check=True)
        subprocess.run(['/usr/bin/codesign','--verify','--strict', signed], check=True)
        copy_app(signed, stage/APP)
        require(app_hash(signed) == app_hash(stage/APP), 'Launcher transfer failed.')
    subprocess.run(['/usr/bin/codesign','--verify',stage/APP], check=True)


def switch(root, work, stage, names):
    # Rename on one filesystem, retaining the entire previous set until success.
    moved, added, created = [], [], []
    previous = work/'previous'
    try:
        for name in names:
            live, new, old = root/name, stage/name, previous/name
            if live.exists():
                old.parent.mkdir(parents=True, exist_ok=True)
                live.rename(old)
                moved.append(name)
            if new.exists():
                for folder in reversed(live.parents):
                    if not folder.exists():
                        folder.mkdir()
                        created.append(folder)
                new.rename(live)
                added.append(name)
    except BaseException:
        try:
            for name in reversed(added):
                (root/name).rename(stage/name)
            for name in reversed(moved):
                (previous/name).rename(root/name)
            for folder in reversed(created):
                folder.rmdir()
        except BaseException:
            (work/'KEEP').touch()
            raise RuntimeError(f'Recovery interrupted. Keep {work} and its previous folder.')
        raise


def prepare(root, work, remove):
    stage = work/'next'
    stage.mkdir()
    state = check_path(root, STATE)
    app = check_path(root, APP)
    info = plistlib.loads((app/'Contents/Info.plist').read_bytes())
    require(info.get('CFBundleIdentifier') == 'com.sahib453.winmac.launcher' and
            info.get('CFBundleShortVersionString') == WM,
            f'This package requires WinMac {WM}. Download a matching Sidekick release.')
    current_app = app_hash(app)
    original, final = M['original'], M['installed']
    current = {n:digest(check_path(root,n)) for n in original}
    backup = app
    retired = []
    if state.exists():
        old = json.loads(check_path(state, 'receipt.json').read_text())
        # A previous preview created one additional document. Only retire the
        # recorded file if it is still byte-for-byte the version we installed.
        prior_doc = 'docs/sidekick-trainers.md'
        if prior_doc in old['original']:
            require(old['original'][prior_doc] is None and old['installed'].get(prior_doc)
                    and old['version'] in ('0.1.0','0.1.1'), 'Use the previous uninstaller first.')
            retired.append(prior_doc)
            current[prior_doc] = digest(check_path(root, prior_doc))
        require(old['winmac'] == WM and all(n in original and original[n] == sha
                for n,sha in old['original'].items() if n not in retired), 'Use the previous uninstaller first.')
        require(current == {**original, **old['installed']} and current_app == old['app'],
                'The installed files changed. Keep your edits and use a clean WinMac folder.')
        backup = check_path(state, 'original-app')
        require(app_hash(backup) == old['backup'], 'The launcher backup changed. Installation stopped.')
        verify(state/'original', old['original'])
        if not remove:
            old_version = old['version']
            require(re.fullmatch(r'\d+\.\d+\.\d+',old_version), 'Invalid installation receipt.')
            require(tuple(map(int,old_version.split('.'))) <= tuple(map(int,VERSION.split('.'))),
                    'A newer Sidekick is installed. Download the latest package.')
            if old_version == VERSION:
                require(final == current, 'This version has different contents. Use a newer release.')
                print(f'Sidekick {VERSION} is already installed. Open WinMac → Play.')
                return
            print(f'Updating Sidekick {old_version} to {VERSION}.')
        for name, sha in original.items():
            if sha:
                copy_file((state/'original' if name in old['original'] else root)/name, stage/name)
    elif current == original:
        if remove:
            print('Sidekick is already removed.')
            return
        for name, sha in original.items():
            if sha:
                copy_file(root/name, stage/name)
    else:
        verify(root, original)

    verify(stage, original)
    copy_app(backup, stage/APP)
    require(app_hash(stage/APP) == app_hash(backup), 'Could not copy the launcher.')
    if not remove:
        saved = stage/STATE
        saved.mkdir(parents=True)
        for name, sha in original.items():
            if sha:
                copy_file(stage/name, saved/'original'/name)
        copy_app(backup, saved/'original-app')
        verify(saved/'original', original)
        require(app_hash(saved/'original-app') == app_hash(backup), 'Incomplete launcher backup.')
        verify(root, M['inputs'])
        for name in M['inputs']:
            copy_file(root/name, stage/name)
        apply(stage, 'Sidekick.patch')
        verify(stage, final)
        require(os.access(stage/'tools/macos/winmac.sh', os.X_OK),
                'WinMac’s engine script cannot run. Extract the original WinMac ZIP in Finder and retry.')
        build(stage)
        receipt = dict(version=VERSION, winmac=WM, original=original, installed=final,
                       app=app_hash(stage/APP), backup=app_hash(backup))
        (saved/'receipt.json').write_text(json.dumps(receipt, indent=2))
    stopped(root)
    verify(root, current)
    require(app_hash(app) == current_app, 'The launcher changed during installation.')
    switch(root, work, stage, [*original, *retired, STATE, APP])
    if remove:
        print('Sidekick removed. WinMac restored. Saves and save backups were left in place.')
    else:
        print(f'Sidekick {VERSION} installed. Open WinMac → Play and turn on Sidekick. The first game start may take longer.')


def run(root, remove):
    require((root/'.winmac-root').is_file() and (root/'setup.sh').is_file() and (root/APP).is_dir(),
            'Select the folder containing WinMac.app and setup.sh.')
    require(not (root/'.git').exists(), 'Use the WinMac release folder. Git checkouts need manual patching.')
    verify(HERE, M['patches'])
    stopped(root)
    work = root/LOCK
    require(not work.exists(), f'An update is in progress or was interrupted. Keep {work} for recovery.')
    work.mkdir(mode=0o700)
    try:
        prepare(root,work,remove)
    finally:
        if not (work/'KEEP').exists():
            shutil.rmtree(work)


def main():
    require(len(sys.argv) in (2,3) and sys.argv[1] in ('install','uninstall'), 'Use a Sidekick command file.')
    if len(sys.argv) == 3:
        path = sys.argv[2]
    else:
        dialog = 'POSIX path of (choose folder with prompt "Choose the folder containing WinMac.app and setup.sh")'
        result = subprocess.run(['/usr/bin/osascript','-e',dialog], text=True, capture_output=True)
        if result.returncode and '-128' in result.stderr:
            print('Cancelled.')
            return
        require(result.returncode == 0, result.stderr)
        path = result.stdout.rstrip('\n')
    run(Path(path).resolve(strict=True),sys.argv[1]=='uninstall')


if __name__ == '__main__':
    try:
        main()
    except (Exception, KeyboardInterrupt) as err:
        sys.exit(f'Sidekick stopped. {err or "Cancelled."}')
