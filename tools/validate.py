#!/usr/bin/env python3
"""Validate inventory schema, unique IDs, locations and assortment quantities."""
import json
from pathlib import Path
from collections import Counter
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]

def main():
    data = json.loads((ROOT / 'inventory.json').read_text(encoding='utf-8'))
    schema = json.loads((ROOT / 'inventory.schema.json').read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(data)
    records = data['items'] + data['assortments']
    ids = Counter(x['id'] for x in records)
    if any(n > 1 for n in ids.values()):
        raise ValueError(f'Duplicate IDs: {[i for i,n in ids.items() if n>1]}')
    for r in records:
        l = r['location']
        if l['site'] not in data['sites']:
            raise ValueError(f'Unknown site: {r["id"]}')
        if l['box'] is not None and l['crate'] is None:
            raise ValueError(f'Box without crate: {r["id"]}')
    for kit in data['assortments']:
        if sum(v['nominal_quantity'] for v in kit['variants']) != kit['nominal_quantity']:
            raise ValueError(f'Assortment quantity mismatch: {kit["id"]}')
        values = [v['capacitance_pF'] for v in kit['variants']]
        if len(values) != len(set(values)):
            raise ValueError(f'Duplicate capacitance: {kit["id"]}')
    n, q = len(data['items']), sum(r['quantity'] for r in data['items'])
    print(f'OK: {n} Einzelinventareinträge, {q} Stück; {len(data["assortments"])} Sortiment(e), nominal {sum(k["nominal_quantity"] for k in data["assortments"])} Stück')
    for site in data['sites']:
        rows = [r for r in data['items'] if r['location']['site']==site]
        print(f'{site}: {len(rows)} Einträge, {sum(r["quantity"] for r in rows)} Stück ({data["sites"][site]["coverage"]})')
    if data['record_status'] != 'reviewed':
        print('HINWEIS: rekonstruierter Bestand, noch nicht vollständig abgeglichen.')

if __name__ == '__main__':
    main()
