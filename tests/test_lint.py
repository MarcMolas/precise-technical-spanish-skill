"""Tests for skills/precise-technical-spanish/scripts/lint.py.

lint_all.md is an invented Spanish document that triggers every category;
lint_clean.md triggers none.
"""

import contextlib
import io
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'scripts'))

import lint  # noqa: E402
import mdtext  # noqa: E402

FIX = os.path.join(ROOT, 'tests', 'fixtures', 'diag')
ALL = os.path.join(FIX, 'lint_all.md')
CLEAN = os.path.join(FIX, 'lint_clean.md')
GLOSSARY = os.path.join(FIX, 'glossary.md')
CATEGORIES = ['long-sentence', 'chain', 'staccato', 'initial-pronoun', 'ambiguous-modal', 'deber-de',
              'obligation-without-actor', 'gerund', 'vague', 'intensifier-hedge', 'filler', 'noun-for-verb',
              'mismo-dicho', 'y-o', 'de-chain', 'mente-chain', 'opening-mark', 'acronym', 'acronym-plural',
              'used-before-defined', 'forward-reference', 'unlinked-sentence', 'mixed-convention',
              'term-variant', 'passive', 'se-passive', 'estar-gerund']


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = lint.main(argv)
    return code, out.getvalue(), err.getvalue()


def items_of(path, glossary=None, **kw):
    g = lint.Glossary(glossary) if glossary else None
    return lint.lint(mdtext.load(path), glossary=g, **kw)


def labels(items, cat):
    return [t.split(' | ')[0] for _, _, t in items[cat]]


class TestCategories(unittest.TestCase):
    def test_category_list(self):
        self.assertEqual([c for c, _ in lint.CATS], CATEGORIES)

    def test_every_category_triggers(self):
        items = items_of(ALL, GLOSSARY)
        for c in CATEGORIES:
            self.assertGreater(len(items[c]), 0, c)

    def test_clean_document(self):
        items = items_of(CLEAN)
        for c in CATEGORIES:
            self.assertEqual(items[c], [], c)

    def test_selected_items(self):
        items = items_of(ALL, GLOSSARY)
        self.assertEqual(labels(items, 'ambiguous-modal'),
                         ['puede', 'debe [lowercase beside uppercase keywords]'])
        self.assertEqual(labels(items, 'opening-mark'), ['?', '!'])
        self.assertEqual(labels(items, 'acronym'), ['SGC'])
        self.assertEqual(labels(items, 'acronym-plural'), ['APIs'])
        self.assertEqual(labels(items, 'term-variant'), ['plataforma de cobro -> pasarela de cobro'])
        mixed = ' '.join(t for _, _, t in items['mixed-convention'])
        for part in ('number format cannot be decided: 1.234', 'decimal sign: comma', 'point at line',
                     'doublet sólo/solo', 'regional pair ordenador/computadora', 'regional pair archivo/fichero'):
            self.assertIn(part, mixed)

    def test_long_default_and_option(self):
        self.assertEqual(len(items_of(ALL)['long-sentence']), 1)
        self.assertGreater(len(items_of(ALL, long_n=15)['long-sentence']), 1)


class TestLowercaseDeber(unittest.TestCase):
    def write(self, text):
        f = tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8')
        f.write(text)
        f.close()
        self.addCleanup(os.unlink, f.name)
        return f.name

    def test_without_uppercase_keywords(self):
        p = self.write('El operador debe revisar el registro.\n')
        self.assertEqual(items_of(p)['ambiguous-modal'], [])

    def test_with_uppercase_keywords(self):
        p = self.write('El sistema DEBE cifrar los datos.\n\nEl operador debería revisar el registro.\n')
        self.assertEqual(len(items_of(p)['ambiguous-modal']), 1)


class TestNumbers(unittest.TestCase):
    def test_number_format(self):
        self.assertEqual(lint.number_format('1,5'), 'comma')
        self.assertEqual(lint.number_format('2.75'), 'point')
        self.assertEqual(lint.number_format('1.234'), 'undecided')
        self.assertEqual(lint.number_format('0.125'), 'point')
        self.assertEqual(lint.number_format('1.234,56'), 'comma')
        self.assertEqual(lint.number_format('1,234.56'), 'point')
        self.assertEqual(lint.number_format('1.234.567'), 'grouping')
        self.assertIsNone(lint.number_format('192.0.2.1'))

    def test_section_and_version_numbers_skipped(self):
        f = tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8')
        f.write('La versión 2.1 cambia el apartado 4.2 (ver 3.5) y el límite es 1,5 MB.\n')
        f.close()
        self.addCleanup(os.unlink, f.name)
        self.assertEqual(items_of(f.name)['mixed-convention'], [])


def tmp_md(test, text, bom=False):
    f = tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8-sig' if bom else 'utf-8')
    f.write(text)
    f.close()
    test.addCleanup(os.unlink, f.name)
    return f.name


class TestMixedConvention(unittest.TestCase):
    def test_versions_and_times_are_not_decimals(self):
        p = tmp_md(self, 'El servicio usa Python 3.11 y Node 20.4. La carga media es de 3,5 %. '
                         'La reunión es a las 14.30 h.\n')
        self.assertEqual(items_of(p)['mixed-convention'], [])

    def test_groups_in_a_comma_decimal_document(self):
        p = tmp_md(self, 'La carga media es de 3,5 %. El precio es de 1.200 €. Hay 2.500 usuarios.\n')
        self.assertEqual(items_of(p)['mixed-convention'], [])

    def test_undecided_without_a_decided_decimal(self):
        p = tmp_md(self, 'El precio es de 1.200 €.\n')
        self.assertEqual(len(items_of(p)['mixed-convention']), 1)

    def test_both_decimal_signs_still_reported(self):
        p = tmp_md(self, 'La carga es de 3,5 %. El factor es de 0.75 en el nodo.\n')
        self.assertTrue(any('decimal sign' in t for _, _, t in items_of(p)['mixed-convention']))


class TestBom(unittest.TestCase):
    def test_bom_is_not_text(self):
        p = tmp_md(self, '# Guía de copias\n\nEl nodo arranca.\n', bom=True)
        doc = mdtext.load(p)
        self.assertEqual(doc.text[:1], '#')
        self.assertEqual([b.kind for b in doc.blocks][:1], ['heading'])


class TestGlossary(unittest.TestCase):
    def test_spanish_headers(self):
        g = lint.Glossary(GLOSSARY)
        self.assertEqual(g.variants, {'plataforma de cobro': 'pasarela de cobro',
                                      'portal de pago': 'pasarela de cobro'})
        self.assertEqual(g.conditional, ['pedido, solicitud cuando se refiere al banco'])

    def test_no_usable_table(self):
        f = tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8')
        f.write('| Columna | Otra |\n|---|---|\n| a | b |\n')
        f.close()
        self.addCleanup(os.unlink, f.name)
        code, _, err = run([ALL, '--glossary', f.name])
        self.assertEqual(code, 2)
        self.assertIn('Columna | Otra', err)


class TestCommandLine(unittest.TestCase):
    def test_output(self):
        code, out, _ = run([ALL, '--glossary', GLOSSARY, '--max', '1'])
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith(lint.HEADER))
        self.assertIn('== long-sentence: Sentences over 40 words (1)', out)
        self.assertIn('== Counts per category (complete)', out)
        self.assertIn('more (use --max)', out)
        self.assertIn('Conditional entries of the glossary', out)

    def test_without_glossary(self):
        code, out, _ = run([CLEAN])
        self.assertEqual(code, 0)
        self.assertIn('n/a (needs --glossary)', out)

    def test_missing_file(self):
        code, _, err = run([os.path.join(FIX, 'no-such-file.md')])
        self.assertEqual(code, 2)
        self.assertIn('WARNING', err)


if __name__ == '__main__':
    unittest.main()
