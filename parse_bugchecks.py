import re
import sys
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

src = Path(r'C:\Users\sunil\rule_kb_webdocs\bug-check-code-reference.md')
text = src.read_text(encoding='utf-8')

rows = []
pattern = re.compile(r'\|\s*(0x[0-9A-Fa-f]+)\s*\|\s*\[\*\*([^*]+)\*\*\]\s*\(([^)]+)\)\s*\|')
for m in pattern.finditer(text):
    code, name, link = m.groups()
    name = name.replace('\\_', '_')
    rows.append((code, name, link))

print(f'Parsed {len(rows)} bug check codes')
if rows:
    print('First 5:', rows[:5])
    print('Last 5:', rows[-5:])

out = Path(r'C:\Users\sunil\rule_kb_webdocs\bug-check-code-index.md')
base = 'https://learn.microsoft.com/zh-tw/windows-hardware/drivers/debugger/'
with open(out, 'w', encoding='utf-8') as f:
    f.write('# Windows Bug Check Code Index\n\n')
    f.write('Generated from Microsoft Learn: ')
    f.write('https://learn.microsoft.com/zh-tw/windows-hardware/drivers/debugger/bug-check-code-reference2\n\n')
    for code, name, link in rows:
        abs_link = link if link.startswith('http') else base + link
        f.write(f'## {code} {name}\n\n')
        f.write(f'[Microsoft Learn: {name}]({abs_link})\n\n')

print(f'Wrote {out} with {len(rows)} entries')
