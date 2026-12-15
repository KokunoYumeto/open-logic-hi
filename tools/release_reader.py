#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Convert a Hindi XDV using the pinned supplied glyph-link helpers.

The helpers verify page pixels, text, glyph coverage, and annotation relations.
This wrapper applies no bookmark-title replacements or edition layout changes.
Run without Python optimization because the converter uses assertions as gates.
"""
from pathlib import Path
import argparse
import csv
import gzip
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def read_pins(mode):
    path = Path(__file__).with_name('reader-release-helper-pins.tsv')
    with path.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream, delimiter='\t'))
    assert len(rows) == 12 and {row['mode'] for row in rows} == {'short', 'long'}
    selected = [row for row in rows if row['mode'] == mode]
    assert len(selected) == 6 and len({row['helper'] for row in selected}) == 6
    return {row['helper']: (row['upstream_sha256'], row['installed_sha256']) for row in selected}


def check_dependencies():
    if not __debug__:
        raise RuntimeError('Run Python without -O: helper assertions are required')
    expected = {}
    requirements = Path(__file__).with_name('requirements-release-reader.txt')
    for line in requirements.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if line and not line.startswith('#'):
            package, version = line.split('==', 1)
            expected[package] = version
    assert set(expected) == {'PyMuPDF', 'pypdf', 'fonttools'}
    observed = {package: importlib.metadata.version(package) for package in expected}
    assert observed == expected, ('Release converter dependency differs', expected, observed)
    return observed



HINDI_OWNED_INK_PARTITION = r'''
def owned_ink_partition(glyph, glyphs, scope_id, root):
    """Cover owned ink by exact cells; discard only proved empty cells.

    Closed cells tile the original outward-rounded glyph enclosure. Retained
    cells pass the existing foreign-ink test. A discarded cell passes that
    same test against the owned glyph itself, including zero nonzero-winding
    number. An undecidable cell remains unresolved, including at the finest
    representable millipoint. No separation predicate is altered here.
    """
    candidates = [g for g in glyphs if g['scope'] != scope_id and g['bounds'] is not None
                  and overlaps(g['bounds'], root)]
    nodes, retained, discarded, unresolved = [], [], [], []
    assert contains(root, glyph['bounds'])
    supported = glyph['render'] == 0 and all(len(pts) <= 3 for _, _, pts in segments(glyph['outline']))
    def visit(cell):
        node_id = len(nodes)
        node = {'id': node_id, 'rect': rat(cell)}
        nodes.append(node)
        relatives = []
        for foreign_glyph in candidates:
            if not overlaps(foreign_glyph['bounds'], cell):
                continue
            good, relation = separation(foreign_glyph, cell)
            relatives.append({'foreign_glyph_ordinal': foreign_glyph['ordinal'],
                'foreign_scope': foreign_glyph['scope'], 'font_xref': foreign_glyph['font'].xref,
                'character_code': foreign_glyph['code'], 'render_mode': int(foreign_glyph['render']),
                'exact_disjoint': good, 'relation': relation})
        if all(row['exact_disjoint'] for row in relatives):
            node.update(kind='retained', foreign_glyph_candidates=relatives)
            retained.append(node_id)
            return node_id
        empty, relation = separation(glyph, cell) if supported else (False, {'status': 'OWNED_OUTLINE_REQUIRES_REFINEMENT'})
        if empty:
            node.update(kind='proved_empty_owned_ink', owned_ink_separation=relation)
            discarded.append(node_id)
            return node_id
        grid = [int(value*1000) for value in cell]
        assert all(F(value, 1000) == coordinate for value, coordinate in zip(grid, cell))
        widths = [grid[2]-grid[0], grid[3]-grid[1]]
        axis = 0 if widths[0] >= widths[1] else 1
        if not supported or widths[axis] < 2:
            node.update(kind='unresolved', foreign_glyph_candidates=relatives, owned_ink_separation=relation)
            unresolved.append(node_id)
            return node_id
        cut = F((grid[axis]+grid[axis+2])//2, 1000)
        first, second = list(cell), list(cell)
        first[axis+2] = second[axis] = cut
        assert first[axis] < cut < second[axis+2]
        assert first[axis] == cell[axis] and second[axis+2] == cell[axis+2]
        assert first[1-axis] == second[1-axis] == cell[1-axis]
        assert first[3-axis] == second[3-axis] == cell[3-axis]
        node.update(kind='split', axis=axis, cut=[cut.numerator, cut.denominator],
                    children=[visit(first), visit(second)])
        return node_id
    assert visit(root) == 0
    assert [node['id'] for node in nodes] == list(range(len(nodes)))
    children = [child for node in nodes if node['kind'] == 'split' for child in node['children']]
    assert sorted(children) == list(range(1, len(nodes)))
    assert sorted(retained+discarded+unresolved) == [node['id'] for node in nodes if node['kind'] != 'split']
    return {'owned_glyph_ordinal': glyph['ordinal'], 'font_xref': glyph['font'].xref,
            'character_code': glyph['code'], 'render_mode': int(glyph['render']),
            'glyph_matrix': rat(glyph['matrix']), 'original_glyph_enclosure': rat(glyph['bounds']),
            'root_rect': rat(root), 'nodes': nodes, 'retained_cell_ids': retained,
            'discarded_empty_cell_ids': discarded, 'unresolved_cell_ids': unresolved,
            'root_contains_original_glyph_enclosure': True, 'every_parent_exactly_tiled': True,
            'every_discarded_cell_proved_empty_of_owned_ink': True,
            'every_retained_cell_foreign_ink_disjoint': True,
            'all_owned_ink_covered_and_foreign_ink_disjoint': not unresolved}


def owned_regions(groups, glyphs, scope_id, action_xref, partitions):
    """Leave passing boxes unchanged; refine only failing single-glyph boxes."""
    result = []
    for group, box in groups:
        failures = [g for g in glyphs if g['scope'] != scope_id and g['bounds'] is not None
                    and overlaps(g['bounds'], box) and not separation(g, box)[0]] if len(group) == 1 else []
        if failures:
            relation = owned_ink_partition(group[0], glyphs, scope_id, box)
            relation.update(partition_id=len(partitions), scope_id=scope_id, action_xref=action_xref)
            partitions.append(relation)
            if relation['all_owned_ink_covered_and_foreign_ink_disjoint']:
                for cell_id in relation['retained_cell_ids']:
                    cell = relation['nodes'][cell_id]
                    result.append((group, [F(*v) for v in cell['rect']], relation['partition_id'], cell_id))
                continue
        # A failed partition retains the original failing box. Its original
        # unresolved foreign relation is therefore still a mandatory failure.
        result.append((group, box, None, None))
    return result


'''


def adapt_hindi_rectangles(code):
    anchor = 'def glyph_plan(pdf, first=1, last=None, observer=None):'
    assert code.count(anchor) == 1 and 'def owned_ink_partition(' not in code
    code = code.replace(anchor, HINDI_OWNED_INK_PARTITION + anchor)
    before = '        page_proposals = []\n'
    assert code.count(before) == 1
    code = code.replace(before, before + '        page_partitions = []\n')
    before = '            for group, box in groups:\n'
    assert code.count(before) == 1
    code = code.replace(before, "            for group, box, partition_id, cell_id in owned_regions(groups, glyphs, a['scope_id'], a['xref'], page_partitions):\n")
    before = "                assert all(contains(box, g['bounds']) for g in group)\n"
    assert code.count(before) == 1
    code = code.replace(before, """                if partition_id is None:
                    assert all(contains(box, g['bounds']) for g in group)
                else:
                    partition = page_partitions[partition_id]
                    assert partition['all_owned_ink_covered_and_foreign_ink_disjoint']
                    assert cell_id in partition['retained_cell_ids']
                    assert rat(box) == partition['nodes'][cell_id]['rect']
""")
    before = "                       'every_owned_glyph_enclosure_contained': True, 'inside_page': inside,\n"
    assert code.count(before) == 1
    code = code.replace(before, """                       'every_owned_glyph_enclosure_contained': partition_id is None,
                       'every_owned_ink_partition_cell_contained': partition_id is not None,
                       'owned_ink_partition_id': partition_id, 'owned_ink_partition_cell_id': cell_id,
                       'inside_page': inside,
""")
    before = "        page_row['proposed_piece_ids'] = page_proposals\n"
    assert code.count(before) == 1
    code = code.replace(before, before + "        page_row['owned_ink_partitions'] = page_partitions\n")
    compile(code, 'olp_link_rectangles.py', 'exec')
    return code


def verify_hindi_partitions(plan):
    """Check the certificate's complete tiling and rectangle-cell identities."""
    from fractions import Fraction
    def rectangle(encoded):
        values = [Fraction(*value) for value in encoded]
        assert len(values) == 4 and values[0] < values[2] and values[1] < values[3]
        return values
    def separated(relation):
        assert relation['status'] == 'ALL_CURVES_STRICTLY_SEPARATED_FROM_CLOSED_STRIP'
        assert relation['exact_center_winding']['nonzero_winding_number'] == 0
    totals = dict(partitions=0, parent_divisions=0, retained_cells=0, proved_empty_cells=0, undecided_cells=0)
    for page in plan['all_page_ownership_relations']:
        proposals = [row for row in plan['proposed_rectangles'] if row['physical_page'] == page['physical_page']
                     and 'owned_glyph_ordinals' in row]
        partitions = page.get('owned_ink_partitions', [])
        assert [row['partition_id'] for row in partitions] == list(range(len(partitions)))
        for partition in partitions:
            totals['partitions'] += 1
            assert all(partition[key] for key in (
                'root_contains_original_glyph_enclosure', 'every_parent_exactly_tiled',
                'every_discarded_cell_proved_empty_of_owned_ink', 'every_retained_cell_foreign_ink_disjoint',
                'all_owned_ink_covered_and_foreign_ink_disjoint'))
            assert not partition['unresolved_cell_ids']
            root = rectangle(partition['root_rect'])
            original = rectangle(partition['original_glyph_enclosure'])
            assert root[0] <= original[0] and root[1] <= original[1] and root[2] >= original[2] and root[3] >= original[3]
            nodes = partition['nodes']
            assert [node['id'] for node in nodes] == list(range(len(nodes)))
            assert nodes[0]['rect'] == partition['root_rect']
            children, retained, discarded = [], [], []
            for node in nodes:
                cell = rectangle(node['rect'])
                assert all((value*1000).denominator == 1 for value in cell)
                kind = node['kind']
                if kind == 'split':
                    totals['parent_divisions'] += 1
                    a, b = node['children']
                    assert node['id'] < a < len(nodes) and node['id'] < b < len(nodes) and a != b
                    children.extend([a, b])
                    first, second = rectangle(nodes[a]['rect']), rectangle(nodes[b]['rect'])
                    axis = node['axis']; assert axis in (0, 1)
                    cut = Fraction(*node['cut'])
                    assert first[axis] == cell[axis] and second[axis+2] == cell[axis+2]
                    assert first[axis+2] == second[axis] == cut and cell[axis] < cut < cell[axis+2]
                    assert first[1-axis] == second[1-axis] == cell[1-axis]
                    assert first[3-axis] == second[3-axis] == cell[3-axis]
                elif kind == 'retained':
                    totals['retained_cells'] += 1
                    retained.append(node['id'])
                    for foreign in node['foreign_glyph_candidates']:
                        assert foreign['exact_disjoint']
                        separated(foreign['relation'])
                elif kind == 'proved_empty_owned_ink':
                    totals['proved_empty_cells'] += 1
                    discarded.append(node['id'])
                    separated(node['owned_ink_separation'])
                else:
                    raise AssertionError(('Unresolved or unknown owned-ink partition cell', node['id'], kind))
            assert sorted(children) == list(range(1, len(nodes)))
            assert retained == partition['retained_cell_ids'] and discarded == partition['discarded_empty_cell_ids']
            rows = [row for row in proposals if row.get('owned_ink_partition_id') == partition['partition_id']]
            assert sorted(row['owned_ink_partition_cell_id'] for row in rows) == sorted(retained)
            for row in rows:
                assert row['scope_id'] == partition['scope_id'] and row['action_xref'] == partition['action_xref']
                assert row['owned_glyph_ordinals'] == [partition['owned_glyph_ordinal']]
                assert row['rect'] == nodes[row['owned_ink_partition_cell_id']]['rect']
                assert row['inside_page'] and row['every_owned_ink_partition_cell_contained']
                assert not row['every_owned_glyph_enclosure_contained']
        for row in proposals:
            assert row['inside_page']
            partition_id = row.get('owned_ink_partition_id')
            if partition_id is None:
                assert row['every_owned_glyph_enclosure_contained']
                assert not row.get('every_owned_ink_partition_cell_contained', False)
            else:
                assert 0 <= partition_id < len(partitions)
    return totals


def prepare(upstream,target,long_job=False,helper_source=None):
 if not __debug__:
  raise RuntimeError('Run Python without -O: helper assertions are required')
 tools=Path(helper_source) if helper_source is not None else Path(upstream)/'locale/pnb/tools'
 target=Path(target);target.mkdir(parents=True,exist_ok=True)
 pins=read_pins('long' if long_job else 'short')
 sources={p.name:p for p in tools.glob('olp_*.py')}
 assert set(sources)==set(pins), 'The six pinned helper source files are required; see BUILD.md'
 assert {name:sha(p) for name,p in sources.items()}=={name:pair[0] for name,pair in pins.items()}, 'Helper source digest differs from the supplied snapshot'
 ledger=[]
 for p in sorted(tools.glob('olp_*.py')):
  dst=target/p.name
  code=p.read_text(encoding='utf-8')
  if p.stem=='olp_link_curves':
   # Reuse the upstream cubic-aware segment parser. Reject any suspicious stationary
   # point before using the same rational endpoint tangent and join calculations.
   code=code.replace('for command, subsegment, points in quad.segments(outline):',
       'from olp_link_geometry import segments as exact_segments\n    for command, subsegment, points in exact_segments(outline):')
   key='def stationary(points):'
   assert code.count(key)==1
   code=code.replace(key,key+'''
    if len(points)==4:
        # Derivative divided by three in Bernstein form. One strictly positive
        # (or strictly negative) coordinate on each open dyadic segment suffices.
        def verify(a,b,c,n):
            if any((min(v)>=0 and max(v)>0) or (min(v)<0 and max(v)<=0)
                   for v in zip(a,b,c)):
                return
            mid=lambda r,s: tuple((u+v)/2 for u,v in zip(r,s))
            d,e=mid(a,b),mid(b,c)
            z=mid(d,e)
            assert n<32 and any(z), ('unresolved cubic derivative',a,b,c)
            verify(a,d,z,n+1)
            verify(z,e,c,n+1)
        v=[tuple(y-x for x,y in zip(a,b)) for a,b in zip(points,points[1:])]
        verify(*v,0)
        return None
''')
  if p.stem=='olp_link_geometry':
   key="        elif op == 'Td':"
   assert code.count(key)==1
   code=code.replace(key,"        elif op == 'Tm':\n            assert inside and len(values)==6\n            tm=tlm=tuple(values)\n"+key)
  if p.stem=='olp_link_rectangles':
   if long_job:
    # Reuse identical user-space bounds within this one document and this one
    # chunk. The geometry key contains font, glyph code and all linear stroke
    # parameters. Placement and the current CTM are applied to each occurrence.
    assert code.count("        geometry.linear_cache.clear()")==1
    code=code.replace("        geometry.linear_cache.clear()", "        if len(geometry.linear_cache)>8192:geometry.linear_cache.clear()")
   a=code.index('    for first in range(1, limit + 1, 32):')
   b=code.index('        closed = subprocess.run(command)',a)
   c=code.index('        entry =',b)
   prefix=code[a:code.index('        command = [',a)]
   code=code[:a]+'''    from concurrent.futures import ThreadPoolExecutor
    queue={}
    pool=ThreadPoolExecutor(max_workers=int(os.environ.get('READER_WORKERS','3')))
'''+code[a:b]+'''        queue[first]=pool.submit(subprocess.run,command)
'''+prefix+'''        closed=queue[first].result()
'''+code[c:]
   code=code.replace("    execution.update({'glyph_merge_complete':","    pool.shutdown(wait=True)\n    execution.update({'glyph_merge_complete':")
   code=adapt_hindi_rectangles(code)
  compile(code,p.name,'exec')
  if not dst.exists() or dst.read_text(encoding='utf-8')!=code:
   staging=dst.with_suffix('.'+str(os.getpid()));staging.write_text(code,encoding='utf-8');staging.replace(dst)
  ledger.append((p,sha(p),sha(dst)))
 assert len(ledger)==6
 pins=read_pins('long' if long_job else 'short')
 assert {p.name:(before,after) for p,before,after in ledger}==pins, 'Supplied helper or release adapter differs from its pinned bytes'
 return (target/'olp_xdv_links.py').resolve()


def verify_certificate(source, pdf, certificate, mode, dependencies):
    import fitz

    with gzip.open(certificate, 'rt', encoding='utf-8') as stream:
        proof = json.load(stream)
    assert proof['status'] == 'pass'
    assert proof['source_xdv_sha256'] == sha(source)
    assert proof['final_pdf_sha256'] == sha(pdf)
    assert proof['helper_files'] == {name: pair[1] for name, pair in read_pins(mode).items()}
    assert proof['dependencies'] == dependencies
    assert proof['both_complete_byte_inverses_verified']
    assert not proof['plan']['unresolved']
    assert proof['plan']['all_glyphs_covered_and_foreign_ink_disjoint']
    verify_hindi_partitions(proof['plan'])
    with fitz.open(pdf) as document:
        pages = len(document)
    assert pages > 0
    assert [row['physical_page'] for row in proof['all_marked_page_relations']] == list(range(1, pages + 1))
    assert all(row['every_RGB_byte_equal'] and row['every_text_and_texttrace_field_equal']
               and row['all_original_link_records_equal'] for row in proof['all_marked_page_relations'])
    relation = proof['incremental_rectangle_relation']
    assert relation['all_original_stream_bytes_equal']
    assert relation['all_unselected_original_object_fields_equal']
    assert [row['physical_page'] for row in relation['all_page_fields']] == list(range(1, pages + 1))
    assert all(row['every_RGB_byte_equal'] and row['every_text_texttrace_and_paint_bbox_field_equal']
               for row in relation['all_page_fields'])
    return proof, pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream', type=Path, required=True,
                        help='English OpenLogic source root for accepted a699128f')
    parser.add_argument('--helper-source', type=Path,
                        help='Directory containing exactly the six pinned supplied olp_*.py helpers; default UPSTREAM/locale/pnb/tools')
    parser.add_argument('--target', choices=['complete', 'debug', 'sets', 'basics'], required=True)
    parser.add_argument('--xdv', type=Path, help='Converged native XDV')
    parser.add_argument('--output', type=Path, help='Release PDF; certificate uses the same stem')
    parser.add_argument('--check-helpers', action='store_true',
                        help='Only check dependency versions, source pins and generated helper pins; no TeX or PDF conversion')
    parser.add_argument('--keep-worker-evidence', action='store_true',
                        help='Retain the per-chunk worker files beside the PDF')
    parser.add_argument('--workers', type=int, default=3,
                        help='Concurrent 32-page glyph workers, 1 to 32 (default 3)')
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('--workers must be between 1 and 32')
    if not args.check_helpers and (args.xdv is None or args.output is None):
        parser.error('--xdv and --output are required unless --check-helpers is used')
    dependencies = check_dependencies()
    upstream = args.upstream.resolve()
    assert (upstream / 'sty/open-logic.sty').is_file(), 'English source root is missing'
    helper_source = args.helper_source.resolve() if args.helper_source else None
    long_job = args.target in ('complete', 'debug')
    mode = 'long' if long_job else 'short'
    if args.check_helpers:
        with tempfile.TemporaryDirectory(prefix='olp-hi-helper-check-') as scratch:
            program = prepare(upstream, Path(scratch) / 'helpers', long_job, helper_source)
            observed = {path.name: sha(path) for path in sorted(program.parent.glob('olp_*.py'))}
        print(json.dumps(dict(target=args.target, mode=mode, helpers=observed,
                              dependencies=dependencies, helper_check='pass', converted=False), sort_keys=True))
        return
    source, output = args.xdv.resolve(), args.output.resolve()
    assert source.is_file() and source.suffix.lower() == '.xdv'
    assert output.suffix.lower() == '.pdf' and source != output
    output.parent.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    env.update(READER_WORKERS=str(args.workers), PYTHONDONTWRITEBYTECODE='1')
    with tempfile.TemporaryDirectory(prefix='.reader-release-', dir=output.parent) as scratch:
        scratch = Path(scratch)
        program = prepare(upstream, scratch / 'helpers', long_job, helper_source)
        linked = scratch / output.name
        subprocess.run([sys.executable, '-B', str(program), '--kpathsea-debug', '4', '-vv',
                        '-o', str(linked), str(source)], cwd=source.parent, env=env, check=True)
        certificate = linked.with_suffix('.olp-links.json.gz')
        proof, pages = verify_certificate(source, linked, certificate, mode, dependencies)
        if args.keep_worker_evidence:
            workers = proof['glyph_worker_execution_relation']['worker_directory_name']
            assert Path(workers).name == workers
            shutil.copytree(scratch / workers, output.parent / workers)
        shutil.copyfile(linked, output)
        shutil.copyfile(certificate, output.with_suffix('.olp-links.json.gz'))
        assert sha(output) == proof['final_pdf_sha256']
    print(json.dumps(dict(target=args.target, pdf=output.name, pages=pages,
                          sha256=sha(output), link_certificate='pass'), sort_keys=True))


if __name__ == '__main__':
    main()
