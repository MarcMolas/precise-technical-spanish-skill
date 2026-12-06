"""Tests of sweep.py on Spanish documents with a small rule file of the
tests (one forward rule, one reverse rule)."""

import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'scripts'))
FIX = os.path.join(ROOT, 'tests', 'fixtures', 'core')

import sidebyside  # noqa: E402
import sweep  # noqa: E402

RULES = os.path.join(FIX, 'rules.tsv')


def read(name):
    with open(os.path.join(FIX, name), encoding='utf-8') as f:
        return f.read()


class Sweep(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='pts-sweep-')
        self.rules = sweep.load_rules(RULES)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_rules_load(self):
        self.assertEqual([(r['id'], r['dir']) for r in self.rules],
                         [('hasta-dropped', 'forward'), ('debe-added', 'reverse')])

    def test_forward_and_reverse_rules_on_changed_units(self):
        entries, per_rule, stats = sweep.sweep_pair(read('sweep-original.md'), read('sweep-rewrite.md'),
                                                    'x.md', self.rules)
        self.assertEqual(per_rule['hasta-dropped'], 1)
        self.assertEqual(per_rule['debe-added'], 1)
        self.assertEqual(len(entries), 1)
        p, ids, pa, pb, fwd, rev = entries[0]
        self.assertEqual(ids, ['hasta-dropped', 'debe-added'])
        self.assertIn('hasta', sweep.mark(pa, fwd))
        self.assertIn('[[hasta]]', sweep.mark(pa, fwd))
        self.assertIn('[[debe]] borrar', sweep.mark(pb, rev))
        self.assertFalse(stats['identical'])

    def test_word_inside_guillemets_is_not_counted(self):
        # the rewrite adds "debe" only inside «...»: no candidate
        orig = '# T\n\n## S\n\nEl operador borra el registro.\n'
        new = '# T\n\n## S\n\nEl operador borra el registro «el cliente debe confirmar».\n'
        entries, per_rule, _ = sweep.sweep_pair(orig, new, 'x.md', self.rules)
        self.assertEqual(per_rule['debe-added'], 0)
        new2 = '# T\n\n## S\n\nEl operador debe borrar el registro.\n'
        entries, per_rule, _ = sweep.sweep_pair(orig, new2, 'x.md', self.rules)
        self.assertEqual(per_rule['debe-added'], 1)

    def test_counter_keeps_the_word(self):
        orig = '# T\n\n## S\n\nSe conserva hasta el día 30. El resto se borra.\n'
        new = '# T\n\n## S\n\nSe conserva hasta el día 30 incluido. El resto se borra.\n'
        _, per_rule, _ = sweep.sweep_pair(orig, new, 'x.md', self.rules)
        self.assertEqual(per_rule['hasta-dropped'], 0)

    def test_identical_rewrite(self):
        text = read('sweep-original.md')
        entries, _, stats = sweep.sweep_pair(text, text, 'x.md', self.rules)
        self.assertEqual(entries, [])
        self.assertTrue(stats['identical'])

    def test_command_line_writes_the_worklist(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = sweep.main(['--orig', os.path.join(FIX, 'sweep-original.md'),
                               '--new', os.path.join(FIX, 'sweep-rewrite.md'),
                               '--to', os.path.join(self.tmp, 'out'), '--rules', RULES])
        self.assertEqual(code, 0)
        with open(os.path.join(self.tmp, 'out', 'sweep-original.worklist.md'), encoding='utf-8') as f:
            text = f.read()
        self.assertIn('hasta-dropped (forward)', text)
        self.assertIn('debe-added (reverse)', text)
        self.assertIn('sidebyside.py --max-words 250', text)
        self.assertIn('hasta-dropped', out.getvalue())

    def test_max_words_default_is_the_sidebyside_default(self):
        self.assertEqual(sweep.MAX_WORDS, sidebyside.MAX_WORDS)
        self.assertEqual(sweep.MAX_WORDS, 250)
        self.assertIn('250', sweep.__doc__)

    def test_byte_order_mark_is_not_a_change(self):
        # a UTF-8 BOM on one side only: the files are the same text
        src = read('sweep-original.md')
        a, b = os.path.join(self.tmp, 'a.md'), os.path.join(self.tmp, 'b.md')
        with open(a, 'w', encoding='utf-8-sig') as f:
            f.write(src)
        with open(b, 'w', encoding='utf-8') as f:
            f.write(src)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = sweep.main(['--orig', a, '--new', b, '--to', os.path.join(self.tmp, 'out'), '--rules', RULES])
        self.assertEqual(code, 0)
        self.assertIn('identical files: a.md', out.getvalue())

    def test_rule_file_with_byte_order_mark(self):
        bom = os.path.join(self.tmp, 'bom.tsv')
        with open(RULES, encoding='utf-8') as f, open(bom, 'w', encoding='utf-8-sig') as g:
            g.write(f.read())
        self.assertEqual([r['id'] for r in sweep.load_rules(bom)], [r['id'] for r in self.rules])

    def test_bad_rule_file_is_a_usage_error(self):
        bad = os.path.join(self.tmp, 'bad.tsv')
        with open(bad, 'w', encoding='utf-8') as f:
            f.write('id\tdirection\tpattern\tcounter\tnote\nx\tsideways\t\\bhasta\\b\t\tnota\n')
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as cm:
            sweep.load_rules(bad)
        self.assertEqual(cm.exception.code, 2)


if __name__ == '__main__':
    unittest.main()
