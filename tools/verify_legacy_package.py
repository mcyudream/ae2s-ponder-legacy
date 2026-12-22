#!/usr/bin/env python3
"""Check release metadata; this does not replace runtime compatibility acceptance."""
import argparse
import json
import hashlib
from pathlib import Path
from zipfile import ZipFile
p = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--require-verified-hash', action='store_true',
                    help='Require this installation jar and all baseline reports to match runtime acceptance')
args = parser.parse_args()
identity = json.loads((p/'legacy-identity.json').read_text())
lock = json.loads((p/'dependency-lock.json').read_text())
version = identity['release_tag'].removeprefix('v')
jars = list((p/'build/libs').glob(identity['modid']+'-'+version+'.jar'))
if len(jars) != 1:
    raise SystemExit('Expected exactly one production jar: '+repr(jars))
with ZipFile(jars[0]) as archive:
    metadata = json.loads(archive.read('mcmod.info'))[0]
    assert metadata['modid'] == identity['modid'], metadata
    assert metadata['name'] == identity['name'], metadata
    assert metadata['authorList'] == ['yudream'], metadata
    logo = metadata['logoFile']
    assert logo in archive.namelist(), 'Missing project icon: ' + logo
    assert archive.read(logo) == (p/'branding/icon.png').read_bytes(), 'Packaged icon differs from project artwork'
    assert '${' not in archive.read('mcmod.info').decode(), 'Unexpanded metadata'
    assert not any('/dev/' in name or 'Smoke.class' in name for name in archive.namelist() if name.endswith('.class')), 'Development harness in release'
    classes = [name for name in archive.namelist() if name.endswith('.class')]
    assert all(name.startswith('dev/yudream/ae2sponder/') for name in classes), 'Bundled dependency classes'
    entrypoint = archive.read('dev/yudream/ae2sponder/AE2SPonder.class')
    assert f"required-after:ae2@[{lock['ae2s']['version']}]".encode() in entrypoint, 'AE2S dependency differs from lock'
    assert archive.read('dependency-lock.json') == (p/'dependency-lock.json').read_bytes(), 'Packaged dependency lock differs'
    manifest = archive.read('META-INF/MANIFEST.MF').decode().splitlines()
    assert 'FMLAT: ae2s_ponder_at.cfg' in manifest, 'Missing GUI sync access transformer registration'
    assert archive.read('META-INF/ae2s_ponder_at.cfg') == (p/'src/main/resources/META-INF/ae2s_ponder_at.cfg').read_bytes()
    assert identity['release_tag'] == 'v' + metadata['version'], 'Release tag differs from packaged version'
sha256 = hashlib.sha256(jars[0].read_bytes()).hexdigest()
if args.require_verified_hash:
    if sha256 != identity['verified_jar_sha256']:
        raise SystemExit('Runtime acceptance required for new jar SHA-256: ' + sha256
                         + '\nAccepted: ' + identity['verified_jar_sha256'])
    evidence = p / identity['verification_directory']
    for variant in ('client-with-ponder', 'client-without-ponder',
                    'server-with-ponder', 'server-without-ponder'):
        report = json.loads((evidence / variant / 'report.json').read_text())
        runtime = json.loads((evidence / variant / 'runtime.json').read_text())
        side = variant.split('-')[0]
        if (report.get('result') != 'PASS' or report.get('cleanroom') != '0.4.0'
                or report.get('scenario','full') != 'full' or runtime.get('scenario','full') != 'full'
                or runtime.get('cleanroom') != '0.4.0' or runtime.get('side') != side
                or runtime['jars'].get(jars[0].name) != sha256
                or runtime['jars'].get(lock['ae2s']['runtime']['file']) != lock['ae2s']['runtime']['sha256']
                or report.get('ae2s') != lock['ae2s']['version']
                or report.get('ponder') != ('-with-ponder' in variant)
                or report.get('addonEnabled') != (side == 'client')
                or (side == 'client' and report.get('addonVersion') != version)):
            raise SystemExit('Formal Cleanroom 0.4.0 acceptance mismatch: ' + variant)
        if '-with-ponder' not in variant:
            continue
        if (runtime['jars'].get(lock['ponder']['runtime']['file'])
                != identity['verified_ponder_release_sha256']
                or report.get('ponderVersion') != lock['ponder']['version']):
            raise SystemExit('Published Ponder release acceptance mismatch: ' + variant)
print('PASS:', jars[0].name, metadata['modid'], 'SHA-256:', sha256)
