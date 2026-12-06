"""Tests of mdtext.py: Spanish sentence splitting, word tokens, and the
Spanish syllable count."""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'scripts'))

import mdtext  # noqa: E402


def sentences(text):
    return [s for _, s in mdtext.split_sentences(text)]


class SentenceSplitting(unittest.TestCase):

    def check(self, text, expected):
        self.assertEqual(sentences(text), expected)

    def test_question_and_exclamation_marks(self):
        self.check('¿Está activo el nodo? Sí, lo está. ¡Atención! El disco está lleno.',
                   ['¿Está activo el nodo?', 'Sí, lo está.', '¡Atención!', 'El disco está lleno.'])

    def test_question_followed_by_lowercase_does_not_split(self):
        self.check('¿Está activo el nodo? entonces el balanceador lo incluye.',
                   ['¿Está activo el nodo? entonces el balanceador lo incluye.'])

    def test_next_sentence_opens_with_inverted_mark_or_guillemet(self):
        self.check('El nodo responde. ¿Cuánto tarda? «Menos de un segundo», dice el registro.',
                   ['El nodo responde.', '¿Cuánto tarda?', '«Menos de un segundo», dice el registro.'])

    def test_closing_guillemet_after_the_point(self):
        self.check('El aviso dice «Sesión cerrada.» Después se abre otra.',
                   ['El aviso dice «Sesión cerrada.»', 'Después se abre otra.'])

    def test_por_ejemplo(self):
        self.check('El nodo falla, p. ej. por un corte de red. Después se reinicia.',
                   ['El nodo falla, p. ej. por un corte de red.', 'Después se reinicia.'])
        self.check('Hay causas externas, p. ej. Una caída del proveedor.',
                   ['Hay causas externas, p. ej. Una caída del proveedor.'])

    def test_abbreviations_that_never_end_a_sentence(self):
        self.check('El valor es aprox. 5 ms. El máx. es 10 ms y el mín. es 1 ms.',
                   ['El valor es aprox. 5 ms.', 'El máx. es 10 ms y el mín. es 1 ms.'])
        self.check('Compare TCP vs. UDP en la red interna. Luego mida.',
                   ['Compare TCP vs. UDP en la red interna.', 'Luego mida.'])
        self.check('Se cifra todo, incl. Los registros de auditoría.',
                   ['Se cifra todo, incl. Los registros de auditoría.'])
        self.check('Véase el manual (cf. Anexo B). El resto es igual.',
                   ['Véase el manual (cf. Anexo B).', 'El resto es igual.'])

    def test_etc(self):
        self.check('Se usan colas, discos, etc. para el búfer. Etc. es una abreviatura.',
                   ['Se usan colas, discos, etc. para el búfer.', 'Etc. es una abreviatura.'])
        self.check('Se usan colas, discos, etc. El búfer es local.',
                   ['Se usan colas, discos, etc.', 'El búfer es local.'])

    def test_abbreviations_before_a_number(self):
        self.check('Véase el art. 5 de la norma. La pág. 12 lo explica.',
                   ['Véase el art. 5 de la norma.', 'La pág. 12 lo explica.'])
        self.check('Lo muestra la fig. 3 y el apdo. 4 lo detalla. Fin.',
                   ['Lo muestra la fig. 3 y el apdo. 4 lo detalla.', 'Fin.'])
        self.check('El registro n.º 4 está vacío. El núm. 5 no.',
                   ['El registro n.º 4 está vacío.', 'El núm. 5 no.'])
        self.check('Lo trata el cap. 2, la sec. 3 y la ec. 7 del vol. 1. Fin.',
                   ['Lo trata el cap. 2, la sec. 3 y la ec. 7 del vol. 1.', 'Fin.'])

    def test_abbreviation_before_a_number_ends_a_sentence_before_a_word(self):
        self.check('El dato está en la pág. Siguiente paso: validar.',
                   ['El dato está en la pág.', 'Siguiente paso: validar.'])

    def test_titles_and_forms_of_address(self):
        self.check('Lo firma el Sr. Ruiz. Después lo revisa la Dra. Soler.',
                   ['Lo firma el Sr. Ruiz.', 'Después lo revisa la Dra. Soler.'])
        self.check('Lo aprueba D.ª Elena Vidal. El resto espera.',
                   ['Lo aprueba D.ª Elena Vidal.', 'El resto espera.'])
        self.check('Lo aprueba D. Luis Mora y la Sra. Vidal lo firma.',
                   ['Lo aprueba D. Luis Mora y la Sra. Vidal lo firma.'])

    def test_abbreviations_of_several_parts(self):
        self.check('La empresa opera en EE. UU. y en México. El contrato vence.',
                   ['La empresa opera en EE. UU. y en México.', 'El contrato vence.'])
        self.check('Lo emite Servicios Técnicos, S. A. y lo paga el cliente.',
                   ['Lo emite Servicios Técnicos, S. A. y lo paga el cliente.'])
        self.check('Lo emite Servicios Técnicos, S. L. El cliente paga.',
                   ['Lo emite Servicios Técnicos, S. L.', 'El cliente paga.'])
        self.check('Abre a las 9 a. m. El cierre es a las 18 h.',
                   ['Abre a las 9 a. m.', 'El cierre es a las 18 h.'])

    def test_initials(self):
        self.check('Lo escribieron J. Ruiz y M. Soler. Se publicó en 2025.',
                   ['Lo escribieron J. Ruiz y M. Soler.', 'Se publicó en 2025.'])
        self.check('El informe es de J. Ruiz, con M. Soler y A. Vidal. Se publicó.',
                   ['El informe es de J. Ruiz, con M. Soler y A. Vidal.', 'Se publicó.'])
        self.check('Lo firmó por J. Ruiz el jefe de turno. Fin.',
                   ['Lo firmó por J. Ruiz el jefe de turno.', 'Fin.'])
        self.check('El equipo tiene la clase A. Después se certifica.',
                   ['El equipo tiene la clase A.', 'Después se certifica.'])

    def test_initials_after_a_verb_and_runs_of_initials(self):
        self.check('Lo escribió J. Ruiz. Se publicó en 2025.',
                   ['Lo escribió J. Ruiz.', 'Se publicó en 2025.'])
        self.check('El manual cita a J. R. Mora. Fin.', ['El manual cita a J. R. Mora.', 'Fin.'])
        self.check('Pase a la fase B. Después cierre.', ['Pase a la fase B.', 'Después cierre.'])

    def test_month_and_other_abbreviations_before_a_number(self):
        self.check('Está en vigor desde ene. 2026. El resto no.',
                   ['Está en vigor desde ene. 2026.', 'El resto no.'])
        self.check('Venció en dic. 2025 y se renovó. Fin.', ['Venció en dic. 2025 y se renovó.', 'Fin.'])
        self.check('Tel. 900 000 000. Fin.', ['Tel. 900 000 000.', 'Fin.'])
        self.check('Use la v. 2.1 del cliente. Fin.', ['Use la v. 2.1 del cliente.', 'Fin.'])

    def test_abbreviation_before_a_roman_numeral(self):
        self.check('Lo dice el cap. IV del pliego. Fin.', ['Lo dice el cap. IV del pliego.', 'Fin.'])
        self.check('Es un método del s. XX. Fin.', ['Es un método del s. XX.', 'Fin.'])

    def test_company_abbreviations(self):
        self.check('Lo presta la Cía. Ejemplo de Redes. Fin.', ['Lo presta la Cía. Ejemplo de Redes.', 'Fin.'])

    def test_aprox_max_min_end_a_sentence_before_a_capital(self):
        self.check('El enlace llega a 5 Gb/s aprox. El resto no.',
                   ['El enlace llega a 5 Gb/s aprox.', 'El resto no.'])
        self.check('El valor queda en 10 ms máx. Después baja.', ['El valor queda en 10 ms máx.', 'Después baja.'])
        self.check('Tarda aprox. 5 min y el resto no.', ['Tarda aprox. 5 min y el resto no.'])

    def test_numbers_and_identifiers_do_not_split(self):
        self.check('La versión 3.11 corrige el apartado 5.4. Cuesta 3,5 €. El fichero es guia.md y basta.',
                   ['La versión 3.11 corrige el apartado 5.4.', 'Cuesta 3,5 €.',
                    'El fichero es guia.md y basta.'])

    def test_sentence_starting_with_an_accented_capital(self):
        self.check('El nodo cae. Él mismo se recupera. Ésta es otra.',
                   ['El nodo cae.', 'Él mismo se recupera.', 'Ésta es otra.'])

    def test_inside_parentheses(self):
        self.check('El valor (véase la nota. Es provisional.) no cambia. Fin.',
                   ['El valor (véase la nota. Es provisional.) no cambia.', 'Fin.'])


class Tokens(unittest.TestCase):

    def test_plain_tokens_keep_spanish_letters_and_ordinals(self):
        toks = mdtext.plain_tokens('El n.º 4 y la 1.ª versión de la señal, `cola·x`, añaden ÚLTIMA pingüino.')
        for t in ('n.º', '1.ª', 'versión', 'señal', 'añaden', 'ÚLTIMA', 'pingüino', '`cola·x`'):
            self.assertIn(t, toks)
        self.assertNotIn('n', toks)

    def test_multiplication_sign_is_not_a_letter(self):
        self.assertEqual(mdtext.plain_tokens('3×4'), ['3', '4'])

    def test_is_wordlike(self):
        self.assertTrue(mdtext.is_wordlike('ñandú'))
        self.assertTrue(mdtext.is_wordlike('Ángel'))
        self.assertTrue(mdtext.is_wordlike('n.º'))
        self.assertFalse(mdtext.is_wordlike('1.ª'))
        self.assertFalse(mdtext.is_wordlike('`código`'))

    def test_count_words(self):
        text = mdtext.inline_to_plain('El **nodo** `cola principal` responde — ¿en 5 ms?')
        self.assertEqual(mdtext.count_words(text), 7)   # the dash is not a word


class Syllables(unittest.TestCase):

    KNOWN = {
        # plain words
        'casa': 2, 'servidor': 3, 'protocolo': 4, 'base': 2, 'datos': 2, 'ÁRBOL': 2, 'Ñandú': 2,
        # diphthongs
        'aire': 2, 'ciudad': 2, 'cuidado': 3, 'cliente': 2, 'historia': 3, 'agua': 2,
        'autenticación': 5, 'configuración': 5, 'recuperación': 5, 'construcción': 3,
        # weak + weak, also with an accent on the second
        'jesuita': 3, 'lingüística': 4, 'construí': 2, 'huir': 1,
        # triphthongs
        'buey': 1, 'averiguáis': 4, 'estudiáis': 3, 'Paraguay': 3,
        # hiatus of two strong vowels
        'poeta': 3, 'leer': 2, 'caos': 2, 'aeropuerto': 5, 'electroencefalograma': 9,
        # hiatus with an accented weak vowel
        'país': 2, 'día': 2, 'río': 2, 'oído': 3, 'aún': 2, 'baúl': 2, 'ahí': 2, 'vehículo': 4,
        'guía': 2, 'actúa': 3, 'reúne': 3,
        # silent u, and ü
        'querer': 2, 'guerra': 2, 'búsqueda': 3, 'guion': 1, 'quórum': 2, 'pingüino': 3, 'cigüeña': 3,
        # y as a vowel and as a consonant
        'muy': 1, 'hoy': 1, 'rey': 1, 'y': 1, 'reyes': 2, 'ayuda': 3,
    }

    def test_known_counts(self):
        wrong = {w: mdtext.syllables(w) for w, n in self.KNOWN.items() if mdtext.syllables(w) != n}
        self.assertEqual(wrong, {})

    def test_hyphenated_numbers_and_code(self):
        self.assertEqual(mdtext.syllables('cliente-servidor'), 5)
        self.assertEqual(mdtext.syllables('2026'), 1)
        self.assertEqual(mdtext.syllables('`cola`'), 1)


class Units(unittest.TestCase):

    def test_analyze_text_spanish_paragraph_and_cells(self):
        doc = mdtext.analyze_text('# Título\n\n¿Qué hace el nodo? Reintenta, p. ej. tres veces.\n\n'
                                  '| Campo | Uso |\n|---|---|\n| `id` | Identificador del registro |\n')
        texts = [(s.kind, s.text, s.fragment) for s in doc.sentences]
        self.assertIn(('para', '¿Qué hace el nodo?', False), texts)
        self.assertIn(('para', 'Reintenta, p. ej. tres veces.', False), texts)
        self.assertIn(('cell', 'Identificador del registro', True), texts)


if __name__ == '__main__':
    unittest.main()
