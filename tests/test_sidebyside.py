"""Tests of sidebyside.py on a small Spanish document: sentence pairing
around «¿…?», «¡…!», and Spanish abbreviations, a moved sentence, and a
changed sentence."""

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


def read(name):
    with open(os.path.join(FIX, name), encoding='utf-8') as f:
        return f.read()


class SideBySide(unittest.TestCase):

    def setUp(self):
        self.text, self.o = sidebyside.compare(read('sbs-original.md'), read('sbs-rewrite.md'), 'sbs.md')

    def states(self):
        return [(p.state, p.a, p.b) for p in self.o.pairs]

    def test_sentences_split_around_spanish_marks_and_abbreviations(self):
        sents = [s.text for s in sidebyside.split_sents(read('sbs-original.md').split('## Notas')[1])]
        self.assertEqual(sents, ['La Sra. Ruiz aprueba las altas del área de finanzas.',
                                 'El art. 5 de la política interna fija los permisos.',
                                 '¡Atención!',
                                 'Una cuenta inactiva se bloquea a los 90 días.'])

    def test_unchanged_question_and_abbreviation_sentences(self):
        unchanged = [a for st, a, _ in self.states() if st == 'unchanged']
        self.assertIn('¿Qué ocurre si el directorio no responde? El servicio reintenta la consulta tres veces, '
                      'p. ej. tras un corte de red.', unchanged)
        self.assertIn('La Sra. Ruiz aprueba las altas del área de finanzas. El art. 5 de la política interna '
                      'fija los permisos. ¡Atención!', unchanged)

    def test_moved_sentence(self):
        moved = [p for p in self.o.pairs if p.state.startswith('moved')]
        self.assertEqual(sorted(p.state for p in moved), ['moved-in', 'moved-out'])
        inn, out = sorted(moved, key=lambda p: p.state)
        self.assertEqual(out.a, inn.b)
        self.assertIn(out.a, ('El servicio devuelve el error 503 al cliente.',
                              'El administrador revisa el registro de auditoría cada semana.'))
        self.assertIs(out.other, inn)
        self.assertIn('Moves in this section: [%d] -> [%d]' % (out.n, inn.n), self.text)

    def test_changed_sentences(self):
        changed = [(a, b) for st, a, b in self.states() if st == 'changed']
        self.assertEqual(changed, [('Una cuenta inactiva se bloquea a los 90 días.',
                                    'Una cuenta sin actividad se bloquea a los 90 días.')])
        self.assertIn('DIFF: Una cuenta [-inactiva-] {+sin actividad+} se bloquea a …', self.text)

    def test_list_items_pair_one_to_one(self):
        items = [p for p in self.o.pairs if p.kind.startswith('list item')]
        self.assertEqual([(p.kind, p.state) for p in items],
                         [('list item 1', 'unchanged'), ('list item 2', 'unchanged')])
        self.assertEqual(self.o.warnings, [])

    def test_command_line(self):
        tmp = tempfile.mkdtemp(prefix='pts-sbs-')
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = sidebyside.main(['--orig', os.path.join(FIX, 'sbs-original.md'),
                                        '--new', os.path.join(FIX, 'sbs-rewrite.md'), '--to', tmp])
            self.assertEqual(code, 0)
            with open(os.path.join(tmp, 'sbs-original.compare.md'), encoding='utf-8') as f:
                self.assertIn('# Side by side: sbs-original.md', f.read())
        finally:
            shutil.rmtree(tmp)

    def test_bom_on_one_side_is_not_a_change(self):
        tmp = tempfile.mkdtemp(prefix='pts-sbs-')
        try:
            orig = os.path.join(tmp, 'a.md')
            with open(orig, 'w', encoding='utf-8-sig') as f:
                f.write(read('sbs-original.md'))
            with contextlib.redirect_stdout(io.StringIO()):
                code = sidebyside.main(['--orig', orig, '--new', os.path.join(FIX, 'sbs-original.md'),
                                        '--to', os.path.join(tmp, 'out')])
            self.assertEqual(code, 0)
            with open(os.path.join(tmp, 'out', 'a.compare.md'), encoding='utf-8') as f:
                self.assertNotIn('\ufeff', f.read())
        finally:
            shutil.rmtree(tmp)


if __name__ == '__main__':
    unittest.main()
