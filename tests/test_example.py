"""Tests for skills/precise-technical-spanish/references/example-rewrite.md.

The original and the rewrite of each worked passage are stored in
tests/fixtures/example/. These tests check that integrity.py passes on each
pair (with the --expected file where an owner's fact adds an item, and fails
without it) with the number of warnings that the status line reports, that a
fact of kind correction is not applied, that the text of each fixture is the
text shown in the example file, and that the word counts of the length lines
are the counts of metrics.py. An edit to a passage that breaks one of these
fails here.
"""

import contextlib
import io
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'scripts')
sys.path.insert(0, SCRIPTS)

import integrity  # noqa: E402
import mdtext  # noqa: E402
import metrics  # noqa: E402

FIX = os.path.join(ROOT, 'tests', 'fixtures', 'example')
EXAMPLE = os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'references', 'example-rewrite.md')

# (original, rewrite, --expected file or None, warnings that the status line reports)
PAIRS = [
    ('a-original.md', 'a-rewrite.md', None, 0),
    ('b-original.md', 'b-rewrite.md', None, 0),
    ('c-original.md', 'c-edit.md', None, 0),
    ('c-original.md', 'c-restructure.md', None, 1),
    ('d-original.md', 'd-edit.md', None, 0),
    ('d-original.md', 'd-restructure.md', None, 0),
    ('e-status-original.md', 'e-status-cell.md', None, 0),
    ('e-history-original.md', 'e-history-cell.md', None, 0),
    ('f-original.md', 'f-second-pass.md', 'f-expected.txt', 1),
]
OVERCORRECTED = [('a-original.md', 'a-overcorrected.md'), ('b-original.md', 'b-overcorrected.md')]


def fx(name):
    return os.path.join(FIX, name)


def run_integrity(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = integrity.main(argv)
    return code, out.getvalue()


def prose_words(name):
    return metrics.summarize(metrics.collect(mdtext.load(fx(name))))['size']['prose_words']


def as_blockquote(name):
    """The fixture as the example file shows it: each paragraph as '> ' lines,
    paragraphs separated by a '>' line."""
    with open(fx(name), encoding='utf-8') as f:
        paras = [p.strip() for p in f.read().strip().split('\n\n')]
    return '\n>\n'.join('> ' + p for p in paras)


class TestIntegrity(unittest.TestCase):
    def test_each_pair_passes(self):
        for orig, new, exp, warns in PAIRS:
            with self.subTest(pair=new):
                argv = [fx(orig), fx(new), '--quiet'] + (['--expected', fx(exp)] if exp else [])
                code, out = run_integrity(argv)
                self.assertEqual(code, 0, out)
                self.assertIn('INTEGRITY: PASS (%d warnings,' % warns, out)
                self.assertNotIn('not used', out)

    def test_facts_need_the_expected_file(self):
        for orig, new, exp, _ in PAIRS:
            if exp:
                with self.subTest(pair=new):
                    code, out = run_integrity([fx(orig), fx(new), '--quiet'])
                    self.assertEqual(code, 1, out)


# (original, rewrite, statements that a correction targets and the rewrite keeps,
#  words of the corrections that must not reach the rewrite)
CORRECTIONS = [
    ('b-original.md', 'b-rewrite.md',
     ['registra la temperatura de cada frigorífico cada minuto',
      'avisa al responsable en tiempo real',
      'es totalmente compatible con todos los sistemas de gestión de farmacia del mercado'],
     ['piloto', '2 °C', '8 °C', '2027', 'se integra hoy']),
    ('f-original.md', 'f-second-pass.md',
     ['La cita telefónica se mantiene para el servicio de padrón'],
     ['2026-10-05', '2026-09-30', 'se retiró']),
]


class TestCorrections(unittest.TestCase):
    def test_corrections_are_not_applied(self):
        for orig, new, kept, absent in CORRECTIONS:
            with open(fx(orig), encoding='utf-8') as f:
                original = f.read()
            with open(fx(new), encoding='utf-8') as f:
                rewrite = f.read()
            for text in kept:
                with self.subTest(pair=new, kept=text):
                    self.assertIn(text, original)
                    self.assertIn(text, rewrite)
            for text in absent:
                with self.subTest(pair=new, absent=text):
                    self.assertNotIn(text, rewrite)


class TestExampleText(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(EXAMPLE, encoding='utf-8') as f:
            cls.text = f.read()

    def test_fixtures_are_the_passages_shown(self):
        names = sorted({n for o, r, _, _ in PAIRS for n in (o, r)} | {r for _, r in OVERCORRECTED})
        for name in names:
            with self.subTest(fixture=name):
                self.assertIn(as_blockquote(name), self.text)

    def test_expected_files_are_shown(self):
        for name in sorted({e for _, _, e, _ in PAIRS if e}):
            with open(fx(name), encoding='utf-8') as f:
                body = f.read().strip()
            with self.subTest(file=name):
                self.assertIn('```\n' + body + '\n```', self.text)

    def test_length_lines_match_metrics(self):
        for orig, new, _, _ in PAIRS:
            with self.subTest(pair=new):
                line = 'original %d palabras, reescritura %d palabras' % (prose_words(orig), prose_words(new))
                self.assertIn(line, self.text)

    def test_overcorrected_counts_match_metrics(self):
        for orig, new in OVERCORRECTED:
            with self.subTest(pair=new):
                self.assertIn('### Over-corrected (%d words)' % prose_words(new), self.text)
                self.assertIn('### Original (%d words)' % prose_words(orig), self.text)

    def test_required_anchors(self):
        for heading in ('## Passage E: cell mode', "## Passage F: a second pass with the owner's facts"):
            self.assertIn('\n' + heading + '\n', self.text)


if __name__ == '__main__':
    unittest.main()
