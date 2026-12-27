"""Build a deterministic Mac ZIP from a reviewed set of Sidekick sources."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import stat
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PAYLOAD = (
    'Install or Update Sidekick.command', 'Uninstall Sidekick.command', 'Read Me.txt',
    'Support/installer.py', 'Support/manifest.json', 'Support/Sidekick.patch',
    'Support/Credits.txt', 'Support/Kerosene-LICENSE.txt', 'Support/NOTICE',
)
# Reviewed README captures stay out of the player ZIP.
SCREENSHOTS = {
    'docs/screenshots/home-screen.jpg': '7fb8e8316978af7f16e259287e1541bc8a239649aab956e4c3ba587b54b5c98e',
    'docs/screenshots/quick-actions.jpg': 'a8d8cdb8feb00bbf93c12576c0ff809be2c0cebcc892c3b6b6d3f0953e7b16ae',
    'docs/screenshots/physical-attributes.jpg': '701e2e26a221bc007a294974c551f3f8332dd0cb8b6af9d058349eaa8f7a5ee7',
}
REPO = {'.gitignore', 'README.md', 'LICENSE', 'tools/release.py',
        'tools/check_winmac.py', '.github/workflows/compatibility.yml'} | {
    'package/' + name for name in PAYLOAD
}
# Review any new file or patch destination before extending these lists.
TARGETS = {
    'apps/winmac/src/' + name + '.rs' for name in (
        'run', 'ifruit', 'ifruit/rbf', 'ifruit/screen', 'phone', 'phone/appearance',
        'phone/backup', 'phone/fitness', 'phone/gear', 'phone/story', 'phone/travel')
} | {
    'crates/winmac-gpu/src/overlay.rs', 'crates/winmac-gpu/src/overlay/phone.rs',
    'crates/winmac-hle/src/modules/gameinput.rs', 'crates/winmac-hle/src/settings.rs',
    'crates/winmac-hle/src/settings/menu.rs', 'crates/winmac-hle/src/settings/phone.rs',
    'tools/macos/launcher/CommunityModel.swift', 'tools/macos/tests/CommunityTests.swift',
    'tools/macos/launcher/App.swift', 'tools/macos/launcher/Launch.swift',
    'tools/macos/launcher/PlayPage.swift', 'tools/macos/tests/CatalogueTests.swift',
    'tools/macos/winmac.sh', 'tools/macos/tests/Launcher.swift', 'docs/sidekick.md',
}
# These checks supplement manual review. Never read files outside the list.
SENSITIVE = re.compile(
    r'/(?:Users|home|Volumes|private/tmp)/|[A-Z]:\\Users\\|[.]nosync\b|'
    r'-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----|gh[pousr]_[a-zA-Z0-9]{30,}|'
    r'github_pat_[a-zA-Z0-9_]{30,}|AKIA[A-Z0-9]{16}|'
    r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|[a-zA-Z0-9+/]{128,}', re.I
)


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def review():
    if (ROOT/'.git').exists():
        names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT)
        listed = set(names.decode().rstrip('\0').split('\0'))
        require(listed == REPO | set(SCREENSHOTS), 'Review the Git file list before releasing.')
    # Check the staged snapshot as well as the working files before shipping.
    if (ROOT/'.git').exists():
        clean = subprocess.run(['git', 'diff', '--quiet', '--'], cwd=ROOT)
        require(clean.returncode == 0, 'Review and stage pending edits before packaging.')
    for name, expected in SCREENSHOTS.items():
        path = ROOT/name
        require(path.resolve() == path and path.is_file() and digest(path.read_bytes()) == expected,
                'Review the README screenshot ' + name)
    files = {}
    for name in sorted(REPO):
        path = ROOT/name
        require(path.resolve() == path and path.is_file(), 'Missing or linked file ' + name)
        data = path.read_bytes()
        text = data.decode('utf-8')
        require('\0' not in text and not SENSITIVE.search(text), 'Review contents of ' + name)
        files[name] = data
    manifest = json.loads(files['package/Support/manifest.json'])
    require(set(manifest) == {'version','winmac','patches','original','installed','inputs'},
            'Unexpected manifest fields')
    for key in ('version', 'winmac'):
        require(re.fullmatch(r'\d+\.\d+\.\d+', manifest[key]), 'Invalid version')
    patch = files['package/Support/Sidekick.patch']
    require(manifest['patches'] == {'Sidekick.patch':digest(patch)}, 'Patch digest mismatch')
    require(set(manifest['original']) == set(manifest['installed']) == TARGETS,
            'Unexpected manifest target')
    pairs = re.findall(r'^--- ([^\n]+)\n\+\+\+ ([^\n]+)$', patch.decode(), re.M)
    require(len(pairs) == len(TARGETS) and {b for a,b in pairs} == {'b/'+p for p in TARGETS},
            'Unexpected patch target')
    for old, new in pairs:
        path = new[2:]
        require(old == ('a/'+path if manifest['original'][path] else '/dev/null'),
                'Unexpected source for ' + path)
    require(b'GIT binary patch' not in patch and b'include_bytes!' not in patch,
            'Review binary content')
    return manifest, files


def build(manifest, files):
    dest = ROOT/'dist'
    require(not dest.is_symlink(), 'Unexpected dist link')
    dest.mkdir(exist_ok=True)
    name = 'Sidekick-{version}-preview-WinMac-{winmac}.zip'.format(**manifest)
    out = dest/name
    checksum = dest/(name+'.sha256')
    require(not out.is_symlink() and not checksum.is_symlink(), 'Unexpected output link')
    payload = {p:files['package/'+p] for p in PAYLOAD}
    payload['Support/LICENSE'] = files['LICENSE']
    with zipfile.ZipFile(out,'w') as archive:
        for filename,data in sorted(payload.items()):
            entry = zipfile.ZipInfo('Sidekick/'+filename)
            entry.create_system = 3
            mode = 0o755 if filename.endswith('.command') else 0o644
            entry.external_attr = (stat.S_IFREG | mode) << 16
            archive.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(out) as archive:
        require(archive.testzip() is None and len(archive.infolist()) == len(payload),
                'Archive verification failed')
        for filename,data in payload.items():
            require(archive.read('Sidekick/'+filename) == data, 'Archive content mismatch')
    checksum.write_text(digest(out.read_bytes())+'  '+name+'\n')
    print('Created', name, 'and checksum')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify without building')
    args = parser.parse_args()
    manifest, files = review()
    print('Reviewed',len(files),'files and',len(TARGETS),'source targets')
    if not args.check:
        build(manifest, files)
