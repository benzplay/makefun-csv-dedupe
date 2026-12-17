"""Write the judged Node program (main.mjs) to /output/entry.txt.

One-pass CSV dedupe: indexOf line scan (no split array, no CSV parsing,
rows compared as whole lines), one Set lookup per row via the size trick,
header emitted once unchanged and never entered into the seen set, so a
data row equal to the header is kept. A single trailing empty line is
never seen by the scan; a second one is a real empty row, kept once.
CRLF survives byte-exact because \\r stays inside the line slice.
"""
import os

ENTRY = r"""// main.mjs - one-pass CSV dedupe, whole-line compare, first wins.
// Header once unchanged, never in seen (a data row equal to it
// survives). indexOf scan: no split array. Set size trick: one
// lookup per row. One trailing empty line is never scanned; a
// second is a real empty row, kept once. \r stays in the slice,
// so CRLF round-trips byte-exact.
import { readFileSync as R, writeFileSync as W, readdirSync as D } from 'node:fs';
for (const f of D('/input')) {
  if (!f.endsWith('.in')) continue;
  const s = R('/input/' + f, 'utf8'), seen = new Set(), out = [];
  let i = 0, head = true;
  while (i < s.length) {
    let j = s.indexOf('\n', i);
    if (j < 0) j = s.length;
    const line = s.slice(i, j);
    i = j + 1;
    if (head) { head = false; out.push(line); continue; }
    const n = seen.size;
    seen.add(line);
    if (seen.size > n) out.push(line);
  }
  W('/output/' + f.slice(0, -3) + '.out', out.length ? out.join('\n') + '\n' : '');
}
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
