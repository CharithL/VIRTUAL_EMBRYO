"""Reproduce the CHARITH HOSTA audit with Python 3.9+ and its standard library.

Usage: python check_hosta.py [directory containing the two original workbooks]
Inputs: 41556_2026_2128_MOESM3_ESM.xlsx and 41556_2026_2128_MOESM4_ESM.xlsx
Source: Jiang et al., https://doi.org/10.1038/s41556-026-02128-y
Outputs JSON to stdout. Reads the specified source sheets without changing them.
No raw sequencing data or network access is needed. The grouped heatmap checks
are descriptive, with no inference of cell lineage, mouse transfer or causation.
"""
from collections import Counter, defaultdict
from decimal import Decimal as D
from pathlib import Path
import argparse
import hashlib
import json
import posixpath
from statistics import mean
import xml.etree.ElementTree as ET
from zipfile import ZipFile

BINS = ('CS7-8', 'CS9-10', 'CS11-13')
TOL = D('0.000001')


def read_sheet(path, name):
    """Read cell coordinates and stored values from these publisher workbooks."""
    with ZipFile(path) as z:
        labels = [''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        sheets = ET.fromstring(z.read('xl/workbook.xml')).find('{*}sheets')
        sheet = next(s for s in sheets if s.get('name') == name)
        rel_id = next(v for k, v in sheet.attrib.items() if k.endswith('}id'))
        rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
        target = next(r.get('Target') for r in rels if r.get('Id') == rel_id)
        sheet_xml = posixpath.normpath(posixpath.join('xl', target)).lstrip('/')
        rows = {}
        for row in ET.fromstring(z.read(sheet_xml)).findall('.//{*}row'):
            fields = {}
            for c in row.findall('{*}c'):
                val = c.findtext('{*}v')
                if val is None:
                    continue
                col = c.get('r').rstrip('0123456789')
                fields[col] = labels[int(val)] if c.get('t') == 's' else val
            rows[int(row.get('r'))] = fields
        return rows


def samples(path):
    by_stage = defaultdict(Counter)
    for n, field, unit, assay in [(2, 'E', 'filtered_cells', 'sc_embryos'),
                                  (3, 'D', 'sections', 'spatial_embryos')]:
        rows = read_sheet(path, f'Supplementary Table {n}')
        for r in rows.values():
            if r.get('A', '').startswith('CS'):
                stage = r['A'].split('-')[0]
                by_stage[stage][assay] += 1
                by_stage[stage][unit] += int(r[field])
        published = next(int(r[field]) for r in rows.values() if r.get('C','').strip() == 'Total')
        if sum(x[unit] for x in by_stage.values()) != published:
            raise ValueError(f'Table {n} does not reconcile to its published total.')
    return by_stage


def diagnostic(path):
    rows = read_sheet(path, 'Extended Data Fig. 5c')
    cols = {v: k for k, v in rows[2].items() if k != 'A'}
    groups = [{k.split('_')[1] for k in cols if k.startswith(b + '_')} for b in BINS]
    shared = sorted(set.intersection(*groups), key=int)
    genes, repeated = {}, []
    for n, r in rows.items():
        if n <= 2 or not r:
            continue
        values = {key: D(r[col]) for key, col in cols.items()}
        gene = r['A']
        if gene in genes:
            if values != genes[gene]:
                raise ValueError('Conflicting entries for ' + gene)
            repeated.append(gene)
        genes[gene] = values
    def triplet(gene, group):
        return tuple(genes[gene][b + '_' + group] for b in BINS)
    pairs = [triplet(g, k) for k in shared for g in genes]
    high = sum(m > max(a, z) + TOL for a, m, z in pairs)
    low = sum(m < min(a, z) - TOL for a, m, z in pairs)
    overshoot = [max(m-max(a,z), min(a,z)-m) for a,m,z in pairs]
    return {
        'bins': BINS, 'all_group_count': len(set.union(*groups)), 'shared_group_ids': shared,
        'unique_gene_labels': len(genes), 'identical_rows_removed': repeated,
        'comparisons': len(pairs), 'tolerance_in_sheet_units': float(TOL),
        'above_both': high, 'below_both': low, 'outside': high + low,
        'percent_outside': round(100 * (high + low) / len(pairs), 3),
        'outside_by_more_than_0.1': sum(x > D('0.1') for x in overshoot),
        'mean_absolute_error_in_sheet_units': {
            'copy_early': float(mean(abs(m-a) for a,m,z in pairs)),
            'average_endpoints': float(mean(abs(m-(a+z)/2) for a,m,z in pairs)),
            'copy_late': float(mean(abs(m-z) for a,m,z in pairs))},
        'example_NOG_group_4_I51_to_K51': list(map(float, triplet('NOG', '4'))),
        'scope': 'Selected grouped figure data. No independent validation or cross-species test.'
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', nargs='?', type=Path, default=Path.cwd())
    args = parser.parse_args()
    inputs = [args.directory / f'41556_2026_2128_MOESM{i}_ESM.xlsx' for i in (3, 4)]
    out = {'sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
           'stage_counts': samples(inputs[0]), 'heatmap': diagnostic(inputs[1])}
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
