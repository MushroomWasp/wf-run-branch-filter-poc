import re, os
p = '.git/config'
s = open(p).read() if os.path.exists(p) else ''
print("=== Q1: is a credential on disk in .git/config before any install ran? ===")
m = re.search(r'https://([^:/]*):([A-Za-z0-9_\-]+)@github\.com', s)
if m:
    tok = m.group(2)
    print("RESULT: YES - basic-auth credential persisted")
    print("  user  =", m.group(1))
    print("  token = <%s...> length=%d  (VALUE DELIBERATELY NOT PRINTED)" % (tok[:4], len(tok)))
else:
    print("RESULT: no basic-auth URL credential in .git/config")
found = False
for line in s.splitlines():
    if 'extraheader' in line.lower():
        found = True
        key = line.strip().split('=')[0].strip()
        val = line.strip().split('=', 1)[1].strip() if '=' in line else ''
        b64 = val.split()[-1] if val else ''
        print("RESULT: YES - extraheader persisted")
        print("  key   =", key)
        print("  value = AUTHORIZATION: basic <base64 len=%d>  (VALUE DELIBERATELY NOT PRINTED)" % len(b64))
if not found:
    print("  (no http.*.extraheader entry)")
print("=== config section names only (no values) ===")
for line in s.splitlines():
    t = line.strip()
    if t.startswith('[') or t.split('=')[0].strip() in ('url','fetch','remote'):
        print("  ", t if t.startswith('[') else t.split('=')[0].strip())
