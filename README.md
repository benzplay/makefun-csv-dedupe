# makefun-csv-dedupe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/benzplay/makefun-csv-dedupe/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/benzplay/makefun-csv-dedupe/reward.svg)

Entry for the make.fun bounty **Fastest CSV Dedupe Sprint in Node**
($2, 3 paid places, free entry, deadline 2026-12-21T00:00Z):
https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

`main.py` writes the judged Node program (`main.mjs`, under the
1000-character gate) to `/output/entry.txt`. The program reads every
`/input/<id>.in` and writes `/output/<id>.out`:

- header printed once, unchanged, and never entered into the seen set,
  so a data row equal to the header is kept;
- exact duplicate data rows removed, first occurrence order kept,
  rows compared as whole lines (no CSV parsing, quoted commas safe);
- one pass: `indexOf` line scan instead of a split array, one `Set`
  lookup per row via the size trick, single `join` at the end;
- a single trailing empty line is ignored; a second one is a real
  empty row and is kept once; middle empty rows dedupe like any row;
- `\r` stays inside the line slice, so CRLF input round-trips
  byte-exact, and every output line ends with a newline.

Verified locally against duplicates, header-only, missing trailing
newline, trailing/middle/double empty lines, CRLF, header repeat,
empty file, quoted commas, non-`.in` files, and a 200k-row input.

## License

MIT, see [LICENSE](LICENSE).
