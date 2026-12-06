"""Tests of integrity.py on Spanish documents: number formats and
--normalize-numbers, Spanish dates, reference families, both keyword sets and
--keywords, the three quotation styles, and --expected."""

import contextlib
import io
import os
import re
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'scripts'))
FIX = os.path.join(ROOT, 'tests', 'fixtures', 'core')

import integrity  # noqa: E402

REFS = [re.compile(p) for p in integrity.BUILTIN_REFS]


def read(name):
    with open(os.path.join(FIX, name), encoding='utf-8') as f:
        return f.read()


def extract(text, kw=None):
    return integrity.Extract(text, REFS, (), kw)


class Runner(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='pts-integrity-')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_pair(self, orig, new, *args):
        """Run integrity.main on two texts; return (exit code, output)."""
        pa, pb = os.path.join(self.tmp, 'a.md'), os.path.join(self.tmp, 'b.md')
        with open(pa, 'w', encoding='utf-8') as f:
            f.write(orig)
        with open(pb, 'w', encoding='utf-8') as f:
            f.write(new)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = integrity.main([pa, pb] + list(args))
        return code, out.getvalue()

    def file(self, name, text):
        p = os.path.join(self.tmp, name)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(text)
        return p


DOC = '# Prueba\n\n## Datos\n\n%s\n'


class Fixture(Runner):

    def test_rewrite_of_the_fixture_passes(self):
        code, out = self.run_pair(read('integrity-original.md'), read('integrity-rewrite.md'))
        self.assertEqual(code, 0, out)
        self.assertIn('INTEGRITY: PASS', out)

    def test_identical(self):
        text = read('integrity-original.md')
        code, out = self.run_pair(text, text)
        self.assertEqual(code, 0, out)


class Numbers(Runner):

    FORMATS = ['1 048 576', '1 048 576', '1 048 576', '1.048.576', '1,048,576',
               '0,75', '0.75', '25 %', '25%', '12,5 %', '1.234,56', '1,234.56', '3.º', '1.ª', '1.234']

    def test_each_format_is_one_item(self):
        for tok in self.FORMATS:
            e = extract(DOC % ('El valor es %s en el nodo.' % tok))
            self.assertEqual([t for t, _ in e.numbers], [tok], tok)

    def test_invisible_space_change_is_named(self):
        code, out = self.run_pair(DOC % 'Son 1\u00a0048 nodos.', DOC % 'Son 1\u2009048 nodos.')
        self.assertEqual(code, 1, out)
        self.assertIn("dropped number '1<NBSP>048'", out)
        self.assertIn("added   number '1<THIN>048'", out)

    def test_dotted_sequences_and_lists(self):
        e = extract(DOC % 'La IP es 192.0.2.10, la versión 2.1.3 y la lista 1,2,3.')
        self.assertEqual([t for t, _ in e.numbers], ['192.0.2.10', '2.1.3', '1,2,3'])

    def test_format_change_fails_by_default(self):
        for a, b in [('0,75', '0.75'), ('1 048 576', '1.048.576'), ('25 %', '25%'), ('1.234', '1234'),
                     ('1 048', '1 048'), ('3.º', '3º')]:
            code, out = self.run_pair(DOC % ('El umbral es %s hoy.' % a), DOC % ('El umbral es %s hoy.' % b))
            self.assertEqual(code, 1, (a, b, out))
            self.assertIn('dropped number %r' % integrity.visible(a), out)
            self.assertIn('added   number %r' % integrity.visible(b), out)

    def test_normalize_numbers_reports_format_changes_as_info(self):
        for a, b in [('0,75', '0.75'), ('1 048 576', '1.048.576'), ('1,048,576', '1 048 576'), ('25 %', '25%'),
                     ('12,5 %', '12.5%'), ('1.234,56', '1 234,56'), ('3.º', '3º')]:
            code, out = self.run_pair(DOC % ('El umbral es %s hoy.' % a), DOC % ('El umbral es %s hoy.' % b),
                                      '--normalize-numbers')
            self.assertEqual(code, 0, (a, b, out))
            self.assertIn('INFO format  number %r -> %r' % (a, b), out)

    def test_normalize_numbers_keeps_value_changes(self):
        for a, b in [('0,75', '0.57'), ('0,50', '0.5'), ('25 %', '25'), ('1 048 576', '1 048 577')]:
            code, out = self.run_pair(DOC % ('El umbral es %s hoy.' % a), DOC % ('El umbral es %s hoy.' % b),
                                      '--normalize-numbers')
            self.assertEqual(code, 1, (a, b, out))

    def test_normalize_numbers_ambiguous_token_is_a_warning_and_not_converted(self):
        code, out = self.run_pair(DOC % 'El lote tiene 1.234 registros.', DOC % 'El lote tiene 1.234 registros.',
                                  '--normalize-numbers')
        self.assertEqual(code, 0, out)
        self.assertIn('[WARN] 4. Numbers', out)
        self.assertIn("ambiguous number '1.234' (original line 5)", out)
        # converted by the writer: still a dropped and an added item
        code, out = self.run_pair(DOC % 'El lote tiene 1.234 registros.', DOC % 'El lote tiene 1234 registros.',
                                  '--normalize-numbers')
        self.assertEqual(code, 1, out)
        self.assertIn("dropped number '1.234'", out)
        self.assertIn("added   number '1234'", out)
        self.assertIn("ambiguous number '1.234'", out)

    def test_parse_number(self):
        cases = {'1 048 576': '1048576', '1.048.576': '1048576', '1,048,576': '1048576', '0,75': '0.75',
                 '0.75': '0.75', '25 %': '25%', '12,5 %': '12.5%', '1.234,56': '1234.56', '1,234.56': '1234.56',
                 '0,50': '0.50', '3.º': '3º', '1234': '1234', '0.125': '0.125', '1.234': None, '12,500': None}
        for tok, key in cases.items():
            self.assertEqual(integrity.parse_number(tok), key, tok)

    def test_expected_authorizes_a_format_change(self):
        exp = self.file('exp.txt', '# Reglas de la casa: punto decimal\n~ 0,75 => 0.75\n')
        code, out = self.run_pair(DOC % 'El umbral es 0,75 hoy.', DOC % 'El umbral es 0.75 hoy.', '--expected', exp)
        self.assertEqual(code, 0, out)
        self.assertIn('authorized', out)

    def test_number_in_words_is_not_a_number(self):
        code, out = self.run_pair(DOC % 'El servicio reintenta 3 veces.', DOC % 'El servicio reintenta tres veces.')
        self.assertEqual(code, 1, out)
        self.assertIn("dropped number '3'", out)


class Dates(Runner):

    def test_spanish_dates_are_one_item_each(self):
        e = extract(DOC % ('La revisión fue el 3 de marzo de 2026, la entrega en marzo de 2026, el corte el '
                           '03/03/2026, el aviso el 1.º de mayo, el cierre el 4 de Junio y el inicio el 2026-03-02.'))
        self.assertEqual([t for t, _ in e.numbers],
                         ['2026-03-02', '03/03/2026', '3 de marzo de 2026', 'marzo de 2026', '1.º de mayo',
                          '4 de Junio'])

    def test_changed_date_fails(self):
        for a, b in [('3 de marzo de 2026', '4 de marzo de 2026'), ('marzo de 2026', 'abril de 2026'),
                     ('03/03/2026', '03/04/2026'), ('3 de marzo de 2026', '2026-03-03')]:
            code, out = self.run_pair(DOC % ('El corte es el %s.' % a), DOC % ('El corte es el %s.' % b))
            self.assertEqual(code, 1, (a, b))
            self.assertIn('dropped number %r' % a, out)

    def test_iso_date_after_the_word_iso_is_a_date(self):
        e = extract(DOC % 'La fecha ISO 2026-03-03 es la del corte.')
        self.assertEqual([t for t, _ in e.numbers], ['2026-03-03'])
        self.assertEqual(e.refs, [])


class References(Runner):

    FAMILIES = [
        ('Véase la Sección 4.2 del manual.', 'Sección 4.2'),
        ('Lo fijan las secciones 3 del manual.', 'Secciones 3'),
        ('Véase el apartado 2.1 del manual.', 'Apartado 2.1'),
        ('Véase el Capítulo 7 del manual.', 'Capítulo 7'),
        ('Véase la cláusula 9.3 del contrato.', 'Cláusula 9.3'),
        ('Véase la Figura 5 del manual.', 'Figura 5'),
        ('Véase la Fig. 5 del manual.', 'Fig. 5'),
        ('Véase la tabla 3 del manual.', 'Tabla 3'),
        ('Véase el Apéndice A del manual.', 'Apéndice A'),
        ('Véase el anexo IV del contrato.', 'Anexo IV'),
        ('Véase la Parte 2 de la norma.', 'Parte 2'),
        ('Véase el párrafo 3 del informe.', 'Párrafo 3'),
        ('Véase el artículo 12 de la ley.', 'Artículo 12'),
        ('Véase el artículo 3.º de la ley.', 'Artículo 3.º'),
        ('Véase el art. 5 del reglamento.', 'Art. 5'),
        ('Véase el Epígrafe 2 del convenio.', 'Epígrafe 2'),
        ('See Section 4 and the rest.', 'Section 4'),
        ('See Annex B and the rest.', 'Annex B'),
        ('Véase el § 5.4 del texto.', '§ 5.4'),
        ('Se aplica la norma UNE 157001:2014 al proyecto.', 'UNE 157001:2014'),
        ('Se aplica la norma UNE-EN 1090-2 al proyecto.', 'UNE-EN 1090-2'),
        ('Se aplica la norma UNE-EN ISO 9001:2015 al proyecto.', 'UNE-EN ISO 9001:2015'),
        ('Se aplica la norma UNE-ISO/IEC 27001 al proyecto.', 'UNE-ISO/IEC 27001'),
        ('Se aplica la norma ISO 8601 al proyecto.', 'ISO 8601'),
        ('Se aplica la RFC 9110 al proyecto.', 'RFC 9110'),
        ('Lo regula el Real Decreto 2032/2009 desde entonces.', 'Real Decreto 2032/2009'),
        ('Lo regula el RD 2032/2009 desde entonces.', 'RD 2032/2009'),
        ('Lo regula el Real Decreto-ley 6/2023 desde entonces.', 'Real Decreto-ley 6/2023'),
        ('Lo regula la Ley 39/2015 desde entonces.', 'Ley 39/2015'),
        ('Lo regula la Ley Orgánica 3/2018 desde entonces.', 'Ley Orgánica 3/2018'),
        ('Lo regula la Orden HAP/1650/2015 desde entonces.', 'Orden HAP/1650/2015'),
        ('Lo regula el Reglamento (UE) 2023/1230 desde entonces.', 'Reglamento (UE) 2023/1230'),
        ('Lo regula el Reglamento (CE) n.º 765/2008 desde entonces.', 'Reglamento (CE) n.º 765/2008'),
        ('Lo regula la Directiva 2006/42/CE desde entonces.', 'Directiva 2006/42/CE'),
        ('Lo regula la Regulation (EU) 2016/679 desde entonces.', 'Regulation (EU) 2016/679'),
        ('Lo publica el BOE-A-2010-927 desde entonces.', 'BOE-A-2010-927'),
        ('El requisito REQ-12 lo exige.', 'REQ-12'),
        ('El fallo CVE-2024-1234 lo explica.', 'CVE-2024-1234'),
        ('El fichero guia-despliegue.md lo explica.', 'guia-despliegue.md'),
    ]

    def test_each_family_is_one_reference(self):
        for sentence, ref in self.FAMILIES:
            e = extract(DOC % sentence)
            self.assertEqual([t for t, _ in e.refs], [ref], sentence)
            self.assertEqual([t for t, _ in e.numbers], [], sentence)

    def test_dropped_reference_fails(self):
        for sentence, ref in self.FAMILIES:
            code, out = self.run_pair(DOC % sentence, DOC % 'El texto no cita nada.')
            self.assertEqual(code, 1, sentence)
            self.assertIn('dropped reference %r' % ref, out)

    def test_capital_at_sentence_start_is_not_a_change(self):
        code, out = self.run_pair(DOC % 'El cambio sigue la tabla 3 del manual.',
                                  DOC % 'Tabla 3 del manual: el cambio la sigue.')
        self.assertNotIn('reference', ' '.join(l for l in out.split('\n') if 'dropped' in l or 'added' in l))
        self.assertIn('[PASS] 5. References', out)

    def test_abbreviation_change_is_a_change(self):
        code, out = self.run_pair(DOC % 'Lo fija el artículo 5 del reglamento.', DOC % 'Lo fija el art. 5 del reglamento.')
        self.assertEqual(code, 1, out)
        self.assertIn("dropped reference 'Artículo 5'", out)

    def test_shorthand_lists_with_spanish_list_words(self):
        for text, full in [('Aplican REQ-4, 7 y 9.', ['REQ-4', 'REQ-7', 'REQ-9']),
                           ('Aplican REQ-4 e 8.', ['REQ-4', 'REQ-8']),
                           ('Aplican REQ-4 o 7.', ['REQ-4', 'REQ-7']),
                           ('Aplican REQ-7 u 8.', ['REQ-7', 'REQ-8']),
                           ('Apply REQ-4 and 7.', ['REQ-4', 'REQ-7']),
                           ('Aplican ID-007, 8 y 12.', ['ID-007', 'ID-008', 'ID-012'])]:
            e = extract(DOC % text)
            self.assertEqual(sorted(t for t, _ in e.refs), sorted(full), text)
        code, out = self.run_pair(DOC % 'Aplican REQ-4, 7 y 9.', DOC % 'Aplican REQ-4, REQ-7 y REQ-9.')
        self.assertEqual(code, 0, out)


class Keywords(Runner):

    def test_spanish_and_english_sets_longest_first(self):
        e = extract(DOC % ('El cliente DEBE firmar. El servidor NO DEBE reintentar. El operador DEBERÍA revisar. '
                           'Los nodos NO DEBERÁN parar. El agente PUEDE cachear y NO PUEDE borrar. Es OBLIGATORIO, '
                           'NO RECOMENDADO u OPCIONAL. El cliente MUST NOT retry and SHOULD log. DEBERA sin tilde.'))
        self.assertEqual([t for t, _ in e.rfc],
                         ['DEBE', 'NO DEBE', 'DEBERÍA', 'NO DEBERÁN', 'PUEDE', 'NO PUEDE', 'OBLIGATORIO',
                          'NO RECOMENDADO', 'OPCIONAL', 'MUST NOT', 'SHOULD', 'DEBERA'])

    def test_lowercase_force_words_are_not_keywords(self):
        e = extract(DOC % 'El cliente debe firmar y puede reintentar; es obligatorio. En MAYO se revisa.')
        self.assertEqual([t for t, _ in e.rfc], [])

    def test_negation_dropped_fails(self):
        code, out = self.run_pair(DOC % 'El servidor NO DEBE reintentar.', DOC % 'El servidor DEBE reintentar.')
        self.assertEqual(code, 1, out)
        self.assertIn("dropped keyword 'NO DEBE'", out)
        self.assertIn("added   keyword 'DEBE'", out)

    def test_english_keyword_changed_fails(self):
        code, out = self.run_pair(DOC % 'The client MUST retry.', DOC % 'The client SHOULD retry.')
        self.assertEqual(code, 1, out)
        self.assertIn("dropped keyword 'MUST'", out)

    def test_keywords_file(self):
        kw = os.path.join(FIX, 'keywords.txt')
        orig = DOC % 'SE PROHÍBE abrir la carcasa. ES NECESARIO cortar la tensión.'
        new = DOC % 'No abra la carcasa. ES NECESARIO cortar la tensión.'
        code, out = self.run_pair(orig, new)
        self.assertEqual(code, 0, out)
        code, out = self.run_pair(orig, new, '--keywords', kw)
        self.assertEqual(code, 1, out)
        self.assertIn("dropped keyword 'SE PROHÍBE'", out)
        e = integrity.Extract(orig, REFS, (), integrity.keyword_re(['SE PROHÍBE', 'ES NECESARIO']))
        self.assertEqual([t for t, _ in e.rfc], ['SE PROHÍBE', 'ES NECESARIO'])

    def test_missing_keywords_file_is_a_usage_error(self):
        code, _ = self.run_pair(DOC % 'Texto.', DOC % 'Texto.', '--keywords', os.path.join(self.tmp, 'no.txt'))
        self.assertEqual(code, 2)


class Quotes(Runner):

    def test_three_styles_are_quoted_text(self):
        e = extract(DOC % 'Pulse «Guardar cambios», luego “Cerrar sesión” y "Salir del todo".')
        self.assertEqual([q for q, _ in e.quoted], ['Guardar cambios', 'Cerrar sesión', 'Salir del todo'])

    def test_style_change_alone_is_not_a_loss(self):
        code, out = self.run_pair(DOC % 'Pulse «Guardar cambios», luego “Cerrar sesión” y "Salir del todo".',
                                  DOC % 'Pulse "Guardar cambios", luego «Cerrar sesión» y “Salir del todo”.')
        self.assertEqual(code, 0, out)
        code, out = self.run_pair(DOC % 'El aviso dice «Pulse “Aceptar” para seguir».',
                                  DOC % 'El aviso dice “Pulse «Aceptar» para seguir”.')
        self.assertEqual(code, 0, out)

    def test_changed_quoted_text_fails(self):
        for a, b in [('«Guardar cambios»', '«Guardar los cambios»'), ('“Cerrar sesión”', '“Cerrar la sesión”'),
                     ('"Salir del todo"', '"Salir"')]:
            code, out = self.run_pair(DOC % ('Pulse %s ahora.' % a), DOC % ('Pulse %s ahora.' % b))
            self.assertEqual(code, 1, (a, b, out))
            self.assertIn('[FAIL] 11. Quoted text', out)


class Expected(Runner):

    def test_dropped_added_and_authorized(self):
        orig = read('integrity-original.md')
        new = orig.replace('0,75', '0.75').replace('REQ-4, 7 y 9.', 'REQ-4, 7 y 12.')
        # without --expected: three unauthorized differences
        code, out = self.run_pair(orig, new)
        self.assertEqual(code, 1)
        self.assertIn("dropped number '0,75'", out)
        self.assertIn("dropped reference 'REQ-9'", out)
        self.assertIn("added   reference 'REQ-12'", out)
        # with the owner's authorizations
        code, out = self.run_pair(orig, new, '--expected', os.path.join(FIX, 'expected.txt'))
        self.assertEqual(code, 0, out)
        self.assertIn('INTEGRITY: PASS (0 warnings, 0 repeated, 4 authorized)', out)
        self.assertIn('[line 2: ~ 0,75 => 0.75]', out)
        self.assertIn('[line 4: - REQ-9]', out)
        self.assertIn('[line 6: + REQ-12]', out)

    def test_unauthorized_difference_still_fails_and_unused_line_warns(self):
        orig = read('integrity-original.md')
        new = orig.replace('25 %', '30 %')
        code, out = self.run_pair(orig, new, '--expected', os.path.join(FIX, 'expected.txt'))
        self.assertEqual(code, 1)
        self.assertIn("dropped number '25 %'", out)
        self.assertIn('[WARN] expected difference not used (line 4): - REQ-9', out)

    def test_expected_with_normalize_numbers_matches_written_forms(self):
        exp = self.file('exp.txt', '- 1.234\n+ 1234\n')
        code, out = self.run_pair(DOC % 'El lote tiene 1.234 registros.', DOC % 'El lote tiene 1234 registros.',
                                  '--normalize-numbers', '--expected', exp)
        self.assertEqual(code, 0, out)
        self.assertIn('authorized', out)


class NegatedKeywords(Runner):
    """A negation that belongs to a keyword is part of it, whatever stands
    between them in the usual Spanish patterns."""

    CASES = [('El cliente NO SE DEBE conectar.', 'El cliente SE DEBE conectar.', 'NO DEBE', 'DEBE'),
             ('El cliente no DEBE enviar la clave.', 'El cliente DEBE enviar la clave.', 'no DEBE', 'DEBE'),
             ('El campo NO ES OBLIGATORIO.', 'El campo ES OBLIGATORIO.', 'NO OBLIGATORIO', 'OBLIGATORIO'),
             ('El cliente NO PODRÁ enviar.', 'El cliente PODRÁ enviar.', 'NO PODRÁ', 'PODRÁ'),
             ('El cliente NUNCA DEBE enviar la clave.', 'El cliente DEBE enviar la clave.', 'NUNCA DEBE', 'DEBE'),
             ('El cliente **NO** DEBE enviar la clave.', 'El cliente DEBE enviar la clave.', 'NO DEBE', 'DEBE'),
             ('El cliente *NO* DEBE enviar la clave.', 'El cliente DEBE enviar la clave.', 'NO DEBE', 'DEBE'),
             ('Los nodos NO SE LES PUEDE reiniciar.', 'Los nodos SE LES PUEDE reiniciar.', 'NO PUEDE', 'PUEDE')]

    def test_dropped_negation_fails(self):
        for a, b, ka, kb in self.CASES:
            code, out = self.run_pair(DOC % a, DOC % b)
            self.assertEqual(code, 1, (a, out))
            self.assertIn('dropped keyword %r' % ka, out)
            self.assertIn('added   keyword %r' % kb, out)

    def test_added_negation_fails(self):
        for a, b, ka, kb in self.CASES:
            code, out = self.run_pair(DOC % b, DOC % a)
            self.assertEqual(code, 1, (b, out))
            self.assertIn('added   keyword %r' % ka, out)

    def test_clitic_between_is_not_part_of_the_item(self):
        code, out = self.run_pair(DOC % 'El cliente NO SE DEBE conectar.', DOC % 'El cliente NO DEBE conectarse.')
        self.assertEqual(code, 0, out)
        e = extract(DOC % 'No DEBE fallar. Nunca PODRÁN parar. NO DEBERA reintentar.')
        self.assertEqual([t for t, _ in e.rfc], ['no DEBE', 'nunca PODRÁN', 'NO DEBERA'])


class LineBreaks(Runner):
    """Items are matched on the text of a block with its soft line breaks joined."""

    def test_wrapped_items_are_compared(self):
        for a, b, what in [
                ('El cliente NO\nDEBE enviar.', 'El cliente\nDEBE enviar.', "dropped keyword 'NO DEBE'"),
                ('El plazo vence el 3 de\nmarzo sin prórroga.', 'El plazo vence el 3 de\nabril sin prórroga.',
                 "dropped number '3 de marzo'"),
                ('Véase el anexo\nIV del contrato.', 'Véase el anexo\nV del contrato.', "dropped reference 'Anexo IV'"),
                ('Según el Reglamento (UE)\n2023/1230 vigente.', 'Según el Reglamento (CE)\n2023/1230 vigente.',
                 "dropped reference 'Reglamento (UE) 2023/1230'"),
                ('Pulse «Guardar todos\nlos cambios» ahora.', 'Pulse «Guardar\nlos cambios» ahora.',
                 '"Guardar todos los cambios"'),
                ('Sube un 25\n% al año.', 'Sube un 25\nal año.', "dropped number '25 %'")]:
            code, out = self.run_pair(DOC % a, DOC % b)
            self.assertEqual(code, 1, (a, out))
            self.assertIn(what, out)

    def test_wrapped_item_in_a_list_item_and_a_quote(self):
        for a, b in [('- El cliente NO\n  DEBE enviar.', '- El cliente\n  DEBE enviar.'),
                     ('> El cliente NO\n> DEBE enviar.', '> El cliente\n> DEBE enviar.')]:
            code, out = self.run_pair(DOC % a, DOC % b)
            self.assertEqual(code, 1, (a, out))
            self.assertIn("dropped keyword 'NO DEBE'", out)

    def test_wrapped_name_and_line_number(self):
        names = self.file('names.txt', 'bloqueo preventivo\n')
        code, out = self.run_pair(DOC % 'La cuenta pasa a\nbloqueo\npreventivo.', DOC % 'La cuenta pasa a\nbloqueo.',
                                  '--names', names)
        self.assertEqual(code, 1, out)
        self.assertIn("dropped name 'bloqueo preventivo' x1 (original line 6)", out)

    def test_paragraphs_are_not_joined(self):
        e = extract(DOC % 'El valor es NO.\n\nDEBE cumplirse.')
        self.assertEqual([t for t, _ in e.rfc], ['DEBE'])


class LegalReferences(Runner):

    def test_subdivisions_are_part_of_the_reference(self):
        for a, b, ref in [('Véase el apartado 3.1.a) del contrato.', 'Véase el apartado 3.1.b) del contrato.',
                           'Apartado 3.1.a)'),
                          ('Según la letra a) del apartado 2.', 'Según la letra b) del apartado 2.', 'Letra a)'),
                          ('Según el artículo 5 bis.', 'Según el artículo 5 ter.', 'Artículo 5 bis'),
                          ('Según el Título II de la ley.', 'Según el Título III de la ley.', 'Título II'),
                          ('Según el libro I del código.', 'Según el libro II del código.', 'Libro I'),
                          ('Según la disposición adicional primera.', 'Según la disposición adicional segunda.',
                           'Disposición adicional primera'),
                          ('Según la disposición final 2.ª de la ley.', 'Según la disposición final 3.ª de la ley.',
                           'Disposición final 2.ª'),
                          ('En la fase IV del plan.', 'En la fase VI del plan.', 'IV'),
                          ('Según las letras a) y b) del artículo 4.', 'Según las letras a) y c) del artículo 4.',
                           'Letras b)'),
                          ('Según el apartado 3 a) y b).', 'Según el apartado 3 a) y c).', 'Apartado 3 b)'),
                          ('Según el apartado a).', 'Según el apartado b).', 'Apartado a)'),
                          ('Según el párrafo segundo del artículo 3.', 'Según el párrafo tercero del artículo 3.',
                           'Párrafo segundo')]:
            code, out = self.run_pair(DOC % a, DOC % b)
            self.assertEqual(code, 1, (a, out))
            self.assertIn('dropped reference %r' % ref, out)

    def test_case_and_plural_list_are_not_changes(self):
        for a, b in [('Según el real decreto 2032/2009.', 'Según el Real Decreto 2032/2009.'),
                     ('Según la ley orgánica 3/2018.', 'Según la Ley Orgánica 3/2018.'),
                     ('Véase la PARTE 2.', 'Véase la Parte 2.'),
                     ('El plazo vence el 3 de Marzo.', 'El plazo vence el 3 de marzo.'),
                     ('Según los artículos 5, 6 y 7.', 'Según el artículo 5, el artículo 6 y el artículo 7.'),
                     ('Según los artículos 5, 6 y 7 de la ley.', 'Según el artículo 5, el 6 y el artículo 7 de la ley.'
                      .replace('el 6', 'el artículo 6'))]:
            code, out = self.run_pair(DOC % a, DOC % b)
            self.assertEqual(code, 0, (a, out))


class SignsAndAttachedNumbers(Runner):

    def test_sign_is_part_of_the_number(self):
        for a, b, tok in [('La temperatura mínima es -5 °C.', 'La temperatura mínima es 5 °C.', '-5'),
                          ('La temperatura mínima es −5 °C.', 'La temperatura mínima es 5 °C.', '−5'),
                          ('Tolerancia ±5 %.', 'Tolerancia 5 %.', '±5 %')]:
            code, out = self.run_pair(DOC % a, DOC % b)
            self.assertEqual(code, 1, (a, out))
            self.assertIn('dropped number %r' % tok, out)
        e = extract(DOC % 'El intervalo 3-5 y el rango (-2, +2).')
        self.assertEqual([t for t, _ in e.numbers], ['3', '5', '-2', '+2'])

    def test_numbers_joined_to_letters_are_items(self):
        for a, b, what in [('Ocupa 10GB.', 'Ocupa 20GB.', "dropped number '10GB'"),
                           ('Es el 3er paso.', 'Es el 4er paso.', "dropped number '3er'"),
                           ('Es de categoría-3.', 'Es de categoría-4.', "dropped reference 'categoría-3'"),
                           ('Plazo: 3-mar-2026.', 'Plazo: 3-mar-2027.', "dropped number '3-mar-2026'"),
                           ('Lote ab_2026 cerrado.', 'Lote ab_2027 cerrado.', "dropped number '2026'")]:
            code, out = self.run_pair(DOC % a, DOC % b)
            self.assertEqual(code, 1, (a, out))
            self.assertIn(what, out)

    def test_normalize_numbers_sign_and_regrouped_list(self):
        code, out = self.run_pair(DOC % 'Mínimo −5.', DOC % 'Mínimo -5.', '--normalize-numbers')
        self.assertEqual(code, 0, out)
        self.assertIn('INFO format', out)
        code, out = self.run_pair(DOC % 'Puertos 80 443.', DOC % 'Puerto 80443.', '--normalize-numbers')
        self.assertIn('[WARN] 4. Numbers', out)
        self.assertIn("regrouped number '80 443' -> '80443'", out)


class Units(Runner):

    def test_changed_unit_or_comparison_sign_fails(self):
        for a, b in [('Pesa 5 kg.', 'Pesa 5 g.'), ('Cuesta 3,5 millones de euros.', 'Cuesta 3,5 miles de euros.'),
                     ('Si x ≤ 10, parar.', 'Si x ≥ 10, parar.'), ('Ocupa 5 m².', 'Ocupa 5 m³.'),
                     ('Espera 30 s.', 'Espera 30 min.'), ('Plazo de 10 días.', 'Plazo de 10 meses.')]:
            code, out = self.run_pair(DOC % a, DOC % b)
            self.assertEqual(code, 1, (a, out))
            self.assertIn('[FAIL] 4b. Units and comparison signs', out)

    def test_unit_gone_is_a_warning_and_expected_authorizes_a_change(self):
        code, out = self.run_pair(DOC % 'Pesa 5 kg.', DOC % 'Pesa 5.')
        self.assertEqual(code, 0, out)
        self.assertIn('[WARN] 4b. Units', out)
        exp = self.file('exp.txt', '~ 5 kg => 5 g\n')
        code, out = self.run_pair(DOC % 'Pesa 5 kg.', DOC % 'Pesa 5 g.', '--expected', exp)
        self.assertEqual(code, 0, out)
        self.assertNotIn('expected difference not used', out)

    def test_number_dropped_with_its_unit_is_check_4_only(self):
        code, out = self.run_pair(DOC % 'Pesa 5 kg.', DOC % 'Pesa poco.')
        self.assertIn("dropped number '5'", out)
        self.assertIn('[PASS] 4b. Units', out)


class Placement(Runner):

    TABLE = '| Servicio | Puerto |\n|---|---|\n| SSH | %s |\n| HTTP | %s |\n'

    def test_number_moved_between_cells_fails(self):
        code, out = self.run_pair(DOC % (self.TABLE % ('22', '80')), DOC % (self.TABLE % ('80', '22')))
        self.assertEqual(code, 1, out)
        self.assertIn('[FAIL] 6b. Table cells', out)
        self.assertIn("left: number '22'; arrived: number '80'", out)

    def test_reordered_rows_are_a_warning(self):
        a = '| Servicio | Puerto |\n|---|---|\n| SSH | 22 |\n| HTTP | 80 |\n'
        b = '| Servicio | Puerto |\n|---|---|\n| HTTP | 80 |\n| SSH | 22 |\n'
        code, out = self.run_pair(DOC % a, DOC % b)
        self.assertEqual(code, 0, out)
        self.assertIn('[WARN] 6b. Table cells: rows reordered', out)

    def test_item_moved_between_sections_is_a_warning(self):
        a = '# Prueba\n\n## Uno\n\nEl tiempo de espera es 30 s.\n\n## Dos\n\nEl reintento es 5 s.\n'
        b = '# Prueba\n\n## Uno\n\nEl tiempo de espera es 5 s.\n\n## Dos\n\nEl reintento es 30 s.\n'
        code, out = self.run_pair(a, b)
        self.assertEqual(code, 0, out)
        self.assertIn('[WARN] 15. Items per section: 2 item(s) moved between sections', out)

    def test_swap_inside_a_paragraph_is_not_seen(self):
        # known limit (scripts/README.md): the side-by-side reading is the check for it
        code, out = self.run_pair(DOC % 'El valor va de 5 a 10.', DOC % 'El valor va de 10 a 5.')
        self.assertEqual(code, 0, out)


class ExpectedCounts(Runner):

    def test_one_line_authorizes_one_occurrence(self):
        exp = self.file('exp.txt', '~ 0,75 => 0.75\n')
        code, out = self.run_pair(DOC % 'Factor 0,75 y luego 0,75.', DOC % 'Factor 0.75.', '--expected', exp)
        self.assertEqual(code, 1, out)
        self.assertIn('not authorized: line 1 authorizes 1 occurrence(s), 1 left; 2 needed', out)
        exp = self.file('exp2.txt', '- 5\n')
        code, out = self.run_pair(DOC % 'Valores 5, 5 y 5.', DOC % 'Valores 5.', '--expected', exp)
        self.assertIn("[WARN] 4. Numbers", out)
        self.assertIn('INTEGRITY: PASS (2 warnings, 0 repeated, 0 authorized)', out)

    def test_count_suffix(self):
        exp = self.file('exp.txt', '- 5 x2\n')
        code, out = self.run_pair(DOC % 'Valores 5, 5 y 5.', DOC % 'Valores 5.', '--expected', exp)
        self.assertEqual(code, 0, out)
        self.assertIn('INTEGRITY: PASS (0 warnings, 0 repeated, 1 authorized)', out)
        exp = self.file('exp2.txt', '~ 0,75 => 0.75 x2\n')
        code, out = self.run_pair(DOC % 'Factor 0,75 y luego 0,75.', DOC % 'Factor 0.75.', '--expected', exp)
        self.assertEqual(code, 0, out)
        self.assertIn('expected difference not used as written (line 1): ~ 0,75 => 0.75 x2; '
                      'OLD dropped 2 time(s), NEW added 1 time(s)', out)
        exp = self.file('exp3.txt', '- 5 x3\n')
        code, out = self.run_pair(DOC % 'Valores 5, 5 y 5.', DOC % 'Valores 5, 5.', '--expected', exp)
        self.assertIn('used 1 of 3', out)

    def test_bad_count_is_a_usage_error(self):
        exp = self.file('exp.txt', '- 5 x0\n')
        code, _ = self.run_pair(DOC % 'Texto 5.', DOC % 'Texto.', '--expected', exp)
        self.assertEqual(code, 2)


class QuotesOneWord(Runner):

    def test_one_word_and_single_quotes(self):
        for a, b in [('Pulse «Guardar».', 'Pulse «Enviar».'), ('Pulse "Guardar".', 'Pulse "Enviar".'),
                     ('Pulse ‘Guardar cambios’.', 'Pulse ‘Enviar cambios’.')]:
            code, out = self.run_pair(DOC % a, DOC % b)
            self.assertEqual(code, 1, (a, out))
            self.assertIn('[FAIL] 11. Quoted text', out)


class Files(Runner):

    def test_byte_order_mark_is_not_text(self):
        code, out = self.run_pair('﻿# Título\n\nTexto 5.\n', '# Título\n\nTexto 5.\n')
        self.assertEqual(code, 0, out)

    def test_directory_mode_missing_file_fails(self):
        da, db = os.path.join(self.tmp, 'a'), os.path.join(self.tmp, 'b')
        os.makedirs(da)
        os.makedirs(db)
        for d in (da, db):
            with open(os.path.join(d, 'uno.md'), 'w', encoding='utf-8') as f:
                f.write(DOC % 'Texto 5.')
        with open(os.path.join(da, 'dos.md'), 'w', encoding='utf-8') as f:
            f.write(DOC % 'Texto 6.')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = integrity.main([da, db, '--quiet'])
        self.assertEqual(code, 1)
        self.assertIn('[FAIL] missing in the rewritten directory: dos.md', out.getvalue())


if __name__ == '__main__':
    unittest.main()
