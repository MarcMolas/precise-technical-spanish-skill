"""Tests for skills/precise-technical-spanish/scripts/metrics.py.

metrics_tiny.md has two sentences of words with no diphthong or hiatus, so
the syllables can be counted by hand: «El gato come pan.» (4 words, 6
syllables) and «La casa es roja y el perro come.» (8 words, 12 syllables).
W = 12, S = 2, Y = 18.
"""

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'scripts'))

import metrics  # noqa: E402
import mdtext  # noqa: E402

FIX = os.path.join(ROOT, 'tests', 'fixtures', 'diag')
TINY = os.path.join(FIX, 'metrics_tiny.md')
ORIG = os.path.join(FIX, 'compare_orig.md')
NEW = os.path.join(FIX, 'compare_new.md')


def run(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = metrics.main(argv)
    return code, out.getvalue()


def summary(path):
    return metrics.summarize(metrics.collect(mdtext.load(path)))


class TestFormulas(unittest.TestCase):
    def test_tiny_values(self):
        m = summary(TINY)
        self.assertEqual(m['size']['prose_words'], 12)
        self.assertEqual(m['sentences']['count'], 2)
        self.assertEqual(m['sentences']['mean'], 6.0)
        # 206.835 - 62.3 * 18/12 - 12/2 = 107.385
        self.assertEqual(m['readability']['szigriszt_pazos'], 107.4)
        self.assertEqual(m['readability']['inflesz'], 'muy fácil')
        self.assertEqual(set(m['readability']), {'szigriszt_pazos', 'inflesz'})

    def test_readability_function(self):
        r = metrics.readability(100, 5, 200)       # 206.835 - 124.6 - 20
        self.assertEqual(r['szigriszt_pazos'], 62.2)
        self.assertEqual(r['inflesz'], 'normal')
        self.assertEqual(set(r), {'szigriszt_pazos', 'inflesz'})
        self.assertEqual(metrics.readability(0, 0, 0)['inflesz'], '')

    def test_inflesz_bands(self):
        self.assertEqual(metrics.inflesz(39.9), 'muy difícil')
        self.assertEqual(metrics.inflesz(40), 'algo difícil')
        self.assertEqual(metrics.inflesz(54.9), 'algo difícil')
        self.assertEqual(metrics.inflesz(55), 'normal')
        self.assertEqual(metrics.inflesz(65), 'bastante fácil')
        self.assertEqual(metrics.inflesz(80), 'bastante fácil')
        self.assertEqual(metrics.inflesz(80.1), 'muy fácil')


class TestDiagnostics(unittest.TestCase):
    def test_keys(self):
        m = summary(TINY)
        self.assertEqual(list(m['diagnostics']['per_1000_prose_words']), metrics.DIAG)
        self.assertEqual(metrics.DIAG, ['semicolon', 'passive', 'se_form', 'gerund', 'estar_gerund', 'poder',
                                        'deber', 'deber_de', 'obligation', 'vague', 'intensifier',
                                        'initial_pronoun', 'connective', 'de', 'su', 'mismo_dicho', 'y_o',
                                        'article'])

    def test_tiny_counts(self):
        m = summary(TINY)
        self.assertEqual(m['diagnostics']['counts']['article'], 3)
        self.assertEqual(m['diagnostics']['per_1000_prose_words']['article'], 250.0)
        self.assertEqual(m['coherence']['linked_share'], 100.0)

    def test_spanish_counts(self):
        f = tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8')
        f.write('Se valida la firma y el nodo puede fallar. La clave es renovada cada año.\n')
        f.close()
        self.addCleanup(os.unlink, f.name)
        c = summary(f.name)['diagnostics']['counts']
        self.assertEqual((c['se_form'], c['poder'], c['passive']), (1, 1, 1))


class TestCompare(unittest.TestCase):
    def test_ratio(self):
        a, b = summary(ORIG), summary(NEW)
        self.assertEqual(a['size']['prose_words'], 15)
        self.assertEqual(b['size']['prose_words'], 26)
        row = metrics.lr_row(a, b)
        self.assertAlmostEqual(row[2], 26 / 15)
        self.assertEqual(row[3], 'look')
        self.assertEqual(metrics.lr_row(a, a)[2:4], [1.0, ''])

    def test_compare_command(self):
        with tempfile.TemporaryDirectory() as tmp:
            js = os.path.join(tmp, 'out.json')
            code, out = run(['--compare', ORIG, NEW, '--json', js])
            self.assertEqual(code, 0)
            self.assertIn('Length ratio and connectives', out)
            self.assertIn('1.733', out)
            with open(js, encoding='utf-8') as fh:
                data = json.load(fh)
            self.assertAlmostEqual(data['set']['length_ratio'], 26 / 15)
            self.assertEqual(data['set']['length_ratio_flag'], 'look')
            self.assertIn('inflesz', data['set']['rewrite']['readability'])

    def test_band_delta(self):
        a, b = summary(ORIG), summary(NEW)
        d = metrics.delta(metrics.READ, a, b)
        self.assertIsInstance(d[0], float)
        self.assertIn(d[1], ('=', b['readability']['inflesz']))


class TestCommandLine(unittest.TestCase):
    def test_single(self):
        code, out = run([TINY])
        self.assertEqual(code, 0)
        self.assertIn('NOTE: ' + metrics.NOTE, out)
        for col in ('SzP', 'INFLESZ', '%>40', 'est+ger', 'hay que'):
            self.assertIn(col, out)
        self.assertNotIn(' FH', out)

    def test_cells(self):
        f = tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8')
        f.write('| Campo | Descripción |\n|---|---|\n| id | Identificador único de la orden de pago '
                'que asigna el servicio. |\n')
        f.close()
        self.addCleanup(os.unlink, f.name)
        m = summary(f.name)
        self.assertEqual(m['cells']['count'], 4)
        self.assertIn('Note:', '\n'.join(metrics.cell_notes([('x', m)])))


if __name__ == '__main__':
    unittest.main()
