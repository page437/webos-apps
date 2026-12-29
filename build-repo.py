#!/usr/bin/env python3
"""Writes repo.json for Homebrew Channel from apps.json. Downloads each .ipk to get its
size and checksum, and checks that id and version inside match. Usage: ./build-repo.py"""
import hashlib, io, json, tarfile, urllib.request

def member(ipk, name):
    pos = 8
    while pos < len(ipk):
        head = ipk[pos:pos + 60]; size = int(head[48:58]); pos += 60
        if head[:16].decode().strip().rstrip('/') == name: return ipk[pos:pos + size]
        pos += size + size % 2
    raise SystemExit(name + ' missing')

BASE = 'https://raw.githubusercontent.com/page437/webos-apps/main/'
packages = []
for app in json.load(open('apps.json', encoding='utf-8')):
    url = app['ipkUrl']
    assert open(app['details'], encoding='utf-8').read().strip(), app['details']
    ipk = urllib.request.urlopen(url, timeout=60).read()
    with tarfile.open(fileobj=io.BytesIO(member(ipk, 'data.tar.gz'))) as tar:
        info = next(m for m in tar.getmembers() if m.name.endswith('/applications/%s/appinfo.json' % app['id']))
        info = json.load(tar.extractfile(info))
        assert not [m.name for m in tar.getmembers() if m.name.endswith('key.pem')], 'private key in package!'
    assert info['id'] == app['id'] and '_%s_' % info['version'] in url, (url, info['version'])
    packages.append({
        'id': app['id'], 'title': app['title'], 'shortDescription': app['description'], 'iconUri': app['iconUri'],
        'fullDescriptionUrl': BASE + app['details'],
        'manifest': {
            'id': app['id'], 'version': info['version'], 'type': info['type'], 'title': app['title'],
            'appDescription': app['description'], 'iconUri': app['iconUri'], 'sourceUrl': app['sourceUrl'],
            'rootRequired': app['rootRequired'], 'ipkUrl': url,
            'ipkHash': {'sha256': hashlib.sha256(ipk).hexdigest()}, 'ipkSize': len(ipk),
        },
    })
    print(app['id'], info['version'], len(ipk))
json.dump({'packages': packages}, open('repo.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
