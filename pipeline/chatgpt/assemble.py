import re
import json, glob, base64, io, os
from PIL import Image
parts = {}
for f in glob.glob('/tmp/claude-tool-results/*/mcp-remote-devices-Claude_Browser__javascript_tool-*.txt'):
    try: d = json.load(open(f))
    except Exception: continue
    for x in d:
        t = x.get('text', '')
        for seg in t.split('§'):
            seg = seg.strip().strip('"')
            if 'CH:' not in seg: continue
            seg = seg[seg.index('CH:'):]
            _, n, i, tot, data = seg.split(':', 4)
            data = data.split('"')[0].split('\\n')[0]
            data = re.sub(r'[^A-Za-z0-9+/=]', '', data)
            parts.setdefault(n, {}).setdefault(int(tot), {})[int(i)] = data
WANT={x[0] for x in json.load(open('/tmp/bN/prompts.json'))}
for n, ch in sorted(parts.items()):
    if n not in WANT: continue
    full = [t for t in ch if len(ch[t]) >= t and t > 1 or (t == 1 and len(ch[t][0]) > 0)]
    if not full:
        print('incomplete', n, {t: sorted(v) for t, v in ch.items()}); continue
    t = max(full); data = ''.join(ch[t][i] for i in range(t))
    out = f'/tmp/bN/src/{n}.png'
    try:
        im = Image.open(io.BytesIO(base64.b64decode(data))); im.load()
    except Exception as e:
        print('bad', n, e); continue
    if not os.path.exists(out): im.convert('RGB').save(out); print('saved', n, im.size)
