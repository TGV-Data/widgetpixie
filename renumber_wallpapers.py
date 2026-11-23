import json
from pathlib import Path

p = Path(r"c:\diy_widget_data\wallpapers.json")
if not p.exists():
    print("wallpapers.json not found")
    raise SystemExit(1)

data = json.loads(p.read_text(encoding='utf-8'))

new = []
for i, item in enumerate(data, start=1):
    new_item = dict(item)
    new_item['id'] = i
    new.append(new_item)

p.write_text(json.dumps(new, ensure_ascii=False, indent=2), encoding='utf-8')
print(f"Renumbered {len(new)} items in {p}")
