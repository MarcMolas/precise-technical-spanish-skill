"""Word-level diagnostics shared by metrics.py and lint.py. Standard library
only; import it, do not run it.

Ported from Precise Technical English 1.0.0 (commit fda6338). The module API
(find, CATEGORIES, mask_code, tokens_with_offsets, is_participle, stem,
content_stems, linked, paragraphs, unlinked, cohesion, section_numbers,
forward_refs, abbreviation_definitions, abbreviations_before_definition,
terms_before_definition) is unchanged; the word lists and the patterns are
rebuilt for Spanish, and the categories of find() name Spanish forms.

Every detector is a pattern match on the plain text of one sentence (see
mdtext.py). It finds CANDIDATES for a second look. None of them parses
grammar (there is no part-of-speech tagger), so each one finds correct text
too and misses some real cases. The known kind of false hit is stated for
each one:

  passive          pasiva perifrástica: a form of «ser» (any tense or mood,
                   «sido», «siendo») + up to two adverbs + a participle
                   (-ado, -ido, -ído and their feminine and plural forms, or a
                   listed irregular participle and its compounds: «escrito»,
                   «descrito», «puesto», «dispuesto», «hecho», «satisfecho»...).
                   A form of «haber» just before «sido» is part of the match
                   («ha sido validado»). Adjectives with a written accent
                   («válido», «rápido») and a list of adjectives and nouns
                   («adecuado», «estado», «resultado») are skipped. Other
                   adjectives that end like participles («es conocido», «es
                   reducido») are found too. «estar» + participle is a state
                   and is never listed.
  se_form          pasiva refleja and impersonal «se»: «se» + optional clitics
                   + a third-person verb («se validará», «se recomienda», «se
                   ha validado», «se puede configurar»). Pronominal verbs
                   that hide no actor are skipped («se encuentra», «se trata
                   de», «se basa en», «se refiere a», «se compone de», «se
                   debe a», «se denomina»...). A reflexive verb with a stated
                   subject («el cliente se autentica») is found too.
  gerund           a word in -ando, -iendo, -yendo, also with clitics
                   («-ándose», «-iéndolo»), lowercase or capitalized at the
                   start of the sentence («Usando la clave, el cliente...»),
                   that does not follow «estar» or a verb of the periphrases
                   below. A list of nouns and other words that end like
                   gerunds is skipped («cuando», «comando», «operando»,
                   «sumando»...).
  estar_gerund     a form of «estar», «seguir», «continuar», «llevar», «ir»,
                   «venir», or «andar» + up to one adverb + a gerund (a
                   status in progress: «está procesando», «sigue
                   ejecutando»; counted apart from the other gerunds).
  modal            «puede», «pueden», «podrá», «podrán», «podría», «podrían»,
                   with a «no» just before as part of the match («no puede»),
                   lowercase or capitalized at the start of the sentence.
                   Uppercase requirement keywords («PUEDE», MAY) are not
                   counted. «puede que» (one reading, possibility) is skipped.
  deber            lowercase «debe», «deben», «deberá», «deberán», «debería»,
                   «deberían» (lint.py lists them only in a document that also
                   uses uppercase requirement keywords). «se debe a» (cause)
                   and «deber de» are not counted here.
  deber_de         a form of «deber» + «de» («debe de», «deben de», «debía
                   de»): two readings, probability and obligation.
  obligation       «hay que» and the impersonal «se ha de», «se tiene que»,
                   in every tense: an obligation with no actor. «tiene que»
                   and «ha de» are personal verbs with a subject and are
                   listed only at the start of a sentence («Tiene que firmar
                   el parte.»: omitted subject). «tiene que ver» is skipped.
  vague            words of degree, quantity, or time that hide a value
                   («varios», «pronto», «adecuado», «según sea necesario»,
                   «etc.»). «tan pronto como» is skipped.
  intensifier      words that add emphasis or doubt and no information («muy»,
                   «claramente», «básicamente», «quizás», «parece que»).
  filler           phrases that carry nothing («cabe destacar que», «el hecho
                   de que», «a nivel de», «en lo que respecta a», «con el fin
                   de», «llevar a cabo», «proceder a»). A «llevar a cabo» or a
                   «proceder a» that a noun_for_verb match covers is not
                   counted twice. «a nivel de» is right for a real level («a
                   nivel del suelo») and is found too.
  noun_for_verb    a light verb («realizar», «efectuar», «hacer», «dar»,
                   «tomar», «practicar», «llevar a cabo», «proceder a») + an
                   optional determiner and word + an action noun (-ción,
                   -sión, -miento, -aje, or a listed noun: «prueba»,
                   «análisis», «cambio», «uso», «referencia»...). «hacer clic»
                   is not listed, nor «hacer una copia» (no verb states it). A
                   noun that names a thing is found too («realiza la
                   función»).
  initial_pronoun  a sentence that starts with «Esto», «Ello», «Eso»,
                   «Aquello», a personal pronoun («Él», «Ella», «Ellos»,
                   «Ellas»), an accented demonstrative («Éste»); with «Este»,
                   «Esta», «Estos», «Estas», «Ese»... followed by a verb-like
                   word (a listed verb, a clitic, or a preterite or future
                   ending); with «Dicho», «Dicha» + a noun; or with «El
                   mismo», «La misma» used as a pronoun.
  connective       words that carry logic: «porque», «ya que», «aunque», «a
                   menos que», «salvo que», «por lo tanto», «sin embargo»,
                   «mientras que», «pero», «si», «cuando»... («como» is not
                   counted: it is too often a comparison).
  de               «de» and «del».
  su               «su» and «sus» (the owner can be any third person or
                   «usted»).
  mismo_dicho      «el mismo», «la misma»... used as a pronoun (followed by
                   punctuation, the end, or a function word: not «el mismo
                   valor»), «dicho», «dicha»... + a noun, «el citado» + a
                   word, «susodicho»; not at the start of the sentence (that
                   is initial_pronoun).
  y_o              «y/o».
  article          el, la, los, las, un, una, unos, unas («la», «las», «los»
                   as clitic pronouns are counted too).
  y_clause         «y» followed by a word that can start a clause (a
                   determiner, a pronoun, «se», «no», an auxiliary). «el
                   cliente y el servidor» is found too.
  mente            adverbs in -mente.
  mente_chain      two or more adverbs in -mente with at most three words
                   between them.
  de_chain         four or more «de»/«del» in a row, with at most three words
                   between two of them and no punctuation, conjunction, verb
                   of a short list, or other preposition between them. A fixed
                   term such as «base de datos» counts as a link.
  semicolon        semicolons.
No detector looks for the omitted subject: without a parser, every
heuristic tried lists most finite verbs of a text, which is noise.
"""

import re

from mdtext import TOKEN_RE, is_code


def _forms(*bases):
    """Each base ending in -o with its -a, -os, -as forms."""
    out = set()
    for b in bases:
        out.add(b)
        if b.endswith('o'):
            out.update((b[:-1] + 'a', b + 's', b[:-1] + 'as'))
    return out


SER = set('''
es son fue fueron será serán sería serían era eran sea sean fuera fueran fuese fuesen fuere fueren
ser sido siendo soy eres somos sois fui fuiste fuimos fuisteis seré serás seremos seréis serías
seríamos seríais éramos erais eras seas seamos seáis fueras fuéramos fuerais fueses fuésemos fueseis
'''.split())
HABER = set('''
ha han he has hemos habéis había habían habrá habrán habría habrían haya hayan hubiera hubieran
hubiese hubiesen haber habiendo hubo
'''.split())
ESTAR = set('''
estar estoy estás está estamos estáis están estaba estabas estábamos estaban estuvo estuvieron
estuve estará estarán estaría estarían esté estés estemos estén estuviera estuvieran estuviese
estuviesen estado estando
'''.split())
# Verbs of an aspect periphrasis with a gerund («sigue ejecutando», «lleva
# fallando», «va creciendo»): a status, like «estar» + gerund.
PERIPHRASIS = set('''
sigue siguen seguía seguían seguirá seguirán seguiría seguirían siga sigan siguió siguieron seguir
continúa continúan continuaba continuaban continuará continuarán continuaría continuarían continúe
continúen continuó continuaron continuar
lleva llevan llevaba llevaban llevará llevarán llevaría llevarían lleve lleven llevó llevaron
va van iba iban irá irán iría irían vaya vayan fue fueron
viene vienen venía venían vendrá vendrán vendría vendrían venga vengan vino vinieron
anda andan andaba andaban
'''.split())
PROGRESSIVE = ESTAR | PERIPHRASIS
ADVERBS = set('''
no ya también tampoco solo sólo siempre nunca jamás luego entonces después antes todavía aún
primero así bien mal más menos tan muy casi incluso además ahora aquí allí
'''.split())
# Participle-like words that are adjectives or nouns (masculine singular
# forms; feminine and plural forms are folded to them).
NOT_PARTICIPLE = set('''
adecuado inadecuado apropiado inapropiado privado delicado sagrado malvado demasiado complicado
avanzado pesado educado desgraciado ilimitado desmesurado acertado desacertado equivocado exagerado
cuidado estado lado grado resultado mercado abogado soldado teclado tejado prado candado legado
apartado significado nado cado dado
ruido sonido sentido partido latido vestido marido nido apellido fluido cupido bandido parecido
divertido aburrido atrevido
'''.split()) | {'nada', 'cada'}
IRREGULAR_PARTICIPLES = _forms(
    'abierto', 'cubierto', 'dicho', 'escrito', 'hecho', 'impreso', 'puesto', 'resuelto', 'roto',
    'visto', 'vuelto', 'muerto', 'frito', 'provisto', 'descrito', 'devuelto', 'previsto', 'dispuesto',
    'compuesto', 'expuesto', 'impuesto', 'propuesto', 'supuesto', 'satisfecho', 'inscrito',
    'suscrito', 'prescrito', 'transcrito', 'repuesto', 'pospuesto', 'interpuesto', 'antepuesto',
    'sobrepuesto', 'envuelto', 'revuelto', 'disuelto', 'absuelto', 'revisto', 'deshecho', 'rehecho',
    'predicho', 'contradicho', 'descubierto', 'encubierto', 'recubierto', 'reabierto',
    'entreabierto', 'reimpreso', 'reescrito', 'sobrescrito', 'electo')
PART_RE = re.compile(r'^[a-zñáéíóúü]+?(?:ad|id|íd)(?:o|a|os|as)$')

_CLITIC = r'(?:se|lo|la|los|las|le|les|nos|me|te|os)'
# a written accent on the gerund ending comes with clitics only ("-ándose")
GERUND_RE = re.compile(r'^[a-zñáéíóúü]+?(?:(?:ando|iendo|yendo)' + _CLITIC + r'*|(?:ándo|iéndo|yéndo)'
                       + _CLITIC + r'+)$')
NOT_GERUND = set('''
cuando cuándo mando comando operando sumando multiplicando educando graduando doctorando blando bando
contrabando nefando venerando demando fernando orlando rolando armando alejando hernando
entiendo atiendo extiendo tiendo defiendo enciendo desciendo asciendo remiendo
'''.split())

PODER = {'puede', 'pueden', 'podrá', 'podrán', 'podría', 'podrían'}
DEBER = {'debe', 'deben', 'deberá', 'deberán', 'debería', 'deberían'}
DEBER_DE = DEBER | {'debía', 'debían', 'debió', 'debieron'}
_TENER = r'(?:tiene|tienen|tenía|tenían|tendrá|tendrán|tendría|tendrían|tuvo|tuvieron|tenga|tengan)'
_HABER_DE = r'(?:ha|han|había|habían|habrá|habrán|haya|hayan)'
# «hay que» and the impersonal «se ha de», «se tiene que»: an obligation with
# no actor. «tiene que» and «ha de» are personal verbs: they are listed only
# at the start of a sentence (omitted subject), where the actor is not stated.
OBLIGATION_RE = re.compile(
    r'(?<![\w-])(?:no\s+)?(?:(?:hay|había|habrá|habría|hubo|haya|hubiera)\s+que'
    r'|se\s+(?:' + _TENER + r'\s+que(?!\s+ver\b)|' + _HABER_DE + r'\s+de))(?![\w-])', re.I)
OBLIGATION_INITIAL_RE = re.compile(
    r'^[\s(\[*"“«¿¡]*((?:no\s+)?(?:' + _TENER + r'\s+que(?!\s+ver\b)|' + _HABER_DE + r'\s+de))(?![\w-])',
    re.I)

VAGUE_WORDS = set('''
varios varias algunos algunas algún alguno alguna diversos diversas numerosos numerosas muchos muchas
mucho pocos pocas poco pronto próximamente recientemente eventualmente adecuado adecuada adecuados
adecuadas adecuadamente apropiado apropiada apropiados apropiadas apropiadamente suficiente
suficientes suficientemente significativo significativa significativos significativas
significativamente considerable considerables considerablemente sustancial sustanciales
sustancialmente razonable razonables razonablemente oportuno oportuna oportunos oportunas
oportunamente periódicamente regularmente frecuentemente ocasionalmente normalmente habitualmente
generalmente típicamente grande grandes gran pequeño pequeña pequeños pequeñas rápido rápida rápidos
rápidas rápidamente lento lenta lentos lentas lentamente óptimo óptima óptimos óptimas robusto
robusta robustos robustas etc
'''.split())
VAGUE_PHRASES = ['un número de', 'una serie de', 'gran cantidad de', 'un cierto número de',
                 'según sea necesario', 'según corresponda', 'según proceda', 'cuando sea necesario',
                 'si es necesario', 'si fuera necesario', 'en caso necesario', 'cuando proceda',
                 'en la medida de lo posible', 'siempre que sea posible', 'a su debido tiempo',
                 'y así sucesivamente', 'o similar', 'o similares', 'entre otros', 'entre otras',
                 'a la mayor brevedad', 'en breve', 'a menudo', 'a veces', 'de forma periódica',
                 'de manera periódica', 'de forma adecuada', 'de manera adecuada', 'de forma oportuna']
INTENSIFIER_WORDS = set('''
muy realmente extremadamente altamente sumamente verdaderamente absolutamente completamente
totalmente claramente obviamente evidentemente simplemente básicamente esencialmente prácticamente
virtualmente quizá quizás probablemente posiblemente aparentemente relativamente increíblemente
definitivamente ciertamente indudablemente literalmente sencillamente bastante parece parecen
'''.split())
INTENSIFIER_PHRASES = ['tal vez', 'tiende a', 'tienden a', 'de alguna manera', 'de algún modo',
                       'en cierto modo', 'en cierta medida', 'más o menos', 'por así decirlo',
                       'sin duda', 'sin lugar a dudas', 'a todas luces']
FILLER_PHRASES = ['cabe destacar que', 'cabe señalar que', 'cabe mencionar que', 'cabe resaltar que',
                  'cabe recordar que', 'es importante señalar que', 'es importante destacar que',
                  'es importante tener en cuenta que', 'es preciso señalar que', 'conviene señalar que',
                  'conviene destacar que', 'hay que tener en cuenta que', 'tenga en cuenta que',
                  'téngase en cuenta que', 'el hecho de que', 'debido al hecho de que', 'a nivel de',
                  'en lo que respecta a', 'en lo que se refiere a', 'en lo referente a',
                  'en lo relativo a', 'con respecto a', 'con relación a', 'en relación con',
                  'con el fin de', 'a fin de', 'con el objeto de', 'con el objetivo de',
                  'con la finalidad de', 'con el propósito de', 'en este momento',
                  'en el momento actual', 'en la actualidad', 'a día de hoy', 'hoy en día',
                  'de cara a', 'en base a', 'ni que decir tiene que', 'huelga decir que',
                  'por medio de']
FILLER_RE = re.compile(r'(?<![\w-])(?:llev(?:a|an|ar|ará|arán|aría|ó|aron|e|en|ando|ado|ada|ados|adas)'
                       r'\s+a\s+cabo|proced(?:e|en|er|erá|erán|ería|ió|ieron|a|an|iendo)\s+a(?:l)?)'
                       r'(?![\w-])', re.I)
LIGHT = (r'(?:realiz\w*|efectu\w*|efectú\w*|practic\w*|hac(?:e|en|er|ía|ían|iendo)|har(?:á|án|ía|ían)'
         r'|hizo|hicieron|hag(?:a|an)|hech[oa]s?|d(?:a|an|ar|ará|arán|aría|arían|io|ieron|é|en|ando)'
         r'|tom(?:a|an|ar|ará|arán|aría|ó|aron|e|en|ando|ado|ada)'
         r'|llev(?:a|an|ar|ará|arán|aría|ó|aron|e|en|ando|ado|ada|ados|adas)\s+a\s+cabo'
         r'|proced(?:e|en|er|erá|erán|ería|ió|ieron|a|an|iendo)(?=\s+al?\b)(?:\s+a(?=\s))?)')
DETERMINER = (r'(?:(?:al|el|la|los|las|un|una|unos|unas|su|sus|dicho|dicha|dichos|dichas|este|esta|'
              r'estos|estas|otro|otra|otros|otras|nuevo|nueva|nuevos|nuevas)\s+)?')
NUMBER_WORDS = r'(?:dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|varios|varias|\d+)'
ACTION_NOUNS = (r'(?:\w+(?:ción|ciones|sión|siones|miento|mientos|aje|ajes)|pruebas?|análisis|cambios?|'
                r'ajustes?|cálculos?|búsquedas?|consultas?|pagos?|reinicios?|envíos?|registros?|'
                r'control(?:es)?|uso|referencias?|aviso|avisos|respuestas?|lugar|estudios?|llamadas?|'
                r'solicitud(?:es)?|descargas?|cargas?|entregas?|lecturas?|medidas?|limpieza|mejoras?)')
NOUN_FOR_VERB_RE = re.compile(r'(?<![\w-])' + LIGHT + r'\s+' + DETERMINER
                              + r'(?:(?!' + NUMBER_WORDS + r'\b)\w+\s+)?' + ACTION_NOUNS + r'(?![\w-])',
                              re.I)

INITIAL_ALWAYS = {'esto', 'ello', 'eso', 'aquello', 'éste', 'ésta', 'éstos', 'éstas', 'ése', 'ésa',
                  'ésos', 'ésas', 'aquél', 'aquélla', 'aquéllos', 'aquéllas', 'él', 'ella', 'ellos',
                  'ellas'}
INITIAL_DEMONSTRATIVE = {'aquel', 'aquella', 'aquellas', 'aquellos', 'esa', 'esas', 'ese', 'esos',
                         'esta', 'estas', 'este', 'estos'}
VERBISH = set('''
es son era eran fue fueron será serán sería serían está están estaba estaban estará estarán ha han
había habían habrá habrán puede pueden podrá podrán debe deben deberá deberán debería deberían tiene
tienen tendrá tendrán permite permiten garantiza garantizan asegura aseguran requiere requieren
implica implican significa significan incluye incluyen contiene contienen hace hacen depende
dependen evita evitan impide impiden provoca provocan causa causan produce producen afecta afectan
indica indican muestra muestran describe describen define definen sigue siguen ocurre ocurren sucede
suceden funciona funcionan aplica aplican cubre cubren añade añaden elimina eliminan envía envían
devuelve devuelven usa usan utiliza utilizan necesita necesitan exige exigen reduce reducen aumenta
aumentan mejora mejoran se no también solo sólo ya siempre nunca lo la le les nos me
'''.split())
VERB_ENDINGS = ('ó', 'aron', 'ieron', 'ará', 'erá', 'irá', 'arán', 'erán', 'irán')
DICHO = {'dicho', 'dicha', 'dichos', 'dichas'}
DICHO_NOT_NEXT = {'esto', 'eso', 'de', 'que', 'lo', 'por', 'en', 'a', 'y', 'o', 'como', 'con',
                  'anteriormente', 'antes', 'arriba', 'así', 'sea'}
DICHO_NOT_BEFORE = HABER | SER | {'antes', 'arriba', 'así', 'como', 'el', 'he', 'la', 'las', 'lo',
                                  'los', 'mejor', 'un', 'una', 'ya'}
MISMO = {'mismo', 'misma', 'mismos', 'mismas'}
MISMO_BEFORE = {'el', 'la', 'los', 'las', 'del', 'al'}
MISMO_NEXT = {'de', 'del', 'y', 'e', 'o', 'u', 'en', 'con', 'a', 'al', 'para', 'por', 'se', 'no',
              'es', 'son', 'está', 'están', 'debe', 'deben', 'puede', 'pueden', 'tiene', 'tienen',
              'ha', 'han', 'sin', 'desde', 'hasta', 'cuando', 'si', 'lo', 'le', 'les', 'también',
              'ya', 'será', 'fue', 'contiene', 'incluye'}
NOT_MENTE = {'mente', 'demente', 'clemente', 'inclemente', 'vehemente'}
CONNECTIVES = ['a menos que', 'salvo que', 'excepto si', 'siempre que', 'de modo que',
               'de manera que', 'de forma que', 'para que', 'a fin de que', 'por lo tanto',
               'por tanto', 'por consiguiente', 'en consecuencia', 'sin embargo', 'no obstante',
               'mientras que', 'ya que', 'puesto que', 'dado que', 'debido a que', 'porque',
               'aunque', 'si bien', 'así que', 'por lo que', 'en caso de que', 'de lo contrario',
               'en cambio', 'pero', 'sino', 'mientras', 'si', 'cuando', 'pues']
CONNECTIVE_RE = re.compile(r'(?<![\w-])(?:' + '|'.join(c.replace(' ', r'\s+') for c in
                                                       sorted(CONNECTIVES, key=len, reverse=True))
                           + r')(?![\w-])', re.I)
CLAUSE_START = set('''
cada cuando debe deben después el él ella ellas ello ellos entonces es esa ese eso esta está están
estas este esto estos fue ha han hay la las le les lo los luego ningún ninguna ninguno no nuestra
nuestro puede pueden se si son su sus también tiene tienen todas todo todos un una unas unos usted
ustedes ya
'''.split())
DE_BREAK = set('''
que y e o u ni se no es son está están fue era será ha han pero si cuando porque como para por con
en a al sin desde hasta entre sobre tras hacia según durante mediante contra debe deben puede pueden
'''.split())
ARTICLES = {'el', 'la', 'los', 'las', 'un', 'una', 'unos', 'unas'}
SE_CLITICS = {'le', 'les', 'lo', 'la', 'los', 'las', 'me', 'te', 'nos', 'os'}
SE_VERB_END = ('a', 'e', 'n', 'ó', 'á', 'é')
SE_MODALS = PODER | DEBER | {'suele', 'suelen', 'necesita', 'necesitan'}
# Pronominal uses that hide no actor (matched at the «se»).
SE_PRONOMINAL_RE = re.compile(
    r'se\s+(?:'
    r'(?:encuentra|encuentran|encontraba|encontraban|encontrará|encontrarán|halla|hallan|sitúa|sitúan'
    r'|ubica|ubican)\b'
    r'|(?:trata|tratan|trataba|trataría)\s+de\b'
    r'|(?:basa|basan|basaba|basará)\s+en\b'
    r'|(?:refiere|refieren|refería)\s+al?\b'
    r'|(?:compone|componen|componía)\s+de\b'
    r'|(?:debe|deben|debía|debió|debieron)\s+al?\b'
    r'|(?:denomina|denominan|llama|llaman|conoce|conocen)\b(?!\s+al?\b)'
    r'|(?:produce|producen|producía|produjo|produjeron)\b'
    r'|(?:convierte|convierten|convirtió|vuelve|vuelven|volvió|queda|quedan|quedó)\b'
    r'|(?:comporta|comportan|parece|parecen|asemeja|asemejan)\b'
    r'|(?:caracteriza|caracterizan)\s+por\b'
    r'|(?:divide|dividen)\s+en\b'
    r'|(?:corresponde|corresponden)\s+con\b'
    r'|(?:dedica|dedican|limita|limitan)\s+a\b'
    r'|(?:extiende|extienden)\s+(?:desde|hasta|a|por)\b'
    r')', re.I)


def mask_code(text):
    """Same text with code tokens replaced by filler of the same length."""
    return re.sub(r'`[^`\s]*`', lambda m: '␀' * len(m.group()), text)


def tokens_with_offsets(text):
    return [(m.start(), m.end(), m.group()) for m in TOKEN_RE.finditer(text)]


def _not_participle(w):
    if w in NOT_PARTICIPLE:
        return True
    b = w[:-1] if w.endswith(('os', 'as')) else w
    if b.endswith('a'):
        b = b[:-1] + 'o'
    return b in NOT_PARTICIPLE


def is_participle(w):
    w = w.lower()
    if w in IRREGULAR_PARTICIPLES:
        return True
    m = PART_RE.match(w)
    if not m or _not_participle(w):
        return False
    stem_part = re.sub(r'(?:ad|id|íd)(?:o|a|os|as)$', '', w)
    # a written accent before the ending marks an adjective ("válido", "rápido")
    return not re.search(r'[áéíóú]', stem_part)


def is_gerund(w):
    w = w.lower()
    return bool(GERUND_RE.match(w)) and w not in NOT_GERUND


def _phrases(text, phrases, cat, hits):
    low = text.lower()
    for p in phrases:
        for m in re.finditer(r'(?<![\w-])' + re.escape(p).replace(r'\ ', r'\s+') + r'(?![\w-])', low):
            hits[cat].append((m.start(), m.end(), text[m.start():m.end()]))


def _is_lower_word(w):
    return w[:1].islower()


def _cap_or_lower(w, i):
    """Lowercase, or capitalized at the start of the sentence (not all caps)."""
    return w.islower() or (i == 0 and w[:1].isupper() and w[1:].islower())


CATEGORIES = ['semicolon', 'passive', 'se_form', 'gerund', 'estar_gerund', 'modal', 'deber',
              'deber_de', 'obligation', 'vague', 'intensifier', 'filler', 'noun_for_verb',
              'initial_pronoun', 'connective', 'de', 'su', 'mismo_dicho', 'y_o', 'article',
              'y_clause', 'mente', 'mente_chain', 'de_chain']


def _punct_between(masked, a, b):
    return bool(re.search(r'[,;:()\[\]«»"“”.!?¿¡]', masked[a:b]))


def _initial(text, toks, low, hits):
    """Sentence-initial pronoun with an open antecedent."""
    lead = re.match(r'^[\s(\[*"“«¿¡]*', text)
    if not toks or toks[0][0] != lead.end():
        return
    w0, l0 = toks[0][2], low[0]
    if not w0[:1].isupper() or w0.isupper() and len(w0) > 1:
        return
    l1 = low[1] if len(toks) > 1 else ''
    w1 = toks[1][2] if len(toks) > 1 else ''
    end1 = toks[1][1] if len(toks) > 1 else toks[0][1]
    hit = False
    if l0 in INITIAL_ALWAYS:
        hit = True
    elif l0 in INITIAL_DEMONSTRATIVE and w1 and _is_lower_word(w1):
        hit = l1 in VERBISH or (len(l1) > 2 and l1.endswith(VERB_ENDINGS))
    elif l0 in DICHO and w1 and _is_lower_word(w1):
        hit = l1 not in DICHO_NOT_NEXT
    elif l0 in ('el', 'la', 'los', 'las') and l1 in MISMO:
        nxt = low[2] if len(toks) > 2 else ''
        hit = not nxt or nxt in MISMO_NEXT or _punct_between(text, toks[1][1], toks[2][0])
    if hit:
        e = end1 if len(toks) > 1 and not _punct_between(text, toks[0][1], toks[1][0]) else toks[0][1]
        hits['initial_pronoun'].append((toks[0][0], e, text[toks[0][0]:e]))


def find(text):
    """dict category -> list of (start, end, matched text) for one sentence."""
    hits = {c: [] for c in CATEGORIES}
    masked = mask_code(text)
    for m in re.finditer(';', masked):
        hits['semicolon'].append((m.start(), m.end(), ';'))
    toks = [t for t in tokens_with_offsets(masked) if '␀' not in t[2]]
    low = [t[2].lower() for t in toks]
    n = len(toks)

    def nxt_ok(j):
        """True when toks[j] follows toks[j - 1] with no punctuation between."""
        return j < n and not _punct_between(masked, toks[j - 1][1], toks[j][0])

    mente_idx, de_idx = [], []
    for i, (a, b, w) in enumerate(toks):
        lw = low[i]
        # pasiva perifrástica
        if lw in SER:
            j, skipped = i + 1, 0
            while nxt_ok(j) and skipped <= 2:
                if is_participle(low[j]):
                    a0 = toks[i - 1][0] if lw == 'sido' and i > 0 and low[i - 1] in HABER else a
                    hits['passive'].append((a0, toks[j][1], text[a0:toks[j][1]]))
                    break
                if low[j] in ADVERBS or (low[j].endswith('mente') and len(low[j]) > 6):
                    j += 1
                    skipped += 1
                    continue
                break
        # «se» forms
        if lw == 'se' and w in ('se', 'Se') and not SE_PRONOMINAL_RE.match(masked[a:].lower()):
            j = i + 1
            while nxt_ok(j) and low[j] in SE_CLITICS:
                j += 1
            if nxt_ok(j) and toks[j][2].islower() and low[j].endswith(SE_VERB_END) and low[j] != 'que':
                e = toks[j][1]
                if (low[j] in HABER and nxt_ok(j + 1) and is_participle(low[j + 1])) or \
                        (low[j] in SE_MODALS and nxt_ok(j + 1) and re.search(r'(?:ar|er|ir|ír)$', low[j + 1])):
                    e = toks[j + 1][1]
                hits['se_form'].append((a, e, text[a:e]))
        # gerunds
        if is_gerund(lw) and _cap_or_lower(w, i):
            k = i - 1
            if k >= 0 and (low[k] in ADVERBS or low[k].endswith('mente')) and k - 1 >= 0 and \
                    low[k - 1] in PROGRESSIVE:
                k -= 1
            if k >= 0 and low[k] in PROGRESSIVE and not _punct_between(masked, toks[k][1], a):
                hits['estar_gerund'].append((toks[k][0], b, text[toks[k][0]:b]))
            else:
                hits['gerund'].append((a, b, w))
        # force words
        if lw in PODER and _cap_or_lower(w, i):
            if not (i + 1 < n and low[i + 1] == 'que' and lw in ('puede', 'pueden')):
                a0 = toks[i - 1][0] if i > 0 and low[i - 1] == 'no' and toks[i - 1][2] in ('no', 'No') else a
                hits['modal'].append((a0, b, text[a0:b]))
        if lw in DEBER_DE and _cap_or_lower(w, i):
            if i + 1 < n and low[i + 1] == 'de' and nxt_ok(i + 1):
                hits['deber_de'].append((a, toks[i + 1][1], text[a:toks[i + 1][1]]))
            elif lw in DEBER and not (i > 0 and low[i - 1] == 'se' and i + 1 < n and low[i + 1] in ('a', 'al')):
                hits['deber'].append((a, b, w))
        if lw in VAGUE_WORDS and not (lw == 'pronto' and i > 0 and low[i - 1] == 'tan'):
            hits['vague'].append((a, b, w))
        if lw in INTENSIFIER_WORDS:
            hits['intensifier'].append((a, b, w))
        if lw in ('de', 'del'):
            hits['de'].append((a, b, w))
            de_idx.append(i)
        if lw in ('su', 'sus'):
            hits['su'].append((a, b, w))
        if lw in ARTICLES:
            hits['article'].append((a, b, w))
        if lw == 'y' and i + 1 < n and low[i + 1] in CLAUSE_START:
            hits['y_clause'].append((a, b, w))
        if lw.endswith('mente') and len(lw) > 6 and lw not in NOT_MENTE:
            hits['mente'].append((a, b, w))
            mente_idx.append(i)
        # «el mismo», «dicho» + noun, «el citado» (not at the start: see initial_pronoun)
        if i > 0:
            if lw in MISMO and low[i - 1] in MISMO_BEFORE and not _punct_between(masked, toks[i - 1][1], a):
                if i + 1 >= n or low[i + 1] in MISMO_NEXT or _punct_between(masked, b, toks[i + 1][0]):
                    if i - 1 > 0:
                        hits['mismo_dicho'].append((toks[i - 1][0], b, text[toks[i - 1][0]:b]))
            elif lw in DICHO and low[i - 1] not in DICHO_NOT_BEFORE and i + 1 < n and nxt_ok(i + 1) \
                    and toks[i + 1][2].islower() and low[i + 1] not in DICHO_NOT_NEXT:
                hits['mismo_dicho'].append((a, toks[i + 1][1], text[a:toks[i + 1][1]]))
            elif lw in ('citado', 'citada', 'citados', 'citadas') and low[i - 1] in MISMO_BEFORE \
                    and i + 1 < n and low[i + 1] != 'por':
                hits['mismo_dicho'].append((toks[i - 1][0], b, text[toks[i - 1][0]:b]))
        if lw in ('susodicho', 'susodicha', 'susodichos', 'susodichas'):
            hits['mismo_dicho'].append((a, b, w))
    # chains of adverbs in -mente
    run = []
    for i in mente_idx + [None]:
        if i is not None and run and i - run[-1] <= 4:
            run.append(i)
            continue
        if len(run) >= 2:
            hits['mente_chain'].append((toks[run[0]][0], toks[run[-1]][1],
                                        text[toks[run[0]][0]:toks[run[-1]][1]]))
        run = [i] if i is not None else []
    # chains of «de» complements
    run = []
    for i in de_idx + [None]:
        if i is not None and run:
            gap = range(run[-1] + 1, i)
            if len(gap) <= 3 and not any(low[g] in DE_BREAK for g in gap) \
                    and not _punct_between(masked, toks[run[-1]][1], toks[i][0]):
                run.append(i)
                continue
        if len(run) >= 4:
            e = toks[run[-1] + 1][1] if run[-1] + 1 < n else toks[run[-1]][1]
            hits['de_chain'].append((toks[run[0]][0], e, text[toks[run[0]][0]:e]))
        run = [i] if i is not None else []
    for m in re.finditer(r'(?<![\w/])y\s*/\s*o(?![\w/])', masked, re.I):
        hits['y_o'].append((m.start(), m.end(), text[m.start():m.end()]))
    for m in OBLIGATION_RE.finditer(masked):
        hits['obligation'].append((m.start(), m.end(), text[m.start():m.end()]))
    m = OBLIGATION_INITIAL_RE.match(masked)
    if m and m.group(1)[:1].isupper():
        hits['obligation'].append((m.start(1), m.end(1), text[m.start(1):m.end(1)]))
    _phrases(masked, VAGUE_PHRASES, 'vague', hits)
    _phrases(masked, INTENSIFIER_PHRASES, 'intensifier', hits)
    for m in NOUN_FOR_VERB_RE.finditer(masked):
        hits['noun_for_verb'].append((m.start(), m.end(), text[m.start():m.end()]))
    fill = {c: [] for c in ('filler',)}
    _phrases(masked, FILLER_PHRASES, 'filler', fill)
    for m in FILLER_RE.finditer(masked):
        fill['filler'].append((m.start(), m.end(), text[m.start():m.end()]))
    for x in fill['filler']:
        if not any(x[0] < y[1] and y[0] < x[1] for y in hits['noun_for_verb']):
            hits['filler'].append(x)
    for m in CONNECTIVE_RE.finditer(masked):
        hits['connective'].append((m.start(), m.end(), text[m.start():m.end()]))
    _initial(text, toks, low, hits)
    for c in hits:
        hits[c].sort()
    return hits


# ---------------------------------------------------------------------------
# Coherence above the sentence (candidates)
# ---------------------------------------------------------------------------

LINK_STOP = set('''
para como esta estas este esto estos pero cuando donde sobre entre desde hasta también solo sólo cada
todo toda todos todas otro otra otros otras puede pueden podrá podrán debe deben deberá debería tiene
tienen sido siendo está están estar hace hacen porque aunque mientras según durante contra hacia ante
bajo tras mediante cual cuales cuyo cuya quien quienes misma mismo mismos mismas dicho dicha dichos
dichas menos ningún ninguna alguno alguna algunos algunas varios varias ello esos esas aquel aquella
después antes luego entonces así además sino embargo tanto tanta tantos tantas había habrá sería será
serán fueron eran sean hayan haya nuestro nuestra ellos ellas nosotros usted ustedes aquí allí ahora
siempre nunca primero primera segundo segunda hecho caso cosa forma manera modo parte vez veces muy
más tipo donde cómo qué cuál cuando dónde también ambos ambas sobre través
'''.split())
LINK_START = {'ahí', 'allí', 'ambas', 'ambos', 'aquel', 'aquella', 'aquellas', 'aquello',
              'aquellos', 'aquí', 'cada', 'dicha', 'dichas', 'dicho', 'dichos', 'él', 'ella',
              'ellas', 'ello', 'ellos', 'esa', 'esas', 'ese', 'eso', 'esos', 'esta', 'ésta',
              'estas', 'este', 'éste', 'esto', 'estos', 'le', 'les', 'lo', 'otra', 'otro', 'su',
              'sus', 'tal', 'tales'}
LINK_SECOND = {'mismo', 'misma', 'mismos', 'mismas', 'último', 'última', 'últimos', 'últimas',
               'anterior', 'anteriores', 'citado', 'citada', 'primero', 'primera', 'segundo', 'segunda'}
CONNECT_RE = re.compile(
    r'^(?:\W*\w+\W+){0,4}?\W*(?:sin embargo|no obstante|por lo tanto|por tanto|por consiguiente|'
    r'por ello|por eso|por esta razón|por este motivo|por ese motivo|en consecuencia|así pues|así que|'
    r'así|de este modo|de esta forma|de esta manera|de ahí que|porque|pero|sino|también|tampoco|además|'
    r'asimismo|igualmente|del mismo modo|de igual modo|luego|entonces|en cambio|en su lugar|'
    r'por el contrario|al contrario|de lo contrario|aun así|todavía|aún|primero|segundo|tercero|'
    r'finalmente|por último|después|antes|a continuación|mientras que|mientras|aunque|si|cuando|'
    r'salvo que|a menos que|ya que|puesto que|dado que|por ejemplo|es decir|o sea|en particular|'
    r'en concreto|en este caso|en ese caso|en tal caso|en ambos casos|por otra parte|por otro lado|'
    r'de hecho|en efecto|por su parte|en resumen|como resultado|para ello|con ello|pues|'
    r'en primer lugar|en segundo lugar|en último lugar)\b', re.I)
_FOLD = str.maketrans('áéíóúüàèìòù', 'aeiouuaeiou')
SUFFIXES = ('aciones', 'amientos', 'imientos', 'amiento', 'imiento', 'idades', 'mente', 'acion',
            'ciones', 'idad', 'iones', 'ando', 'iendo', 'ados', 'adas', 'idos', 'idas', 'cion', 'sion',
            'ado', 'ada', 'ido', 'ida', 'ion', 'ores', 'ar', 'er', 'ir', 'es', 'as', 'os', 'or', 'a',
            'o', 'e', 's')


def stem(w):
    w = w.lower().translate(_FOLD)
    for suf in SUFFIXES:
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            w = w[:-len(suf)]
            break
    return w[:5]


def content_stems(text):
    out = set()
    for t in TOKEN_RE.findall(text):
        if is_code(t):
            out.add(t.lower())
            continue
        for part in re.split(r'[-–]', t):
            if len(part) >= 4 and part.isalpha() and part.lower() not in LINK_STOP:
                out.add(stem(part))
    return out


def linked(prev, cur):
    """True when cur shares a content word (stem) with prev, starts with a
    pronoun or a demonstrative, or has a connecting word near its start."""
    first = re.findall(r"[^\W\d_]+", cur[:40].lower())
    if first and first[0] in LINK_START or (len(first) > 1 and first[0] in ('el', 'la', 'los', 'las')
                                             and first[1] in LINK_SECOND):
        return True
    if CONNECT_RE.match(cur):
        return True
    return bool(content_stems(prev) & content_stems(cur))


def paragraphs(doc):
    """{para_id: [Sentence]} for paragraph and quote units, fragments excluded."""
    out = {}
    for s in doc.sentences:
        if s.para_id >= 0 and not s.fragment:
            out.setdefault(s.para_id, []).append(s)
    return out


def unlinked(doc, min_sentences=3):
    """[(sentence, previous sentence)] in paragraphs of min_sentences or more."""
    res = []
    for ss in paragraphs(doc).values():
        if len(ss) < min_sentences:
            continue
        for prev, cur in zip(ss, ss[1:]):
            if not linked(prev.text, cur.text):
                res.append((cur, prev))
    return res


def cohesion(doc):
    """(linked, total) over the non-first sentences of paragraphs of 2+ sentences."""
    n = k = 0
    for ss in paragraphs(doc).values():
        for prev, cur in zip(ss, ss[1:]):
            n += 1
            k += linked(prev.text, cur.text)
    return k, n


HEAD_NUM_RE = re.compile(r'^\s*(?:§\s*)?(\d+(?:\.\d+)*)[.)]?\s')
REF_RE = re.compile(r'(?<![\w.-])(?:[Ss]ecci(?:ón|ones)|[Aa]partados?|[Ss]ubapartados?|§)\s?(\d+(?:\.\d+)*)')
LATER_RE = re.compile(r'(?<![\w-])(?:más\s+adelante|más\s+abajo|(?:véase|vea|ver)\s+abajo|'
                      r'en\s+(?:una|la)\s+(?:sección|secciones)\s+(?:posterior|posteriores|siguiente)|'
                      r'en\s+(?:un|el)\s+(?:apartado|capítulo)\s+(?:posterior|siguiente)|'
                      r'en\s+(?:secciones|apartados|capítulos)\s+posteriores)(?![\w-])', re.I)
POINTER_RE = re.compile(r'(?<![\w-])(?:describen?|descrit[oa]s?|detallan?|detallad[oa]s?|definen?|'
                        r'definid[oa]s?|explican?|explicad[oa]s?|véase|vea|ver|consulte|consultar|'
                        r'recogen?|recogid[oa]s?|tratan?|tratad[oa]s?|muestran?|enumeran?|indican?|'
                        r'figuran?)(?![\w-])', re.I)
DOC_BEFORE_RE = re.compile(r'(?:[A-Za-z]+-?\d+[\w.-]*|\S+\.md|`[^`]*`)\s*$')


def section_numbers(doc):
    """{section index: tuple of ints or None} from numbered headings."""
    nums, cur = {0: None}, None
    for b in doc.blocks:
        if b.kind == 'heading':
            m = HEAD_NUM_RE.match(b.text + ' ')
            if m:
                cur = tuple(int(x) for x in m.group(1).split('.'))
            nums[b.section] = cur
    return nums


def forward_refs(doc):
    """[(sentence, start, end, text, current, target, pointer)]: references to a
    later section of the same document."""
    nums = section_numbers(doc)
    res = []
    for s in doc.sentences:
        cur = nums.get(s.section)
        masked = mask_code(s.text)
        pointer = bool(POINTER_RE.search(masked))
        for m in REF_RE.finditer(masked):
            head = masked[:m.start()]
            clause = re.split(r'[;(\[]', head)[-1]
            if DOC_BEFORE_RE.search(head) or re.search(r'\b[A-Z][A-Za-z]*-\d+\b|\.md\b', clause):
                continue      # a section of another document
            tgt = tuple(int(x) for x in m.group(1).split('.'))
            if cur is not None and tgt > cur and tgt[:len(cur)] != cur[:len(tgt)]:
                res.append((s, m.start(), m.end(), m.group(), cur, tgt, pointer))
        for m in LATER_RE.finditer(masked):
            res.append((s, m.start(), m.end(), m.group(), cur, None, pointer))
    return res


ABBR_RE = re.compile(r'(?<![\w`-])([A-Z][A-Z0-9]{1,5})s?(?![\w`-])')
RFC_KEYWORDS = {'MUST', 'SHALL', 'SHOULD', 'MAY', 'NOT', 'REQUIRED', 'RECOMMENDED', 'OPTIONAL',
                'DEBE', 'DEBEN', 'PUEDE', 'PUEDEN', 'NO', 'NOTA', 'AVISO'}
_LONG = r'[^\W\d_][\w-]*(?:\s+[\w-]+){1,7}'


def abbreviation_definitions(text):
    """Abbreviations that this sentence defines (expands)."""
    out = set()
    for m in re.finditer(r'(\w[\w-]*(?:\s+[\w-]+){1,7})\s*\(\s*([A-Z][A-Z0-9]{1,5})s?\s*(?:\)|[,;])', text):
        out.add(m.group(2))
    for m in re.finditer(r'\b([A-Z][A-Z0-9]{1,5})s?\s*\(\s*(' + _LONG + r')\s*\)', text):
        out.add(m.group(1))
    for m in re.finditer(r'\b([A-Z][A-Z0-9]{1,5}),\s+(?:el|la|los|las|un|una)\s+[^,]{3,60},', text):
        out.add(m.group(1))
    return out


def abbreviations_before_definition(doc):
    """[(abbr, first-use sentence, defining sentence)] when the expansion comes later."""
    first, defined = {}, {}
    for i, s in enumerate(doc.sentences):
        masked = mask_code(s.text)
        for d in abbreviation_definitions(masked):
            defined.setdefault(d, (i, s))
        for m in ABBR_RE.finditer(masked):
            a = m.group(1)
            if a in RFC_KEYWORDS or not re.search(r'[A-Z]{2}', a):
                continue
            first.setdefault(a, (i, s))
    return [(a, first[a][1], defined[a][1]) for a in sorted(first)
            if a in defined and defined[a][0] > first[a][0]]


def terms_before_definition(doc, terms):
    """[(term, first-use sentence, defining sentence)] for glossary terms whose
    defining sentence comes after their first use."""
    res = []
    for term in terms:
        t = r'\s+'.join(re.escape(w) for w in term.split())
        use = re.compile(r'(?<![\w-])' + t + r'(?![\w-])', re.I)
        dfn = re.compile(r'^\W*(?:(?:el|la|los|las|un|una)\s+)?' + t
                         + r'\s+(?:es|son|significa|significan|designa|designan|denota|denotan|'
                           r'se\s+denomina|se\s+denominan|se\s+llama|se\s+llaman|se\s+define\s+como|'
                           r'hace\s+referencia\s+a|se\s+refiere\s+a)(?![\w-])'
                           r'|(?<![\w-])(?:denominad[oa]s?|llamad[oa]s?|conocid[oa]s?\s+como|'
                           r'se\s+denomina|se\s+llama)\s+(?:(?:el|la|los|las|un|una)\s+)?["“«*]?' + t
                         + r'(?![\w-])', re.I)
        first = dpos = None
        for i, s in enumerate(doc.sentences):
            if first is None and use.search(s.text):
                first = (i, s)
            if dpos is None and dfn.search(s.text):
                dpos = (i, s)
            if first is not None and dpos is not None:
                break
        if first and dpos and dpos[0] > first[0]:
            res.append((term, first[1], dpos[1]))
    return res
