"""Read-only check of the official WinMac ZIP against Sidekick's install manifest."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import plistlib
import re
import stat
import subprocess
import tempfile
import zipfile

SUPPORT = Path(__file__).resolve().parents[1] / 'package' / 'Support'
REPO = 'sahib453/WinMac'
ENGINE_SCRIPT = 'tools/macos/winmac.sh'


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def download(url, dest, limit):
    subprocess.run(['curl', '--fail', '--silent', '--show-error', '--location',
                    '--proto', '=https', '--retry', '2', '--max-time', '90',
                    '--max-filesize', str(limit), '--output', str(dest), url], check=True)


def metadata(ref, folder):
    path = folder / 'release.json'
    download(f'https://api.github.com/repos/{REPO}/releases/{ref}', path, 2_000_000)
    release = json.loads(path.read_bytes())
    tag = release['tag_name']
    require(re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+', tag) and
            not release['draft'] and not release['prerelease'], 'Unexpected release tag or status')
    return release


def archive(release, folder):
    tag = release['tag_name']
    name = f'WinMac-{tag}-macOS-arm64.zip'
    assets = [a for a in release['assets'] if a['name'] == name]
    require(len(assets) == 1, f'Missing or ambiguous release ZIP for {tag}')
    path = folder / name
    download(f'https://github.com/{REPO}/releases/download/{tag}/{name}', path, 128_000_000)
    require(assets[0].get('digest') == 'sha256:' + sha(path.read_bytes()),
            f'Missing or incorrect ZIP checksum for {tag}')
    return path


def check(path, manifest, version):
    """Stage only reviewed source files. Never run code from the upstream archive."""
    patch = (SUPPORT / 'Sidekick.patch').read_bytes()
    require(sha(patch) == manifest['patches']['Sidekick.patch'], 'Incorrect Sidekick patch digest')
    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(path) as z:
        base = Path(tmp)
        info = plistlib.loads(z.read('WinMac/WinMac.app/Contents/Info.plist'))
        require(info.get('CFBundleIdentifier') == 'com.sahib453.winmac.launcher' and
                info.get('CFBundleShortVersionString') == version, 'Unexpected WinMac bundle or version')
        names = set(z.namelist())
        # Play invokes these directly. A content hash alone misses a lost executable bit.
        for script in ('tools/macos/repro-native.sh', 'tools/macos/play-main-mac.sh',
                       ENGINE_SCRIPT, 'tools/macos/gnullvm-cc.sh'):
            member = 'WinMac/' + script
            require(member in names, f'Missing WinMac launch dependency: {script}')
            mode = z.getinfo(member).external_attr >> 16
            require(stat.S_ISREG(mode) and mode & stat.S_IXUSR,
                    f'Expected an executable WinMac script: {script}')
        mismatches = []
        for name, expected in (manifest['inputs'] | manifest['original']).items():
            p = PurePosixPath(name)
            require(not p.is_absolute() and '..' not in p.parts, 'Unsafe manifest path')
            member = 'WinMac/' + name
            if member not in names:
                if expected is not None:
                    mismatches.append(name)
                continue
            require(z.getinfo(member).file_size <= 16_000_000, 'Unexpected source size')
            data = z.read(member)
            if sha(data) != expected:
                mismatches.append(name)
                continue
            dest = base / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            if name == ENGINE_SCRIPT:
                dest.chmod(0o755)
        require(not mismatches, f'WinMac {version} needs review. Changed inputs: ' + ', '.join(mismatches))
        subprocess.run(['git', 'apply', '--whitespace=nowarn', '-'], input=patch, cwd=base, check=True)
        require((base / ENGINE_SCRIPT).stat().st_mode & stat.S_IXUSR,
                'Patched WinMac engine script lost its executable bit')
        for name, expected in manifest['installed'].items():
            result = base / name
            require(result.is_file() and not result.is_symlink() and sha(result.read_bytes()) == expected,
                    f'Patched file differs: {name}')
    print(f"WinMac {version} passed the source checks for Sidekick {manifest['version']}.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, help='Check a local supported ZIP offline')
    args = parser.parse_args()
    manifest = json.loads((SUPPORT / 'manifest.json').read_bytes())
    version = manifest['winmac']
    require(re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', version), 'Invalid expected version')
    if args.archive:
        check(args.archive, manifest, version)
        return
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        latest = metadata('latest', folder)
        current = latest['tag_name'][1:]
        supported = latest if current == version else metadata('tags/v' + version, folder)
        check(archive(supported, folder), manifest, version)
        if current != version:
            print(f'Latest WinMac is {current}. Sidekick targets {version}.', flush=True)
            check(archive(latest, folder), manifest, current)
            raise SystemExit('Source checks passed, but the installer requires a version match. Review and test on Mac.')


if __name__ == '__main__':
    main()
