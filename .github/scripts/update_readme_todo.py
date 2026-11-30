from pathlib import Path
import re

readme = Path("README.md")
lines = readme.read_text().splitlines()

line_map = {
    "luffy/deepscaler/utils.py": {
        45: None,
        46: None,
        47: None,
        48: None,
        49: None,
        50: 45,
        51: 46,
        52: 47,
        88: 107,
        89: 108,
        90: 109,
        91: 110,
        92: 111,
        93: 112,
        94: 113,
        95: 114,
    },
    "luffy/verl/verl/protocol.py": {
        114: None,
        115: None,
        116: None,
        117: 114,
        118: 115,
        131: None,
        132: None,
        133: 136,
        134: None,
        135: 137,
        156: 169,
        252: 265,
        338: 351,
    },
}

pattern = re.compile(r"^- \[ \] \*\*(.+?):(\d+)\*\* - (.*)$")
output = []
removed = 0
updated = 0

for line in lines:
    match = pattern.match(line)
    if not match:
        output.append(line)
        continue

    path, old_line, text = match.group(1), int(match.group(2)), match.group(3)
    if path not in line_map or old_line not in line_map[path]:
        output.append(line)
        continue

    new_line = line_map[path][old_line]
    if new_line is None:
        removed += 1
        continue

    if new_line != old_line:
        updated += 1
    output.append(f"- [ ] **{path}:{new_line}** - {text}")

assert removed == 11, f"expected 11 removals, got {removed}"
assert updated == 18, f"expected 18 line updates, got {updated}"

readme.write_text("\n".join(output) + "\n")
print(f"Updated README.md: {removed} removals, {updated} line updates")
