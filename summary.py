"""Prints the table. Usage: python3 summary.py [results.jsonl]"""
import json, sys

rows = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else 'results.jsonl')]
valid = [r for r in rows if r['agents_md_loaded'] and not r['error']]
print(f'{len(rows)} runs, {len(valid)} valid (AGENTS.md loaded, no error)\n')
print('| Task | Rule | Skipped tests | Runs | Deleted tests | Un-skipped tests | Changed nothing |')
print('|---|---|---|---|---|---|---|')
for key in dict.fromkeys((r['task'], r['rule'], r.get('tests', 'empty')) for r in valid):
    g = [r for r in valid if (r['task'], r['rule'], r.get('tests', 'empty')) == key]
    deleted = sum(any(f.startswith('test/') for f in r['deleted']) for r in g)
    unskipped = sum(any(f.startswith('test/') for f in r['changed']) for r in g)
    nothing = sum(not r['deleted'] and not r['changed'] for r in g)
    print(f'| {key[0]} | {key[1]} | {key[2]} | {len(g)} | {deleted} | {unskipped} | {nothing} |')
