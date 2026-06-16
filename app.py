import socket
import re
import json
import requests
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
import dns.resolver

whGO3ZxkPOTkF6qjnukvse6swjx0LJg6awhGO3ZxkPOTkF6qjnukvse6swjx0LJg6pwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6pwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6=whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6FwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6lwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6awhGO3ZxkPOTkF6qjnukvse6swjx0LJg6swhGO3ZxkPOTkF6qjnukvse6swjx0LJg6kwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6(whGO3ZxkPOTkF6qjnukvse6swjx0LJg6_whGO3ZxkPOTkF6qjnukvse6swjx0LJg6_whGO3ZxkPOTkF6qjnukvse6swjx0LJg6nwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6awhGO3ZxkPOTkF6qjnukvse6swjx0LJg6mwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6_whGO3ZxkPOTkF6qjnukvse6swjx0LJg6_whGO3ZxkPOTkF6qjnukvse6swjx0LJg6)whGO3ZxkPOTkF6qjnukvse6swjx0LJg6
whGO3ZxkPOTkF6qjnukvse6swjx0LJg6CwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6OwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6RwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6SwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6(whGO3ZxkPOTkF6qjnukvse6swjx0LJg6awhGO3ZxkPOTkF6qjnukvse6swjx0LJg6pwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6pwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6)whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6#whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6PwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6owhGO3ZxkPOTkF6qjnukvse6swjx0LJg6vwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6owhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ľwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6CwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6OwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6RwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6SwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6pwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6rwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6HwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6TwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6MwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6LwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6nwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6áwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6swhGO3ZxkPOTkF6qjnukvse6swjx0LJg6twhGO3ZxkPOTkF6qjnukvse6swjx0LJg6rwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6owhGO3ZxkPOTkF6qjnukvse6swjx0LJg6jwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6
whGO3ZxkPOTkF6qjnukvse6swjx0LJg6
whGO3ZxkPOTkF6qjnukvse6swjx0LJg6AwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6PwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6IwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6_whGO3ZxkPOTkF6qjnukvse6swjx0LJg6KwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6EwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6YwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6=whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6'whGO3ZxkPOTkF6qjnukvse6swjx0LJg6'whGO3ZxkPOTkF6qjnukvse6swjx0LJg6
whGO3ZxkPOTkF6qjnukvse6swjx0LJg6
whGO3ZxkPOTkF6qjnukvse6swjx0LJg6dwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6fwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6cwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6hwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6cwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6kwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6_whGO3ZxkPOTkF6qjnukvse6swjx0LJg6awhGO3ZxkPOTkF6qjnukvse6swjx0LJg6uwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6twhGO3ZxkPOTkF6qjnukvse6swjx0LJg6hwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6(whGO3ZxkPOTkF6qjnukvse6swjx0LJg6)whGO3ZxkPOTkF6qjnukvse6swjx0LJg6:whGO3ZxkPOTkF6qjnukvse6swjx0LJg6
whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6kwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ywhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6=whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6rwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6qwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6uwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6swhGO3ZxkPOTkF6qjnukvse6swjx0LJg6twhGO3ZxkPOTkF6qjnukvse6swjx0LJg6.whGO3ZxkPOTkF6qjnukvse6swjx0LJg6hwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6awhGO3ZxkPOTkF6qjnukvse6swjx0LJg6dwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6rwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6swhGO3ZxkPOTkF6qjnukvse6swjx0LJg6.whGO3ZxkPOTkF6qjnukvse6swjx0LJg6gwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6twhGO3ZxkPOTkF6qjnukvse6swjx0LJg6(whGO3ZxkPOTkF6qjnukvse6swjx0LJg6'whGO3ZxkPOTkF6qjnukvse6swjx0LJg6XwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6-whGO3ZxkPOTkF6qjnukvse6swjx0LJg6AwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6PwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6IwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6-whGO3ZxkPOTkF6qjnukvse6swjx0LJg6KwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ywhGO3ZxkPOTkF6qjnukvse6swjx0LJg6'whGO3ZxkPOTkF6qjnukvse6swjx0LJg6)whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6owhGO3ZxkPOTkF6qjnukvse6swjx0LJg6rwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6rwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6qwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6uwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6swhGO3ZxkPOTkF6qjnukvse6swjx0LJg6twhGO3ZxkPOTkF6qjnukvse6swjx0LJg6.whGO3ZxkPOTkF6qjnukvse6swjx0LJg6awhGO3ZxkPOTkF6qjnukvse6swjx0LJg6rwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6gwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6swhGO3ZxkPOTkF6qjnukvse6swjx0LJg6.whGO3ZxkPOTkF6qjnukvse6swjx0LJg6gwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6twhGO3ZxkPOTkF6qjnukvse6swjx0LJg6(whGO3ZxkPOTkF6qjnukvse6swjx0LJg6'whGO3ZxkPOTkF6qjnukvse6swjx0LJg6awhGO3ZxkPOTkF6qjnukvse6swjx0LJg6pwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6iwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6_whGO3ZxkPOTkF6qjnukvse6swjx0LJg6kwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ywhGO3ZxkPOTkF6qjnukvse6swjx0LJg6'whGO3ZxkPOTkF6qjnukvse6swjx0LJg6)whGO3ZxkPOTkF6qjnukvse6swjx0LJg6
whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6rwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6twhGO3ZxkPOTkF6qjnukvse6swjx0LJg6uwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6rwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6nwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6kwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ewhGO3ZxkPOTkF6qjnukvse6swjx0LJg6ywhGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6=whGO3ZxkPOTkF6qjnukvse6swjx0LJg6=whGO3ZxkPOTkF6qjnukvse6swjx0LJg6 whGO3ZxkPOTkF6qjnukvse6swjx0LJg6AwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6PwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6IwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6_whGO3ZxkPOTkF6qjnukvse6swjx0LJg6KwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6EwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6YwhGO3ZxkPOTkF6qjnukvse6swjx0LJg6

# ── Naše NS a org keywords ────────────────────────────────────────────────────
OUR_NS = [
    'swan.sk', 'wy.sk', 'wydns.net',
    'webhouse.sk', 'webglobe.sk', 'wg.sk',
    'nextra.sk', 'webglobe.com', 'webhouseserver.sk'
]
OUR_ORG = ['swan', 'webhouse', 'webglobe', 'benestra', 'nextra', 'gfd-net']

WHOIS_SERVERS = {
    'sk':  'whois.sk-nic.sk',
    'com': 'whois.verisign-grs.com',
    'net': 'whois.verisign-grs.com',
    'org': 'whois.pir.org',
    'eu':  'whois.eu',
    'cz':  'whois.nic.cz',
    'at':  'whois.nic.at',
    'biz': 'whois.biz',
    'info':'whois.afilias.net',
    'io':  'whois.nic.io',
    'us':  'whois.nic.us',
    'de':  'whois.denic.de',
    'nl':  'whois.domain-registry.nl',
}

def whois_query(domain, server, timeout=10):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        s.connect((server, 43))
        s.send(f'{domain}\r\n'.encode())
        chunks = []
        while True:
            try:
                data = s.recv(4096)
                if not data: break
                chunks.append(data)
            except socket.timeout:
                break
        s.close()
        return b''.join(chunks).decode('utf-8', errors='replace')
    except:
        return None

def whodat_fallback(domain):
    try:
        r = requests.get(f'https://who-dat.as93.net/{domain}',
                        headers={'Accept': 'application/json'}, timeout=10)
        if not r.ok: return None, None, None
        data = r.json()
        d = data.get('domain', data)
        registrar = registrant = expiration = None
        for ev in (d.get('events') or []):
            if ev.get('eventAction') == 'expiration':
                expiration = (ev.get('eventDate') or '')[:10]
        for ent in (d.get('entities') or []):
            if 'registrar' in (ent.get('roles') or []):
                vcard = ent.get('vcardArray')
                if vcard and len(vcard) > 1:
                    for f in vcard[1]:
                        if f[0] == 'fn': registrar = f[3]; break
                if not registrar: registrar = ent.get('handle')
                break
        if not registrar and data.get('registrar'):
            reg = data['registrar']
            registrar = reg if isinstance(reg, str) else reg.get('name')
        return registrar, registrant, expiration
    except:
        return None, None, None

DATE_FORMATS = ['%Y-%m-%d', '%d.%m.%Y', '%d/%m/%Y', '%Y/%m/%d']

def parse_date(s):
    s = s.strip().split('T')[0][:10]
    for fmt in DATE_FORMATS:
        try: return datetime.strptime(s, fmt).strftime('%Y-%m-%d')
        except: continue
    return None

def parse_whois(text):
    registrar = registrant = expiration = None
    if not text: return registrar, registrant, expiration

    lines = text.splitlines()
    registrar_patterns = [r'^registrar:\s*(.+)', r'^registrar name:\s*(.+)', r'^reg-id:\s*(.+)']
    registrant_patterns = [r'^registrant name:\s*(.+)', r'^registrant organization:\s*(.+)', r'^registrant:\s*(.+)', r'^org:\s*(.+)', r'^owner:\s*(.+)']
    expiry_patterns = [r'^expir\w*:\s*(.+)', r'^valid until:\s*(.+)', r'^paid-till:\s*(.+)', r'^renewal date:\s*(.+)', r'^registry expiry date:\s*(.+)']

    in_registrant_block = False
    in_registrar_block = False

    for line in lines:
        l = line.strip().lower()
        orig = line.strip()

        if re.match(r'^domain registrant:\s*', l):
            in_registrant_block = True; in_registrar_block = False; continue
        if re.match(r'^registrar:\s*', l):
            in_registrar_block = True; in_registrant_block = False
            if not registrar:
                val = orig[orig.find(':')+1:].strip()
                if val and val not in ('', '-', 'n/a'): registrar = val
            continue

        if in_registrant_block and not registrant:
            m = re.match(r'^name:\s*(.+)', l)
            if m: registrant = orig[orig.find(':')+1:].strip(); in_registrant_block = False; continue
            if not l: in_registrant_block = False

        if in_registrar_block and not registrar:
            m = re.match(r'^name:\s*(.+)', l)
            if m:
                registrar = orig[orig.find(':')+1:].strip(); in_registrar_block = False; continue
            if not l: in_registrar_block = False

        if not registrar:
            for pat in registrar_patterns:
                m = re.match(pat, l)
                if m:
                    val = m.group(1).strip()
                    if val and val not in ('', '-', 'n/a'):
                        registrar = orig[orig.find(':')+1:].strip()
                    break

        if not registrant:
            for pat in registrant_patterns:
                m = re.match(pat, l)
                if m:
                    val = m.group(1).strip()
                    if val and val not in ('', '-', 'n/a'):
                        registrant = orig[orig.find(':')+1:].strip()
                    break

        if not expiration:
            for pat in expiry_patterns:
                m = re.match(pat, l)
                if m:
                    date = parse_date(m.group(1).strip())
                    if date: expiration = date
                    break

    return registrar, registrant, expiration

def dns_lookup(domain, rtype):
    try:
        resolver = dns.resolver.Resolver()
        resolver.nameservers = ['8.8.8.8', '8.8.4.4']
        resolver.timeout = 5
        resolver.lifetime = 5
        answers = resolver.resolve(domain, rtype)
        if rtype == 'NS': return [str(r.target).rstrip('.').lower() for r in answers]
        if rtype == 'MX': return [str(r.exchange).rstrip('.').lower() for r in sorted(answers, key=lambda x: x.preference)]
        if rtype == 'A':  return [str(r) for r in answers]
    except:
        return []

def ip_owner(ip):
    try:
        for url in [f'https://rdap.arin.net/registry/ip/{ip}', f'https://rdap.db.ripe.net/ip/{ip}']:
            try:
                r = requests.get(url, timeout=8, headers={'Accept': 'application/rdap+json'})
                if not r.ok: continue
                data = r.json()
                name = data.get('name')
                if name: return name
                for ent in (data.get('entities') or []):
                    vcard = ent.get('vcardArray')
                    if vcard and len(vcard) > 1:
                        for f in vcard[1]:
                            if f[0] == 'fn' and f[3]: return f[3]
            except: continue
    except: pass
    return None

def is_our_ns(ns):
    n = ns.lower().rstrip('.')
    return any(n == o or n.endswith('.' + o) for o in OUR_NS)

def ns_status(ns_list):
    if not ns_list: return '?'
    ours = [n for n in ns_list if is_our_ns(n)]
    if len(ours) == len(ns_list): return 'ano'
    if ours: return 'ciastocne'
    return 'nie'

@app.route('/whois')
def whois():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401
    domain = request.args.get('domain', '').strip().lower()
    if not domain:
        return jsonify({'error': 'Chýba parameter domain'}), 400

    tld = domain.rsplit('.', 1)[-1]
    server = WHOIS_SERVERS.get(tld, 'whois.iana.org')

    text = whois_query(domain, server)
    registrar, registrant, expiration = parse_whois(text)

    if not registrar and not expiration:
        registrar_fb, registrant_fb, expiration_fb = whodat_fallback(domain)
        if registrar_fb: registrar = registrar_fb
        if registrant_fb: registrant = registrant_fb
        if expiration_fb: expiration = expiration_fb

    ns   = dns_lookup(domain, 'NS')
    mx   = dns_lookup(domain, 'MX')
    ips  = dns_lookup(domain, 'A')
    ip   = ips[0] if ips else None
    owner = ip_owner(ip) if ip else None
    owner_ours = any(k in (owner or '').lower() for k in OUR_ORG)

    days = None
    if expiration:
        try: days = (datetime.strptime(expiration, '%Y-%m-%d') - datetime.now()).days
        except: pass

    return jsonify({
        'domain':       domain,
        'registrar':    registrar or '',
        'registrant':   registrant or '',
        'expiration':   expiration or '',
        'days_left':    days,
        'ns':           ns,
        'u_nas':        ns_status(ns),
        'mx':           mx,
        'ip':           ip or '',
        'ip_owner':     owner or '',
        'hosting_unas': 'ano' if owner_ours else ('nie' if owner else '?'),
    })

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
