#!/usr/bin/env python3
"""Merges the repo.xml files listed in sources.txt into one repo.xml.

A source that cannot be fetched or parsed keeps the plugins it had in the
current repo.xml (sources.lock remembers which source each plugin came from),
so a temporary outage never removes a plugin.
"""
import pathlib
import sys
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'repo.xml'
LOCK = ROOT / 'sources.lock'
TITLE = 'nas963 plugins'
NL = '\n'


def sources():
    for line in (ROOT / 'sources.txt').read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if line and not line.startswith('#'):
            yield line


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'lyrion-plugins-merge'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return ET.fromstring(r.read())


def current_plugins():
    """name -> (plugin element, source url) from the current repo.xml and sources.lock."""
    lock = {}
    if LOCK.exists():
        for line in LOCK.read_text(encoding='utf-8').splitlines():
            if ' ' in line:
                name, url = line.split(' ', 1)
                lock[name] = url
    if not OUT.exists():
        return {}
    try:
        root = ET.parse(OUT).getroot()
    except ET.ParseError:
        return {}
    return {p.get('name'): (p, lock.get(p.get('name'), '')) for p in root.iter('plugin')}


def main():
    old = current_plugins()
    merged = {}  # name -> (element, source url)
    for url in sources():
        try:
            plugins = list(fetch(url).iter('plugin'))
            if not plugins:
                raise ValueError('no plugins')
        except Exception as e:  # keep what we had for this source
            print(f'WARN {url}: {e}', file=sys.stderr)
            plugins = [p for p, src in old.values() if src == url]
        for p in plugins:
            merged[p.get('name')] = (p, url)

    root = ET.Element('extensions')
    details = ET.SubElement(root, 'details')
    ET.SubElement(details, 'title', lang='EN').text = TITLE
    plugins_el = ET.SubElement(root, 'plugins')
    names = sorted(merged, key=str.lower)
    for name in names:
        plugins_el.append(merged[name][0])
    ET.indent(root, space='  ')
    text = '<?xml version="1.0" encoding="utf-8"?>' + NL + ET.tostring(root, encoding='unicode') + NL
    LOCK.write_text(''.join(f'{n} {merged[n][1]}{NL}' for n in names), encoding='utf-8', newline=NL)
    if OUT.exists() and OUT.read_text(encoding='utf-8') == text:
        print('unchanged')
        return
    OUT.write_text(text, encoding='utf-8', newline=NL)
    print('updated:', ', '.join(f'{n} {merged[n][0].get("version")}' for n in names))


if __name__ == '__main__':
    main()
