"""Tests of the Spanish trap lists traps.tsv and traps-logic.tsv.

Checks that each rule file parses with five columns and unique ids, that every
pattern and counter compiles under the semantics of sweep.py (compile_rx), and
that every rule fires on its positive sentence pairs and stays silent on its
negative ones (fixtures/traps/pairs.tsv, invented Spanish sentences).

The matching uses sweep.py of the skill (compile_rx, load_rules, sweep_pair).
If that module cannot be imported, the rule-level tests use a local copy of
its regex semantics and the end-to-end test is skipped.
"""

import os
import re
import sys
import unittest
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'scripts')
RULE_FILES = [os.path.join(SCRIPTS, 'traps.tsv'), os.path.join(SCRIPTS, 'traps-logic.tsv')]
PAIRS = os.path.join(ROOT, 'tests', 'fixtures', 'traps', 'pairs.tsv')
HEADER = ['id', 'direction', 'pattern', 'counter', 'note']

try:
    sys.path.insert(0, SCRIPTS)
    import sweep  # noqa: E402
except ImportError:  # the port of sweep.py is not there: use the same semantics locally
    sweep = None


def compile_rx(pat):
    """compile_rx of sweep.py: case-insensitive unless the pattern has an
    uppercase letter (escape sequences do not count)."""
    if sweep is not None:
        return sweep.compile_rx(pat)
    if not pat:
        return None
    flags = 0 if re.search(r'[A-Z]', re.sub(r'\\.', '', pat)) else re.I
    return re.compile(pat, flags)


def read_rows(path):
    """(line number, list of fields) of each data line after the header."""
    rows, head = [], None
    with open(path, encoding='utf-8') as f:
        for ln, line in enumerate(f, 1):
            if not line.strip() or line.startswith('#'):
                continue
            fields = line.rstrip('\n').split('\t')
            if head is None:
                head = fields
                continue
            rows.append((ln, fields))
    return head, rows


def load(path):
    if sweep is not None:
        return sweep.load_rules(path)
    _, rows = read_rows(path)
    return [{'id': f[0].strip(), 'dir': f[1].strip().lower(), 'pattern': compile_rx(f[2]),
             'counter': compile_rx(f[3].strip()), 'note': f[4].strip()} for _, f in rows]


def fires(rule, orig, new):
    """The decision of sweep_pair for one changed unit."""
    if rule['dir'] == 'forward':
        hits = rule['pattern'].findall(orig)
        if not hits:
            return False
        if rule['counter'] is not None and len(rule['counter'].findall(new)) >= len(hits):
            return False
        return True
    hits = len(rule['pattern'].findall(new))
    base = len(rule['pattern'].findall(orig)) + (len(rule['counter'].findall(orig)) if rule['counter'] else 0)
    return hits > base


def read_pairs():
    pairs = []
    with open(PAIRS, encoding='utf-8') as f:
        head = None
        for ln, line in enumerate(f, 1):
            if not line.strip() or line.startswith('#'):
                continue
            fields = line.rstrip('\n').split('\t')
            if head is None:
                head = fields
                continue
            pairs.append((ln, fields))
    return head, pairs


def all_rules():
    rules = []
    for p in RULE_FILES:
        rules += load(p)
    return {r['id']: r for r in rules}


class RuleFiles(unittest.TestCase):

    def test_columns_and_unique_ids(self):
        seen = Counter()
        for path in RULE_FILES:
            head, rows = read_rows(path)
            name = os.path.basename(path)
            self.assertEqual(head, HEADER, name)
            self.assertTrue(rows, name)
            for ln, f in rows:
                self.assertEqual(len(f), 5, '%s:%d has %d columns' % (name, ln, len(f)))
                self.assertRegex(f[0], r'^[a-z0-9]+(-[a-z0-9]+)*$', '%s:%d id' % (name, ln))
                self.assertIn(f[1], ('forward', 'reverse'), '%s:%d direction' % (name, ln))
                self.assertTrue(f[2], '%s:%d pattern' % (name, ln))
                self.assertTrue(f[4], '%s:%d note' % (name, ln))
                seen[f[0]] += 1
        dup = [i for i, n in seen.items() if n > 1]
        self.assertEqual(dup, [], 'ids repeated within or across the rule files')

    def test_patterns_and_counters_compile(self):
        for path in RULE_FILES:
            _, rows = read_rows(path)
            for ln, f in rows:
                for col, pat in (('pattern', f[2]), ('counter', f[3])):
                    try:
                        compile_rx(pat)
                    except re.error as e:
                        self.fail('%s:%d %s does not compile: %s' % (os.path.basename(path), ln, col, e))

    def test_load_rules(self):
        for path in RULE_FILES:
            rules = load(path)
            self.assertEqual(len(rules), len(read_rows(path)[1]))


class Fixtures(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.rules = all_rules()
        cls.head, cls.pairs = read_pairs()

    def test_fixture_format(self):
        self.assertEqual(self.head, ['rule', 'expect', 'original', 'rewrite'])
        for ln, f in self.pairs:
            self.assertEqual(len(f), 4, 'pairs.tsv:%d' % ln)
            self.assertIn(f[0], self.rules, 'pairs.tsv:%d unknown rule' % ln)
            self.assertIn(f[1], ('hit', 'none'), 'pairs.tsv:%d' % ln)
            self.assertNotEqual(f[2], f[3], 'pairs.tsv:%d identical sides' % ln)

    def test_every_rule_has_a_positive_and_a_negative_pair(self):
        have = {(f[0], f[1]) for _, f in self.pairs}
        missing = [(i, e) for i in self.rules for e in ('hit', 'none') if (i, e) not in have]
        self.assertEqual(missing, [])

    def test_rules_on_pairs(self):
        wrong = []
        for ln, (rid, expect, orig, new) in self.pairs:
            got = fires(self.rules[rid], orig, new)
            if got != (expect == 'hit'):
                wrong.append('pairs.tsv:%d %s expected %s' % (ln, rid, expect))
        self.assertEqual(wrong, [])

    @unittest.skipIf(sweep is None, 'sweep.py of the skill is not importable')
    def test_rules_on_pairs_through_sweep(self):
        """The same pairs as one-paragraph Markdown documents, through sweep_pair."""
        wrong = []
        for ln, (rid, expect, orig, new) in self.pairs:
            ta = '# Prueba\n\n## Sección\n\n%s\n' % orig
            tb = '# Prueba\n\n## Sección\n\n%s\n' % new
            _, per_rule, _ = sweep.sweep_pair(ta, tb, 'pairs.tsv:%d' % ln, [self.rules[rid]])
            if bool(per_rule[rid]) != (expect == 'hit'):
                wrong.append('pairs.tsv:%d %s expected %s' % (ln, rid, expect))
        self.assertEqual(wrong, [])


if __name__ == '__main__':
    unittest.main()
