"""Tests for skills/precise-technical-spanish/scripts/diagnostics.py.

Every sentence is invented Spanish. A detector lists candidates: the tests
check that the listed forms are found and that the exclusion lists hold.
"""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'skills', 'precise-technical-spanish', 'scripts'))

import diagnostics as d  # noqa: E402
import mdtext  # noqa: E402


def hits(sentence, cat):
    return [x[2] for x in d.find(sentence)[cat]]


class TestPassive(unittest.TestCase):
    def test_listed(self):
        self.assertEqual(hits('La firma es validada por el servidor.', 'passive'), ['es validada'])
        self.assertEqual(hits('La solicitud ha sido rechazada dos veces.', 'passive'), ['ha sido rechazada'])
        self.assertEqual(hits('Los registros fueron leídos por el agente.', 'passive'), ['fueron leídos'])
        self.assertEqual(hits('El informe fue escrito y luego fue devuelto.', 'passive'),
                         ['fue escrito', 'fue devuelto'])
        self.assertEqual(hits('El acceso será previsto en el contrato.', 'passive'), ['será previsto'])
        self.assertEqual(hits('La clave debe ser renovada cada año.', 'passive'), ['ser renovada'])
        self.assertEqual(hits('El valor es siempre recalculado al arrancar.', 'passive'),
                         ['es siempre recalculado'])
        self.assertEqual(hits('El fallo es automáticamente notificado.', 'passive'),
                         ['es automáticamente notificado'])

    def test_not_listed(self):
        for s in ('El valor es adecuado y el formato es válido.',
                  'La conexión es rápida y el disco es sólido.',
                  'La válvula está cerrada y el puerto está abierto.',
                  'El resultado es nada.',
                  'El nuevo estado es el resultado de la prueba.',
                  'Es decir, el módulo es parecido al anterior.'):
            self.assertEqual(hits(s, 'passive'), [], s)

    def test_is_participle(self):
        for w in ('validado', 'leídas', 'impreso', 'dispuestos', 'satisfecha', 'inscritos', 'resuelto'):
            self.assertTrue(d.is_participle(w), w)
        for w in ('válido', 'rápido', 'adecuada', 'estado', 'lado', 'cada', 'sólidos'):
            self.assertFalse(d.is_participle(w), w)


class TestSeForms(unittest.TestCase):
    def test_listed(self):
        self.assertEqual(hits('Se validará la firma antes del envío.', 'se_form'), ['Se validará'])
        self.assertEqual(hits('Se recomienda reiniciar el servicio.', 'se_form'), ['Se recomienda'])
        self.assertEqual(hits('Se puede configurar el tiempo de espera.', 'se_form'),
                         ['Se puede configurar'])
        self.assertEqual(hits('Se ha actualizado el certificado.', 'se_form'), ['Se ha actualizado'])
        self.assertEqual(hits('Si falla, se le envía un aviso al operador.', 'se_form'), ['se le envía'])
        self.assertEqual(hits('Se llama a la función de cierre.', 'se_form'), ['Se llama'])

    def test_pronominal_not_listed(self):
        for s in ('El fichero se encuentra en la carpeta raíz.',
                  'Se trata de un error de red.',
                  'El cálculo se basa en la media diaria.',
                  'Este apartado se refiere a los pagos.',
                  'El lote se compone de diez órdenes.',
                  'El error se debe a un fallo de red.',
                  'Este proceso se denomina conciliación.',
                  'El sistema se comporta igual en ambos nodos.',
                  'El documento se divide en tres secciones.'):
            self.assertEqual(hits(s, 'se_form'), [], s)

    def test_obligation_with_se_is_listed(self):
        self.assertEqual(hits('Se debe validar la firma.', 'se_form'), ['Se debe validar'])


class TestGerunds(unittest.TestCase):
    def test_listed(self):
        self.assertEqual(hits('El servicio responde enviando un aviso.', 'gerund'), ['enviando'])
        self.assertEqual(hits('El agente se reinicia leyendo la configuración.', 'gerund'), ['leyendo'])
        self.assertEqual(hits('El nodo sigue activo, actualizándose cada hora.', 'gerund'), ['actualizándose'])
        self.assertEqual(hits('Copie el fichero, comprimiéndolo antes.', 'gerund'), ['comprimiéndolo'])

    def test_sentence_initial_gerund(self):
        self.assertEqual(hits('Haciendo la copia, el sistema bloquea la tabla.', 'gerund'), ['Haciendo'])
        self.assertEqual(hits('Usando la clave, el cliente se conecta.', 'gerund'), ['Usando'])
        self.assertEqual(hits('Reiniciándolo, el nodo vuelve al clúster.', 'gerund'), ['Reiniciándolo'])
        for s in ('Cuando el nodo falla, el balanceador lo retira.', 'Fernando revisa el registro.'):
            self.assertEqual(hits(s, 'gerund'), [], s)

    def test_periphrasis_with_a_gerund_is_a_status(self):
        for s, h in (('El nodo sigue ejecutando la tarea.', 'sigue ejecutando'),
                     ('La cola continúa creciendo.', 'continúa creciendo'),
                     ('El enlace lleva fallando dos días.', 'lleva fallando'),
                     ('La latencia va aumentando.', 'va aumentando')):
            self.assertEqual(hits(s, 'gerund'), [], s)
            self.assertEqual(hits(s, 'estar_gerund'), [h], s)
        self.assertEqual(hits('El nodo sigue activo, mostrando un aviso.', 'gerund'), ['mostrando'])

    def test_estar_gerund_apart(self):
        s = 'El servicio está procesando la cola.'
        self.assertEqual(hits(s, 'gerund'), [])
        self.assertEqual(hits(s, 'estar_gerund'), ['está procesando'])
        self.assertEqual(hits('El nodo estaba todavía sincronizando.', 'estar_gerund'),
                         ['estaba todavía sincronizando'])

    def test_not_listed(self):
        for s in ('Cuando el comando termina, el operando queda libre.',
                  'El sumando y el multiplicando son enteros.',
                  'El mando a distancia está apagado.',
                  'El registro no indica cuándo termina la copia.'):
            self.assertEqual(hits(s, 'gerund'), [], s)
            self.assertEqual(hits(s, 'estar_gerund'), [], s)


class TestForce(unittest.TestCase):
    def test_modal(self):
        self.assertEqual(hits('El cliente puede reintentar la conexión.', 'modal'), ['puede'])
        self.assertEqual(hits('El usuario no puede borrar el registro.', 'modal'), ['no puede'])
        self.assertEqual(hits('Podrá solicitarse una prórroga.', 'modal'), ['Podrá'])
        self.assertEqual(hits('Los nodos podrían fallar.', 'modal'), ['podrían'])

    def test_modal_not_listed(self):
        for s in ('El cliente PUEDE reintentar la conexión.', 'Puede que el nodo esté caído.',
                  'El servidor MAY close the session.'):
            self.assertEqual(hits(s, 'modal'), [], s)

    def test_deber(self):
        self.assertEqual(hits('El operador debe revisar el registro.', 'deber'), ['debe'])
        self.assertEqual(hits('El proveedor deberá entregar el informe.', 'deber'), ['deberá'])
        self.assertEqual(hits('El sistema DEBE cifrar los datos.', 'deber'), [])
        self.assertEqual(hits('El error se debe a un fallo.', 'deber'), [])

    def test_deber_de(self):
        self.assertEqual(hits('El proceso debe de tardar unos minutos.', 'deber_de'), ['debe de'])
        self.assertEqual(hits('Los nodos deben de estar caídos.', 'deber_de'), ['deben de'])
        self.assertEqual(hits('El proceso debe de tardar unos minutos.', 'deber'), [])
        self.assertEqual(hits('El proceso debe tardar diez minutos.', 'deber_de'), [])

    def test_obligation(self):
        self.assertEqual(hits('Hay que reiniciar el equipo.', 'obligation'), ['Hay que'])
        self.assertEqual(hits('No hay que borrar la copia.', 'obligation'), ['No hay que'])
        self.assertEqual(hits('El equipo decide si hay que cambiarlo.', 'obligation'), ['hay que'])
        self.assertEqual(hits('Se ha de firmar el parte.', 'obligation'), ['Se ha de'])
        self.assertEqual(hits('Se tiene que firmar el parte.', 'obligation'), ['Se tiene que'])
        # omitted subject at the start of the sentence
        self.assertEqual(hits('Tiene que firmar el parte.', 'obligation'), ['Tiene que'])
        self.assertEqual(hits('Ha de cumplirse el plazo.', 'obligation'), ['Ha de'])

    def test_obligation_not_listed(self):
        for s in ('Esto tiene que ver con la red.', 'El nodo ha enviado el lote.', 'Hay tres colas.',
                  'El técnico tiene que firmar el parte.', 'El plazo ha de cumplirse.',
                  'Las pruebas de integración tienen que haber terminado.'):
            self.assertEqual(hits(s, 'obligation'), [], s)


class TestWords(unittest.TestCase):
    def test_vague(self):
        self.assertEqual(hits('Varios nodos fallan a menudo, etc.', 'vague'), ['Varios', 'a menudo', 'etc'])
        self.assertEqual(hits('Reinicie el nodo según sea necesario.', 'vague'), ['según sea necesario'])
        self.assertEqual(hits('Avise tan pronto como termine.', 'vague'), [])

    def test_intensifier(self):
        self.assertEqual(hits('Es muy importante y claramente necesario, tal vez.', 'intensifier'),
                         ['muy', 'claramente', 'tal vez'])
        self.assertEqual(hits('El valor es 5 V.', 'intensifier'), [])

    def test_filler(self):
        self.assertEqual(hits('Cabe destacar que el hecho de que falle a nivel de red importa.', 'filler'),
                         ['Cabe destacar que', 'el hecho de que', 'a nivel de'])
        self.assertEqual(hits('El equipo lleva a cabo con cuidado su tarea.', 'filler'), ['lleva a cabo'])
        self.assertEqual(hits('El agente procede a reiniciar el nodo.', 'filler'), ['procede a'])

    def test_noun_for_verb(self):
        self.assertEqual(hits('El equipo realiza la validación del certificado.', 'noun_for_verb'),
                         ['realiza la validación'])
        self.assertEqual(hits('El técnico efectúa una nueva comprobación.', 'noun_for_verb'),
                         ['efectúa una nueva comprobación'])
        self.assertEqual(hits('El operador procede a la instalación del agente.', 'noun_for_verb'),
                         ['procede a la instalación'])
        self.assertEqual(hits('El auditor lleva a cabo una revisión.', 'noun_for_verb'),
                         ['lleva a cabo una revisión'])
        # covered by noun_for_verb, not counted twice as filler
        self.assertEqual(hits('El auditor lleva a cabo una revisión.', 'filler'), [])

    def test_noun_for_verb_not_listed(self):
        for s in ('Haga clic en Aceptar.', 'El servidor hace tres versiones que se cambió.',
                  'El técnico revisa la conexión.', 'Cada noche se hacen las copias de seguridad.'):
            self.assertEqual(hits(s, 'noun_for_verb'), [], s)


class TestReference(unittest.TestCase):
    def test_initial_pronoun(self):
        self.assertEqual(hits('Esto impide la conexión.', 'initial_pronoun'), ['Esto impide'])
        self.assertEqual(hits('Ello obliga a repetir la carga.', 'initial_pronoun'), ['Ello obliga'])
        self.assertEqual(hits('Este se reinicia cada noche.', 'initial_pronoun'), ['Este se'])
        self.assertEqual(hits('Esta falló dos veces.', 'initial_pronoun'), ['Esta falló'])
        self.assertEqual(hits('Dicho archivo contiene la clave.', 'initial_pronoun'), ['Dicho archivo'])
        self.assertEqual(hits('El mismo se reinicia cada noche.', 'initial_pronoun'), ['El mismo'])

    def test_initial_pronoun_not_listed(self):
        for s in ('Este servidor responde en 2 s.', 'Dicho esto, el sistema continúa.',
                  'El mismo servidor atiende ambas colas.', 'Estas tablas guardan los datos.'):
            self.assertEqual(hits(s, 'initial_pronoun'), [], s)

    def test_mismo_dicho(self):
        self.assertEqual(hits('El operador abre el panel y revisa el mismo.', 'mismo_dicho'), ['el mismo'])
        self.assertEqual(hits('Al mismo tiempo, dicha tabla cambia.', 'mismo_dicho'), ['dicha tabla'])
        self.assertEqual(hits('Se envía el citado informe.', 'mismo_dicho'), ['el citado'])

    def test_mismo_dicho_not_listed(self):
        for s in ('Al mismo tiempo, el nodo cambia.', 'Los dos nodos usan el mismo puerto.',
                  'Como se ha dicho, el nodo cambia.', 'Haga lo mismo en el nodo B.',
                  'El mismo se reinicia.'):
            self.assertEqual(hits(s, 'mismo_dicho'), [], s)

    def test_su_y_o(self):
        self.assertEqual(hits('Su clave y sus permisos caducan.', 'su'), ['Su', 'sus'])
        self.assertEqual(hits('Pulse el botón y/o la tecla.', 'y_o'), ['y/o'])
        self.assertEqual(hits('Pulse el botón o la tecla.', 'y_o'), [])


class TestChains(unittest.TestCase):
    def test_de_chain(self):
        s = 'La configuración del módulo de copia de seguridad de la base de datos del cliente cambia.'
        self.assertEqual(hits(s, 'de_chain'),
                         ['del módulo de copia de seguridad de la base de datos del cliente'])
        self.assertEqual(hits('La copia de la base de datos de prueba vence.', 'de_chain'), [])
        self.assertEqual(hits('El nombre de la tabla, de la vista y de la base de datos cambia.', 'de_chain'), [])

    def test_mente_chain(self):
        self.assertEqual(hits('El proceso se ejecuta automáticamente y periódicamente.', 'mente_chain'),
                         ['automáticamente y periódicamente'])
        self.assertEqual(hits('El proceso se ejecuta automáticamente cada noche en el nodo central.',
                              'mente_chain'), [])

    def test_y_clause_and_semicolon(self):
        s = 'El cliente envía la orden y el servicio valida la firma y el registro guarda y la cola avanza.'
        self.assertEqual(len(hits(s, 'y_clause')), 3)
        self.assertEqual(len(hits('Uno; dos; tres; cuatro.', 'semicolon')), 3)

    def test_connective(self):
        self.assertEqual(hits('Pero el cliente no responde porque la red cae, aunque el servidor sigue.',
                              'connective'), ['Pero', 'porque', 'aunque'])
        self.assertEqual(hits('Si bien el nodo responde, sin embargo tarda.', 'connective'),
                         ['Si bien', 'sin embargo'])

    def test_code_is_masked(self):
        self.assertEqual(hits('El valor de `es_validado` cambia.', 'passive'), [])


class TestCoherence(unittest.TestCase):
    def test_stem(self):
        self.assertEqual(d.stem('configuración'), d.stem('configurar'))
        self.assertEqual(d.stem('servidores'), d.stem('servidor'))

    def test_linked(self):
        self.assertTrue(d.linked('El servidor guarda los registros.', 'Los registros caducan a los 30 días.'))
        self.assertTrue(d.linked('El servidor guarda los registros.', 'Sin embargo, la cola sigue llena.'))
        self.assertTrue(d.linked('El servidor guarda los registros.', 'Esto ocupa espacio en disco.'))
        self.assertTrue(d.linked('El servidor guarda los registros.', 'La misma regla vale para la cola.'))
        self.assertFalse(d.linked('El servidor guarda los registros.', 'La factura mensual llega por correo.'))

    def test_forward_refs(self):
        doc = mdtext.analyze_text('# T\n\n## 1. Alcance\n\nLos datos de la sección 3 describen el formato. '
                                  'Más adelante se explica el cierre. La sección 1.2 no existe.\n\n'
                                  '## 3. Formato\n\nTexto.\n')
        found = [(r[3], r[6]) for r in d.forward_refs(doc)]
        self.assertIn(('sección 3', True), found)
        self.assertIn(('Más adelante', True), found)
        self.assertEqual(len(found), 2)

    def test_abbreviations(self):
        self.assertEqual(d.abbreviation_definitions('El sistema de gestión de cobros (SGC) agrupa los pagos.'),
                         {'SGC'})
        self.assertEqual(d.abbreviation_definitions('El SGC (sistema de gestión de cobros) agrupa los pagos.'),
                         {'SGC'})
        self.assertEqual(d.abbreviation_definitions(
            'Use una red privada virtual (VPN, por sus siglas en inglés) para el acceso.'), {'VPN'})
        doc = mdtext.analyze_text('El TPV envía los datos al SGC.\n\nEl sistema de gestión de cobros (SGC) '
                                  'agrupa los pagos.\n')
        self.assertEqual([a for a, _, _ in d.abbreviations_before_definition(doc)], ['SGC'])

    def test_terms_before_definition(self):
        doc = mdtext.analyze_text('La pasarela de cobro rechaza la orden.\n\n'
                                  'La pasarela de cobro es el componente que recibe las órdenes.\n\n'
                                  'El lote es el conjunto de órdenes de un día, denominado lote diario.\n')
        res = d.terms_before_definition(doc, ['pasarela de cobro', 'lote diario'])
        self.assertEqual([t for t, _, _ in res], ['pasarela de cobro'])


if __name__ == '__main__':
    unittest.main()
