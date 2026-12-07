import json, os, urllib.request, urllib.error
BASE = os.environ.get('COMPOSIO_BASE', 'https://backend.composio.dev/api/v3.1')
KEY = (os.environ.get('COMPOSIO_API_KEY', '') or '').strip().strip('"\'').strip()
if not KEY:
    raise SystemExit('COMPOSIO_API_KEY is NOT SET')

def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    for hdr in ('x-api-key', 'x-consumer-api-key'):
        req = urllib.request.Request(BASE + path, data=data, method=method,
                                     headers={hdr: KEY, 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code == 401 and hdr == 'x-api-key':
                continue
            return {'http_error': e.code, 'body': e.read().decode()[:300]}
    return {'http_error': 401}

r = call('GET', '/connected_accounts?toolkit_slugs=instagram&statuses=ACTIVE&limit=50')
items = r.get('items') or r.get('data') or []
print('ACTIVE instagram accounts:', len(items))
for it in items:
    cid, uid = it.get('id'), it.get('user_id')
    u = call('POST', '/tools/execute/INSTAGRAM_GET_USER_INFO', {'arguments': {}, 'connected_account_id': cid, 'user_id': uid})
    d = u.get('data', u) or {}
    d = d.get('data', d) if isinstance(d, dict) else {}
    print(cid, '|', uid, '|', d.get('username'), '|', d.get('account_type'), '|', d.get('followers_count'), '|', (d.get('biography') or '')[:60].replace('\n', ' '), '' if d.get('username') else str(u)[:200])

# Read only: when each account was connected and its newest posts.
for it in items:
    cid, uid = it.get('id'), it.get('user_id')
    m = call('POST', '/tools/execute/INSTAGRAM_GET_IG_USER_MEDIA', {'arguments': {'ig_user_id': 'me', 'fields': 'permalink,timestamp', 'limit': 5}, 'connected_account_id': cid, 'user_id': uid})
    d = m.get('data', m)
    while isinstance(d, dict) and 'data' in d:
        d = d['data']
    print('MEDIA', cid, 'connected', it.get('created_at'), [(x.get('timestamp'), x.get('permalink')) for x in d] if isinstance(d, list) else str(m)[:200])
