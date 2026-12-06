#!/usr/bin/env python3
"""Measure Markdown documents, or compare originals with their rewrites.

Ported from Precise Technical English 1.0.0 (commit fda6338): same command
line and output; the readability formulas and the diagnostics are Spanish.

Usage:
  python3 metrics.py PATH [PATH ...] [--json OUT.json] [--md OUT.md]
  python3 metrics.py --compare ORIG NEW [--json OUT.json] [--md OUT.md]

PATH is a file or a directory (searched recursively for *.md; hidden
directories are skipped). In compare mode ORIG and NEW are two files, or two
directories whose files are paired by relative path; the output starts with
the table "Length ratio and connectives", then gives original, rewrite, and
delta for every measure, per document and for the whole set.

What it measures
  Size          raw words (as wc -w), prose words (see below), characters,
                headings, tables, table rows, code blocks, list items,
                paragraphs.
  Sentences     words per sentence: count, mean, median, 90th percentile,
                maximum, share over 40 words, share under 8 words. Table
                cells and list items without final punctuation are fragments
                and are counted apart. The 40-word mark is provisional, not
                calibrated on a Spanish corpus, as are the length-ratio marks
                of --compare (1.10 and 0.75).
  Paragraphs    mean and maximum sentences per paragraph.
  Readability   on prose sentences, with the Spanish syllable count of
                mdtext.py: the Szigriszt-Pazos perspicuity index with its
                INFLESZ band. THIS FORMULA MEASURES SENTENCE LENGTH AND WORD
                LENGTH ONLY, NOT CLARITY.
  Vocabulary    distinct word forms; type-token ratio as the mean over
                consecutive 1,000-word windows (the whole text when shorter).
  Coherence     the share of non-first sentences of paragraphs that have a
                visible link to the sentence before (a shared content word,
                a starting pronoun or demonstrative, or a connecting word);
                the counts of used-before-defined abbreviations and of
                forward references (candidates, as in lint.py).
  Table cells   count, mean, 90th percentile, and maximum words per cell,
                share of cells over 80 words, share of the prose words that
                are in cells; a note when more than half of the prose words
                are in cells (the sentence statistics then describe less
                than half of the document).
  Diagnostics   per 1,000 prose words, as candidates (see diagnostics.py):
                semicolons, pasiva perifrástica, «se» forms, gerunds,
                «estar» (or «seguir», «continuar»...) + gerund, «poder»
                forms («puede», «podrá», «podría», «no puede»), lowercase
                «deber» forms, «deber de», obligations with no actor («hay
                que», «se ha de», a sentence-initial «Tiene que»), vague
                words, intensifiers and
                hedges, sentence-initial pronouns, logical connectives (one
                figure), «de», «su»/«sus», «el mismo»/«dicho», «y/o»,
                articles.
Words are whitespace tokens after Markdown clean-up; an inline code span is
one word; code blocks and headings are not prose words.

Readability formula (W words, S sentences, Y syllables of the prose
sentences):
  szigriszt_pazos   206.835 - 62.3 * Y / W - W / S
  inflesz           band of szigriszt_pazos: "muy difícil" under 40, "algo
                    difícil" 40 to under 55, "normal" 55 to under 65,
                    "bastante fácil" 65 to 80, "muy fácil" over 80
The score rises when words and sentences get shorter. A text can score
better and say less.

What it does not prove: nothing here measures meaning, precision, or
correctness. A better score does not mean a better text. The diagnostics
are pattern counts and include false hits.

Exit codes: 0 done; 2 usage error or a path that does not exist.
"""

import argparse
import datetime
import json
import math
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mdtext  # noqa: E402
import diagnostics  # noqa: E402

NOTE = ('Diagnostics are pattern counts (candidates). Readability formulas measure sentence '
        'and word length only, not clarity.')
DIAG = ['semicolon', 'passive', 'se_form', 'gerund', 'estar_gerund', 'poder', 'deber', 'deber_de',
        'obligation', 'vague', 'intensifier', 'initial_pronoun', 'connective', 'de', 'su', 'mismo_dicho',
        'y_o', 'article']
# diagnostics.find() category for each DIAG key that has another name there
DIAG_SOURCE = {'poder': 'modal'}
LONG_SENTENCE = 40      # see the docstring

# Szigriszt-Pazos perspicuity index and INFLESZ scale: constants and band
# limits as printed in Barrio-Cantalejo et al., "Validación de la Escala
# INFLESZ para evaluar la legibilidad de los textos dirigidos a pacientes",
# An. Sist. Sanit. Navar. 2008, 31(2) (read on recyt.fecyt.es). The article
# prints "206,835 - 62,3 x (Sílabas/Palabra - Palabras/Frases)"; the factor
# 62.3 applies to syllables per word only (with the parenthesis as printed,
# an ordinary sentence would score above 1000, off the 0-100 scale).
SZP_A, SZP_B = 206.835, 62.3
INFLESZ_BANDS = [(40, 'muy difícil'), (55, 'algo difícil'), (65, 'normal')]


def inflesz(score):
    """INFLESZ band of a Szigriszt-Pazos score. The article gives the bands
    as <40, 40-55, 55-65, 65-80, >80; a limit belongs to the band above it,
    except 80, which is "bastante fácil" (this script's reading)."""
    for limit, band in INFLESZ_BANDS:
        if score < limit:
            return band
    return 'bastante fácil' if score <= 80 else 'muy fácil'


def collect(doc):
    b = doc.blocks
    raw = {
        'raw_words': len(doc.text.split()), 'chars': len(doc.text),
        'headings': sum(1 for x in b if x.kind == 'heading'),
        'tables': sum(1 for x in b if x.kind == 'table'),
        'table_rows': sum(1 for x in b if x.kind == 'table' for r in x.rows if not r.delimiter),
        'code_blocks': sum(1 for x in b if x.kind == 'code'),
        'list_items': sum(1 for x in b if x.kind == 'item'),
        'paragraphs': sum(1 for u in doc.units if u.kind in ('para', 'quote')),
        'prose_words': sum(mdtext.count_words(u.text) for u in doc.units),
        'sent': [], 'frag': [], 'para': [], 'words': [],
        'rd_w': 0, 'rd_s': 0, 'rd_syl': 0,
        'diag': {k: 0 for k in DIAG}, 'ttr': [], 'ttr_whole': None,
        'cells': [mdtext.count_words(u.text) for u in doc.units if u.kind == 'cell'],
    }
    k, n = diagnostics.cohesion(doc)
    raw['coh_linked'], raw['coh_pairs'] = k, n
    raw['ubd'] = len(diagnostics.abbreviations_before_definition(doc))
    raw['fwd'] = len(diagnostics.forward_refs(doc))
    per_para = {}
    for u in doc.units:
        raw['words'] += [t.lower() for t in mdtext.plain_tokens(u.text) if mdtext.is_wordlike(t)]
    for s in doc.sentences:
        h = diagnostics.find(s.text)
        for k in DIAG:
            raw['diag'][k] += len(h[DIAG_SOURCE.get(k, k)])
        if s.fragment:
            raw['frag'].append(s.words)
            continue
        raw['sent'].append(s.words)
        if s.para_id >= 0:
            per_para[s.para_id] = per_para.get(s.para_id, 0) + 1
        toks = mdtext.plain_tokens(s.text)
        raw['rd_s'] += 1
        raw['rd_w'] += len(toks)
        raw['rd_syl'] += sum(mdtext.syllables(t) for t in toks)
    raw['para'] = list(per_para.values())
    w = raw['words']
    if len(w) >= 1000:
        raw['ttr'] = [len(set(w[i:i + 1000])) / 1000 for i in range(0, len(w) - 999, 1000)]
    elif w:
        raw['ttr_whole'] = len(set(w)) / len(w)
    return raw


def pool(raws):
    out = None
    for r in raws:
        if out is None:
            out = json.loads(json.dumps(r))
            out['ttr_whole'] = [r['ttr_whole']] if r['ttr_whole'] is not None else []
            continue
        for k, v in r.items():
            if k == 'diag':
                for kk in v:
                    out[k][kk] += v[kk]
            elif k == 'ttr_whole':
                if v is not None:
                    out[k].append(v)
            elif isinstance(v, list):
                out[k] += v
            else:
                out[k] += v
    if out is not None:
        tw = out['ttr_whole']
        out['ttr_whole'] = statistics.mean(tw) if (tw and not out['ttr']) else None
    return out


def pct(v, p):
    if not v:
        return 0.0
    v = sorted(v)
    k = (len(v) - 1) * p / 100
    f, c = math.floor(k), math.ceil(k)
    return v[f] + (v[c] - v[f]) * (k - f)


def r1(x):
    return round(float(x), 1)


def readability(W, S, Y):
    """{'szigriszt_pazos', 'inflesz'} for W words, S sentences, Y
    syllables."""
    if not (W and S):
        return {'szigriszt_pazos': 0.0, 'inflesz': ''}
    szp = SZP_A - SZP_B * Y / W - W / S
    return {'szigriszt_pazos': r1(szp), 'inflesz': inflesz(szp)}


def summarize(raw):
    sl, n = raw['sent'], len(raw['sent'])
    pw = raw['prose_words'] or 1
    out = {
        'size': {k: raw[k] for k in ('raw_words', 'prose_words', 'chars', 'headings', 'tables',
                                     'table_rows', 'code_blocks', 'list_items', 'paragraphs')},
        'sentences': {
            'count': n, 'mean': r1(statistics.mean(sl)) if sl else 0.0,
            'median': r1(statistics.median(sl)) if sl else 0.0, 'p90': r1(pct(sl, 90)),
            'max': max(sl) if sl else 0,
            'over40_pct': r1(100 * sum(x > LONG_SENTENCE for x in sl) / n) if n else 0.0,
            'under8_pct': r1(100 * sum(x < 8 for x in sl) / n) if n else 0.0,
            'fragments': len(raw['frag']),
        },
        'paragraphs': {'mean_sentences': r1(statistics.mean(raw['para'])) if raw['para'] else 0.0,
                       'max_sentences': max(raw['para']) if raw['para'] else 0},
        'readability': readability(raw['rd_w'], raw['rd_s'], raw['rd_syl']),
    }
    w = raw['words']
    ttr = statistics.mean(raw['ttr']) if raw['ttr'] else (raw['ttr_whole'] or 0.0)
    out['vocabulary'] = {'distinct_forms': len(set(w)), 'ttr_1000': round(ttr, 3),
                         'ttr_basis': ('mean of %d windows of 1,000 words' % len(raw['ttr'])
                                       if raw['ttr'] else 'whole text (under 1,000 words)')}
    cl = raw['cells']
    out['coherence'] = {
        'linked_share': r1(100 * raw['coh_linked'] / raw['coh_pairs']) if raw['coh_pairs'] else 0.0,
        'linked': raw['coh_linked'], 'sentence_pairs': raw['coh_pairs'],
        'used_before_defined': raw['ubd'], 'forward_references': raw['fwd'],
        '_note': 'linked_share: share of the non-first sentences of paragraphs that have a visible link '
                 '(a shared content word, a starting pronoun or demonstrative, or a connecting word) to '
                 'the sentence before; candidates counted as in lint.py'}
    out['cells'] = {
        'count': len(cl), 'mean': r1(statistics.mean(cl)) if cl else 0.0, 'p90': r1(pct(cl, 90)),
        'max': max(cl) if cl else 0, 'over80_pct': r1(100 * sum(x > 80 for x in cl) / len(cl)) if cl else 0.0,
        'share_of_prose_words': r1(100 * sum(cl) / pw) if cl else 0.0}
    out['diagnostics'] = {'_note': NOTE, 'counts': dict(raw['diag']),
                          'per_1000_prose_words': {k: r1(1000 * v / pw) for k, v in raw['diag'].items()}}
    return out


def rate(k):
    return lambda m: m['diagnostics']['per_1000_prose_words'][k]


MAIN = [('Words', lambda m: m['size']['raw_words']), ('Prose w', lambda m: m['size']['prose_words']),
        ('Sent', lambda m: m['sentences']['count']), ('Mean', lambda m: m['sentences']['mean']),
        ('Med', lambda m: m['sentences']['median']), ('P90', lambda m: m['sentences']['p90']),
        ('Max', lambda m: m['sentences']['max']), ('%>40', lambda m: m['sentences']['over40_pct']),
        ('%<8', lambda m: m['sentences']['under8_pct']), ('Frag', lambda m: m['sentences']['fragments']),
        ('S/Para', lambda m: m['paragraphs']['mean_sentences']),
        ('MaxS/P', lambda m: m['paragraphs']['max_sentences'])]
READ = [('SzP', lambda m: m['readability']['szigriszt_pazos']),
        ('INFLESZ', lambda m: m['readability']['inflesz'])]
SIZE = [('Chars', lambda m: m['size']['chars']), ('Head', lambda m: m['size']['headings']),
        ('Tables', lambda m: m['size']['tables']), ('Rows', lambda m: m['size']['table_rows']),
        ('Code', lambda m: m['size']['code_blocks']), ('Items', lambda m: m['size']['list_items']),
        ('Paras', lambda m: m['size']['paragraphs']), ('Forms', lambda m: m['vocabulary']['distinct_forms']),
        ('TTR1k', lambda m: m['vocabulary']['ttr_1000'], '%.3f')]
COH = [('Linked%', lambda m: m['coherence']['linked_share']),
       ('Pairs', lambda m: m['coherence']['sentence_pairs']),
       ('UsedBefDef', lambda m: m['coherence']['used_before_defined']),
       ('FwdRef', lambda m: m['coherence']['forward_references']),
       ('Cells', lambda m: m['cells']['count']), ('CellMean', lambda m: m['cells']['mean']),
       ('CellP90', lambda m: m['cells']['p90']), ('CellMax', lambda m: m['cells']['max']),
       ('%Cell>80', lambda m: m['cells']['over80_pct']), ('%WordsInCells', lambda m: m['cells']['share_of_prose_words'])]
COH_TITLE = ('Coherence and table cells (Linked%: non-first sentences of paragraphs with a link to the '
             'sentence before; cell statistics in words, apart from the sentence statistics)')


def cell_notes(named):
    out = []
    for name, m in named:
        if m['cells']['share_of_prose_words'] > 50:
            out.append('Note: %s: %.1f%% of the prose words are in table cells; sentence statistics describe '
                       'less than half of this document.' % (name, m['cells']['share_of_prose_words']))
    return out


DIAGC = [(';', rate('semicolon')), ('pas', rate('passive')), ('se', rate('se_form')),
         ('ger', rate('gerund')), ('est+ger', rate('estar_gerund')), ('poder', rate('poder')),
         ('deber', rate('deber')), ('deb de', rate('deber_de')), ('hay que', rate('obligation')),
         ('vague', rate('vague')), ('int/hedge', rate('intensifier')), ('pron1', rate('initial_pronoun')),
         ('connect', rate('connective')), ('de', rate('de')), ('su', rate('su')),
         ('mismo', rate('mismo_dicho')), ('y/o', rate('y_o')), ('artic', rate('article'))]


def fmt(v, f=None):
    if f and isinstance(v, float):
        return f % v
    if isinstance(v, float):
        return '%.1f' % v if abs(v) < 1000 else '%.0f' % v
    return str(v)


def render(rows, cols, md, title, namew=52):
    heads = ['Document'] + [c[0] for c in cols]
    table = []
    for name, vals in rows:
        table.append([name] + [fmt(v, c[2] if len(c) > 2 else None) for c, v in zip(cols, vals)])
    out = [('### ' if md else '== ') + title + ('' if md else ' =='), '']
    if md:
        out.append('| ' + ' | '.join(heads) + ' |')
        out.append('|' + '|'.join(['---'] + ['---:'] * len(cols)) + '|')
        out += ['| ' + ' | '.join(r) + ' |' for r in table]
    else:
        wd = [max(len(heads[i]), *(len(r[i]) for r in table)) for i in range(len(heads))]
        wd[0] = min(wd[0], namew)
        out.append('  '.join(h.ljust(wd[0]) if i == 0 else h.rjust(wd[i]) for i, h in enumerate(heads)))
        for r in table:
            nm = r[0] if len(r[0]) <= wd[0] else r[0][:wd[0] - 1] + '…'
            out.append('  '.join([nm.ljust(wd[0])] + [r[i].rjust(wd[i]) for i in range(1, len(r))]))
    out.append('')
    return '\n'.join(out)


def vals(cols, m):
    return [c[1](m) for c in cols]


def report_single(docs, corpus, md):
    rows = [(n, m) for n, m in docs.items()] + [('SET (%d files)' % len(docs), corpus)]
    parts = ['# Metrics\n' if md else '', 'NOTE: ' + NOTE + '\n']
    for title, cols in (('Sentences (words per sentence) and paragraphs', MAIN),
                        ('Readability (sentence and word length only)', READ),
                        ('Size and vocabulary', SIZE),
                        ('Diagnostics per 1,000 prose words (candidates)', DIAGC),
                        (COH_TITLE, COH)):
        parts.append(render([(n, vals(cols, m)) for n, m in rows], cols, md, title))
    parts += cell_notes(rows)
    return '\n'.join(parts)


def delta(cols, a, b):
    out = []
    for c in cols:
        x, y = c[1](a), c[1](b)
        if isinstance(x, str) or isinstance(y, str):
            out.append('=' if x == y else y)      # a band: unchanged, or the new band
            continue
        d = y - x
        out.append(round(d, 3) if isinstance(d, float) else d)
    return out


LR_COLS = [('Orig words', None), ('New words', None), ('Ratio', None, '%.3f'), ('Flag', None),
           ('Conn/1k orig', None), ('Conn/1k new', None), ('Conn delta', None)]
RATIO_HIGH, RATIO_LOW = 1.10, 0.75
LR_NOTE = ('The length ratio is a signal, not a target: a ratio above %.2f or below %.2f is flagged '
           '"look" so that a person finds the cause (over-splitting, repeated nouns, dropped content). '
           'Do not pad or cut text to move the ratio.' % (RATIO_HIGH, RATIO_LOW))


def lr_row(a, b):
    wa, wb = a['size']['prose_words'], b['size']['prose_words']
    ca = a['diagnostics']['per_1000_prose_words']['connective']
    cb = b['diagnostics']['per_1000_prose_words']['connective']
    r = (wb / wa) if wa else 0.0
    flag = 'look' if (r > RATIO_HIGH or r < RATIO_LOW) else ''
    return [wa, wb, r, flag, ca, cb, round(cb - ca, 1)]


def report_compare(pairs, ca, cb, md, unpaired):
    parts = ['# Metrics: original and rewrite\n' if md else '', 'NOTE: ' + NOTE + '\n']
    rows = [(n, lr_row(a, b)) for n, (a, b) in pairs.items()] + [('SET', lr_row(ca, cb))]
    parts.append(LR_NOTE + '\n')
    parts.append(render(rows, LR_COLS, md, 'Length ratio and connectives (prose words; ratio = new / orig)'))
    allp = list(pairs.items()) + [('SET', (ca, cb))]
    for title, cols in (('Sentences and paragraphs', MAIN), ('Readability (sentence and word length only)', READ),
                        ('Size and vocabulary', SIZE),
                        ('Diagnostics per 1,000 prose words (candidates)', DIAGC),
                        (COH_TITLE, COH)):
        rows = []
        for n, (a, b) in allp:
            rows += [('orig  ' + n, vals(cols, a)), ('new   ' + n, vals(cols, b)),
                     ('delta ' + n, delta(cols, a, b))]
        parts.append(render(rows, cols, md, title, namew=60))
    parts += cell_notes([('orig ' + n, a) for n, (a, b) in allp] + [('new ' + n, b) for n, (a, b) in allp])
    if unpaired:
        parts.append('Unpaired files: ' + ', '.join(unpaired) + '\n')
    return '\n'.join(parts)


def gather(path):
    if os.path.isdir(path):
        return {rel: os.path.join(path, rel) for rel in mdtext.md_files(path)}
    if os.path.isfile(path):
        return {os.path.basename(path): path}
    sys.stderr.write('metrics.py: not found: %s\n' % path)
    sys.exit(2)


def write(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Measure Markdown documents, or compare originals with rewrites.',
                                 epilog=NOTE)
    ap.add_argument('paths', nargs='*', help='files or directories')
    ap.add_argument('--compare', nargs=2, metavar=('ORIG', 'NEW'),
                    help='two files, or two directories paired by relative path')
    ap.add_argument('--json', metavar='OUT.json')
    ap.add_argument('--md', metavar='OUT.md')
    a = ap.parse_args(argv)
    meta = {'generated': datetime.date.today().isoformat(), 'note': NOTE}
    if a.compare:
        if a.paths:
            ap.error('--compare takes two paths and no others')
        fa, fb = gather(a.compare[0]), gather(a.compare[1])
        if os.path.isfile(a.compare[0]) and os.path.isfile(a.compare[1]):
            fb = {list(fa)[0]: a.compare[1]}
        common = sorted(set(fa) & set(fb))
        if not common:
            sys.stderr.write('metrics.py: no files to pair\n')
            return 2
        ra, rb, pairs = [], [], {}
        for rel in common:
            x, y = collect(mdtext.load(fa[rel])), collect(mdtext.load(fb[rel]))
            ra.append(x)
            rb.append(y)
            pairs[rel] = (summarize(x), summarize(y))
        ca, cb = summarize(pool(ra)), summarize(pool(rb))
        unpaired = sorted(set(fa) ^ set(fb))
        print(report_compare(pairs, ca, cb, False, unpaired))
        if a.md:
            write(a.md, report_compare(pairs, ca, cb, True, unpaired))
        if a.json:
            meta.update({'mode': 'compare', 'pairs': {k: {'original': x, 'rewrite': y,
                                                          'length_ratio': lr_row(x, y)[2],
                                                          'length_ratio_flag': lr_row(x, y)[3]}
                                                      for k, (x, y) in pairs.items()},
                         'set': {'original': ca, 'rewrite': cb, 'length_ratio': lr_row(ca, cb)[2],
                                 'length_ratio_flag': lr_row(ca, cb)[3]},
                         'length_ratio_note': LR_NOTE,
                         'unpaired': unpaired})
            write(a.json, json.dumps(meta, indent=1, ensure_ascii=False))
        return 0
    if not a.paths:
        ap.error('give at least one path, or --compare ORIG NEW')
    files = {}
    for p in a.paths:
        files.update(gather(p))
    raws, docs = [], {}
    for label, p in files.items():
        r = collect(mdtext.load(p))
        raws.append(r)
        docs[label] = summarize(r)
    corpus = summarize(pool(raws))
    print(report_single(docs, corpus, False))
    if a.md:
        write(a.md, report_single(docs, corpus, True))
    if a.json:
        meta.update({'mode': 'single', 'documents': docs, 'set': corpus})
        write(a.json, json.dumps(meta, indent=1, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
