#!/usr/bin/env python3
"""List places in a Markdown file that deserve a second look.

Ported from Precise Technical English 1.0.0 (commit fda6338): same command
line, same output format, Spanish categories.

Usage:
  python3 lint.py FILE.md [--glossary PATH] [--known PATH] [--long N] [--max N]

Every item is a CANDIDATE. None of these is an error by itself: the script
matches patterns and does not read meaning. It proves nothing about the
precision of the text, and it misses problems that no pattern shows (a
wrong term, a lost condition, an invented actor). Code blocks, inline code,
and headings are never checked. The detectors are described in
diagnostics.py, with the kind of false hit that each one gives.

Categories, in the order printed:
  long-sentence      over N words (default 40; --long N). The default is
                     provisional, not calibrated on a Spanish corpus.
  chain              a sentence with three or more semicolons, or with three
                     or more «y» that start a new clause (four clauses)
  staccato           five or more consecutive sentences under 10 words in one
                     paragraph, list item, or table cell
  initial-pronoun    a sentence that starts with «Esto», «Ello», «Eso»,
                     «Aquello», «Este»/«Esta»... + a verb, «Dicho»/«Dicha» +
                     a noun, or «El mismo»/«La misma» used as a pronoun
  ambiguous-modal    «puede», «pueden», «podrá», «podrán», «podría»,
                     «podrían», «no puede» (uppercase keywords are exempt);
                     in a document that also uses uppercase requirement
                     keywords (MUST, SHOULD, MAY, «DEBE», «PUEDE»,
                     «OBLIGATORIO»...), also lowercase «debe», «deberá»,
                     «debería» and their plurals
  deber-de           «debe de», «deben de», «debía de»... (probability or
                     obligation)
  obligation-without-actor
                     «hay que» and the impersonal «se ha de», «se tiene
                     que», in every tense; «tiene que» and «ha de» only at
                     the start of a sentence (omitted subject: «Tiene que
                     firmar el parte.»), not after a stated subject
  gerund             gerunds (-ando, -iendo, -yendo, with or without
                     clitics), lowercase or at the start of a sentence,
                     that do not follow «estar» or another verb of a
                     periphrasis («seguir», «continuar», «llevar», «ir»,
                     «venir», «andar»): check the relation the gerund
                     states (cause, manner, time, consequence)
  vague              «varios», «algunos», «pronto», «adecuado»,
                     «suficiente», «etc.», «según sea necesario», and the like
  intensifier-hedge  «muy», «claramente», «simplemente», «quizás», «parece
                     que», and the like
  filler             «cabe destacar que», «el hecho de que», «a nivel de»,
                     «en lo que respecta a», «con el fin de», «llevar a cabo»,
                     «proceder a», and the like
  noun-for-verb      «realizar la validación», «efectuar una comprobación»,
                     «llevar a cabo la instalación», «dar respuesta», and the
                     like
  mismo-dicho        «el mismo», «la misma» used as a pronoun, «dicho» or
                     «dicha» + a noun, «el citado» (not at the start of a
                     sentence: see initial-pronoun)
  y-o                «y/o»
  de-chain           four or more «de» complements in a row
  mente-chain        two or more adverbs in -mente close together
  opening-mark       a «?» or «!» with no opening «¿» or «¡» before it in
                     the sentence
  acronym            an all-capitals token of 2 to 6 letters whose first
                     occurrence has no expansion in parentheses just before
                     or after it; standard identifiers that technical
                     readers know (HTTP, TLS, JSON, API, UTC, DNI, IVA,
                     RGPD, UE, ...), a token that is part of a name of the
                     glossary or of --known, and a token with a parenthesized
                     or quoted expansion within 12 words are skipped. A
                     candidate for a term question, not an error.
  acronym-plural     an acronym with a plural "s" («APIs», «URLs»): a
                     house-rule question (one convention for the document
                     set), not an error
  used-before-defined
                     an abbreviation whose expansion ("forma larga (SIGLA)",
                     "SIGLA (forma larga)", "SIGLA, la forma larga,") comes
                     later in the file than its first use; with --glossary, a
                     glossary term used before the sentence that defines it
                     ("X es", "X significa", "X se denomina", "denominado X")
  forward-reference  a reference to a later section of the same document
                     («sección 6» under section 4, «más adelante», «más
                     abajo», «en una sección posterior»); all are listed,
                     marked "pointer" when the sentence says that it points
                     («describe», «véase», «consulte») and "unmarked"
                     otherwise. The script cannot tell whether a sentence
                     needs the later content: that is for the reader.
  unlinked-sentence  in a paragraph of three or more sentences, a sentence
                     (not the first) that shares no content word (by stem)
                     with the sentence before it, does not start with a
                     pronoun or a demonstrative, and has no connecting word
                     near its start
  mixed-convention   one document with two conventions: both decimal signs
                     (comma and point); a number whose format cannot be
                     decided («1.234»: digit grouping or decimal point);
                     both forms of a doublet («sólo»/«solo»,
                     «período»/«periodo», «vídeo»/«video»...); two words of a
                     regional pair («ordenador»/«computadora»,
                     «archivo»/«fichero», «móvil»/«celular»...). A number
                     after «versión», «apartado», «sección», «§», «ver», an
                     uppercase code, or alone in parentheses, a number with
                     a point after a capitalized product name («Python
                     3.11»), and a time before «h» («14.30 h») are skipped;
                     in a document whose decimals all use one sign, a
                     number that could be grouped with the other sign
                     («2.500» with decimal commas) is read as a digit group
                     and not listed; a section number with no such word
                     before it (a table column of rule numbers) reads as a
                     decimal number.
  term-variant       with --glossary: a name from the not-to-use column of
                     the glossary table
  passive            pasiva perifrástica candidates, for information only (a
                     passive is correct when the actor is unknown or
                     irrelevant)
  se-passive         «se» forms (pasiva refleja and impersonal «se»), for
                     information only (correct when the actor is unknown,
                     irrelevant, or everyone)
  estar-gerund       «estar» + gerund, and «seguir», «continuar», «llevar»,
                     «ir», «venir», «andar» + gerund («sigue ejecutando»),
                     for information only (exact for a status in progress)
--glossary PATH: a Markdown table with a term column ("Term", "Name",
"Names to use", «Término», «Nombre», «Nombres que se usan»...; several names
in one cell separated by ";") and a not-to-use column ("Do not use",
"Never", "Names not to use", "Not used", «No usar», «Nunca», «Nombres que no
se usan», «Evitar»...). A not-to-use cell is split at ";" and "," outside
quotation marks ("…", “…”, «…»); a part that is a sentence with conditions
(it contains words such as «para», «excepto», «salvo», «cuando», «como»,
«si», «en», «por», or, outside quotation marks, has more than 3 words between
commas) is not matched and is listed once at the end, "check by hand".
Without a usable table the script prints which headers it found and exits
with 2. The names of the glossary and of --known are also skipped by the
acronym category.
--max N limits the items printed per category (default 40); the counts at the
end are always complete.

Exit codes: 0 done (candidates or none); 2 usage error, unreadable file, or a
glossary without a usable table.
"""

import argparse
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mdtext  # noqa: E402
import diagnostics  # noqa: E402

HEADER = 'Candidates for a second look. None of these is an error by itself.'
CATS = [
    ('long-sentence', 'Sentences over {long} words'),
    ('chain', 'Chains: 3+ semicolons or 4+ «y»-joined clauses in one sentence'),
    ('staccato', 'Runs of 5+ sentences under 10 words'),
    ('initial-pronoun', 'Sentences that start with a pronoun with an open antecedent'),
    ('ambiguous-modal', '«puede», «podrá», «podría», «no puede» (two or three readings); lowercase «debe», '
                        '«deberá», «debería» beside uppercase keywords'),
    ('deber-de', '«deber de» (probability or obligation)'),
    ('obligation-without-actor', '«hay que», «se ha de»; «tiene que», «ha de» with no stated subject'),
    ('gerund', 'Gerunds (check the relation each one states)'),
    ('vague', 'Vague words of quantity, degree, or time'),
    ('intensifier-hedge', 'Intensifiers and hedges'),
    ('filler', 'Filler phrases'),
    ('noun-for-verb', 'A light verb with an action noun'),
    ('mismo-dicho', '«el mismo», «dicho» + noun, «el citado» used as a reference'),
    ('y-o', '«y/o»'),
    ('de-chain', 'Chains of 4+ «de» complements'),
    ('mente-chain', 'Two or more adverbs in -mente close together'),
    ('opening-mark', '«?» or «!» without an opening «¿» or «¡»'),
    ('acronym', 'Acronyms without an expansion at first use (candidates for a term question, not errors)'),
    ('acronym-plural', 'Acronyms with a plural "s" (a house-rule question, not an error)'),
    ('used-before-defined', 'Abbreviations or glossary terms used before their expansion or definition'),
    ('forward-reference', 'References to a later section (all are listed; "pointer" = marked as a pointer the '
                          'reader can skip; the others may need content that comes later)'),
    ('unlinked-sentence', 'Sentences with no visible link to the sentence before (paragraphs of 3+ sentences)'),
    ('mixed-convention', 'Two conventions in one file: decimal signs, number formats, doublets, regional words'),
    ('term-variant', 'Names that the glossary says not to use'),
    ('passive', 'Pasiva perifrástica candidates (information only)'),
    ('se-passive', '«se» forms: pasiva refleja and impersonal «se» (information only)'),
    ('estar-gerund', '«estar», «seguir», «continuar»... + gerund (information only)'),
]
ACRONYM_OK = set('''
API APIs URL URLs URI URIs URN HTTP HTTPS HTTP2 TLS SSL DTLS TCP UDP IP IPv QUIC DNS DHCP NTP SSH SFTP
FTP SMTP IMAP POP MIME VPN LAN WAN NAT MAC ARP VLAN BGP OSPF MTU QoS ICMP SNMP LDAP SAML OAuth OIDC SSO
MFA JWT JWS JWE JSON XML YAML TOML HTML CSS SVG PNG JPEG GIF PDF CSV TSV UTF ASCII REST RPC gRPC SOAP
GraphQL SQL NoSQL ACID CRUD ORM CLI GUI SDK IDE CI CD VM VMs OS UI UX ID IDs UUID GUID CPU CPUs GPU
GPUs RAM ROM SSD HDD NVMe USB BIOS UEFI IO IoT DMA IRQ AES RSA SHA HMAC MD ECDSA ECDH PKI CA CAs CRL
OCSP CSR PEM DER TOTP OTP PIN PII GDPR HIPAA PCI DSS SOC ISO IEC IEEE IETF RFC RFCs W3C NIST FIPS ANSI
ASCII OWASP CVE CVSS SLA SLO SLI KPI RTO RPO TTL MTBF MTTR UTC GMT ETA FAQ README TODO AI ML LLM NLP
OK US UK EU UN AM PM KB MB GB TB PB KiB MiB GiB TiB Hz kHz MHz GHz AC DC PC TV
SMS GPS WIFI NFC QR UE ONU DNI NIE NIF CIF IVA IRPF PYME PYMES RGPD ENS IBAN BIC SEPA TPV CP TIC TI
IA SO SAI CC SI RD UNE EN
'''.split())
RFC_WORDS = {'MUST', 'SHALL', 'SHOULD', 'MAY', 'NOT', 'REQUIRED', 'RECOMMENDED', 'OPTIONAL',
             'DEBE', 'DEBEN', 'PUEDE', 'PUEDEN', 'NO', 'NOTA', 'AVISO'}
KEYWORD_RE = re.compile(r'(?<![\w-])(?:MUST|SHALL|SHOULD|MAY|REQUIRED|RECOMMENDED|OPTIONAL|DEBE|DEBEN|'
                        r'DEBERÁ|DEBERÁN|DEBERÍA|DEBERÍAN|PUEDE|PUEDEN|OBLIGATORIO|RECOMENDADO|'
                        r'OPCIONAL)(?![\w-])')
ROMAN = re.compile(r'^(?=[IVXLC]+$)M*(C[MD]|D?C{0,3})(X[CL]|L?X{0,3})(I[XV]|V?I{0,3})$')
ACRO_RE = re.compile(r'(?<![\w`-])([A-Z]{2,6})s?(?![\w`-])')
ACRO_PLURAL_RE = re.compile(r'(?<![\w`-])([A-Z]{2,6})s(?![\w`-])')
NUM_RE = re.compile(r'(?<![\w.,])(\d+(?:[.,]\d+)+)(?![\w])')
# A number after one of these words is a section, version, or reference number.
NUM_SKIP_BEFORE = {'versión', 'version', 'v', 'sección', 'secciones', 'apartado', 'apartados',
                   'subapartado', 'capítulo', 'cap', 'tabla', 'figura', 'fig', 'paso', 'pasos',
                   'punto', 'regla', 'requisito', 'artículo', 'art', 'anexo', 'release', 'nota', 'ítem',
                   'cláusula', 'página', 'pág', 'norma', 'ecuación', 'fórmula', 'rule', 'section',
                   'step', 'table', 'figure', 'page', 'ver', 'véase', 'vea', 'consulte'}
DOUBLETS = [
    ('sólo/solo', r'sólo', r'solo'),
    ('período/periodo', r'períodos?', r'periodos?'),
    ('vídeo/video', r'vídeos?', r'videos?'),
    ('guión/guion', r'guión', r'guion'),
    ('quizá/quizás', r'quizá', r'quizás'),
    ('sustituir/substituir', r'sustitu\w*', r'substitu\w*'),
    ('sustancia/substancia', r'sustanci\w*', r'substanci\w*'),
    ('oscuro/obscuro', r'oscur\w*', r'obscur\w*'),
    ('septiembre/setiembre', r'septiembre', r'setiembre'),
    ('icono/ícono', r'iconos?', r'íconos?'),
]
REGIONAL = [
    ('ordenador/computadora', [r'ordenador(?:es)?', r'computador(?:a|as|es)?']),
    ('archivo/fichero', [r'archivos?', r'ficheros?']),
    ('móvil/celular', [r'móvil(?:es)?', r'celular(?:es)?']),
    ('enchufe/tomacorriente', [r'enchufes?', r'tomacorrientes?']),
    ('encender/prender', [r'encend\w*|enciend\w*', r'prend(?:e|en|er|ió|ieron|ido|ida|a|an|erá|erán)']),
    ('aparcar/estacionar/parquear', [r'aparc\w*|aparqu\w*', r'estacion(?:ar|a|an|ado|ada|ó|e|en)',
                                     r'parque(?:ar|a|an|ado|ada|ó|e|en)']),
    ('gasolina/nafta/bencina', [r'gasolinas?', r'naftas?', r'bencinas?']),
    ('grifo/canilla', [r'grifos?', r'canillas?']),
    ('ratón/mouse', [r'ratón|ratones', r'mouse']),
]
_DOUBLET_RX = [(lab, [re.compile('^(?:%s)$' % a), re.compile('^(?:%s)$' % b)]) for lab, a, b in DOUBLETS]
_REGIONAL_RX = [(lab, [re.compile('^(?:%s)$' % x) for x in rxs]) for lab, rxs in REGIONAL]


def expansion_near(text, a, b, n=12):
    """True when a parenthesized or quoted text of two words or more is within n
    words before or after text[a:b]."""
    before = text[:a].split()
    after = text[b:].split()
    window = ' '.join(before[-n:]) + ' ␀ ' + ' '.join(after[:n])
    return bool(re.search(r'\(\s*[^\W\d_][\w-]*(?:\s+[\w-]+)+\s*\)'
                          r'|["“«][^\W\d_][\w-]*(?:\s+[\w-]+)+["”»]', window))


def text_of(t, a, b):
    return t[a:b]


def read_known(path):
    """One acronym or name per line; blank lines and # comments are skipped."""
    with open(path, encoding='utf-8-sig') as f:
        return {l.strip() for l in f if l.strip() and not l.strip().startswith('#')}


TERM_HEADERS = ('term', 'names to use', 'name', 'término', 'términos', 'nombre', 'nombres',
                'nombres que se usan', 'término preferido', 'término recomendado', 'usar')
NOTUSE_HEADERS = ('do not use', 'never', 'names not to use', 'not used', 'no usar', 'nunca',
                  'nombres que no se usan', 'términos que no se usan', 'no se usa', 'evitar',
                  'variantes que no se usan')
COND_RE = re.compile(r'(?<![\w-])(?:para|excepto|salvo|menos|cuando|como|si|fuera|solo|sólo|únicamente|'
                     r'sin|en|por|con|cualquier|referido|referida|dicho|siempre|for|except|unless|when|'
                     r'as|if|outside|only|without|in|on|by|any)(?![\w-])', re.I)


class GlossaryError(Exception):
    pass


class Glossary:
    """Names and not-to-use names from the Markdown glossary table(s) whose
    header has a term column and a not-to-use column (English or Spanish
    headers: see TERM_HEADERS and NOTUSE_HEADERS)."""

    def __init__(self, path):
        with open(path, encoding='utf-8-sig') as f:
            lines = f.read().split('\n')
        self.variants, self.names, self.conditional, headers = {}, [], [], []
        head, usable = None, 0
        for line in lines:
            if not line.strip().startswith('|'):
                head = None
                continue
            if mdtext.DELIM_ROW_RE.match(line):
                continue
            cells = [c.strip() for c in mdtext.split_cells(line)]
            if head is None:
                low = [re.sub(r'[*_`]', '', re.sub(r'\s*\(.*\)\s*$', '', c.lower())).strip() for c in cells]
                headers.append(' | '.join(cells))
                ti = next((i for i, c in enumerate(low) if c in TERM_HEADERS), -1)
                di = next((i for i, c in enumerate(low) if c in NOTUSE_HEADERS), -1)
                head = (ti, di)
                usable += ti >= 0
                continue
            ti, di = head
            if ti < 0 or ti >= len(cells):
                continue
            names = [re.sub(r'[`*"“”«»]', '', n).strip() for n in cells[ti].split(';')]
            names = [n for n in names if n and n not in ('-', '—') and len(n.split()) <= 6]
            if not names:
                continue
            preferred = names[0]
            self.names += names
            if di < 0 or di >= len(cells):
                continue
            for seg in self.segments(cells[di]):
                if seg is None:
                    continue
                kind, v = seg
                if kind == 'name':
                    if v.lower() not in (n.lower() for n in names):
                        self.variants[v.lower()] = preferred
                elif v not in self.conditional:
                    self.conditional.append(v)
        if not usable:
            raise GlossaryError(
                'no usable table in %s. Headers found: %s. Accepted: a term column named %s, and a '
                'not-to-use column named %s.' % (path, '; '.join(headers) or 'none',
                                                  ' or '.join('"%s"' % h.capitalize() for h in TERM_HEADERS),
                                                  ' or '.join('"%s"' % h.capitalize() for h in NOTUSE_HEADERS)))

    @staticmethod
    def segments(cell):
        """('name', text) for a simple name, ('conditional', text) for a part
        that is a sentence with conditions."""
        out, chunks, cur, inq = [], [], '', False
        for ch in cell:          # split at ";" outside quotation marks
            if ch == '"':
                inq = not inq
            elif ch in '“«':
                inq = True
            elif ch in '”»':
                inq = False
            if ch == ';' and not inq:
                chunks.append(cur)
                cur = ''
            else:
                cur += ch
        chunks.append(cur)
        qrx = re.compile(r'"([^"]+)"|“([^”]+)”|«([^»]+)»')
        for c in chunks:
            c = re.sub(r'[`*]', '', c).strip()
            if not c or c in ('-', '—'):
                continue
            quoted = [m.group(1) or m.group(2) or m.group(3) for m in qrx.finditer(c)]
            if quoted:
                rest = qrx.sub(' ', c)
                if re.fullmatch(r'(?:[\s,]|\b(?:or|and|nor|o|u|y|e|ni)\b)*', rest):
                    out += [('name', q.strip()) for q in quoted if q.strip()]
                else:
                    out.append(('conditional', c))
                continue
            parts = [x.strip() for x in c.split(',') if x.strip()]
            if all(len(x.split()) <= 3 and not COND_RE.search(x) for x in parts):
                out += [('name', x) for x in parts]
            else:
                out.append(('conditional', c))
        return out


def number_format(tok):
    """'comma' or 'point' for a decimal sign that can be decided, 'undecided'
    for a number such as 1.234, 'grouping' for digit grouping only, None for a
    number with several points that is not grouping (5.4.1, 192.0.2.1)."""
    seps = re.findall(r'[.,]', tok)
    groups = re.split(r'[.,]', tok)
    if len(seps) == 1:
        if len(groups[1]) != 3 or groups[0] == '0' or len(groups[0]) > 3:
            return 'comma' if seps[0] == ',' else 'point'
        return 'undecided'
    if len(set(seps)) == 1:
        if all(len(g) == 3 for g in groups[1:]) and len(groups[0]) <= 3:
            return 'grouping'
        return None
    last = seps[-1]
    if all(s != last for s in seps[:-1]) and all(len(g) == 3 for g in groups[1:-1]):
        return 'comma' if last == ',' else 'point'
    return None


def lint(doc, long_n=40, glossary=None, known=()):
    variants = glossary.variants if glossary else None
    names = list(known) + (glossary.names if glossary else [])
    name_words = {w for n in names for w in re.findall(r'[A-Z][A-Z0-9]{1,5}', n)}
    items = defaultdict(list)

    def add(cat, s, a, b, label, key=0):
        items[cat].append((key, s.line, '%s | %s' % (label, mdtext.snippet(s.text, a, b, 160))))
    unit_sents = defaultdict(list)
    acr_seen = {}
    conv = defaultdict(lambda: defaultdict(list))   # label -> variant -> [(line, word)]
    decimals = defaultdict(list)                     # 'comma'/'point' -> [(line, token)]
    undecided = []                                   # (sentence, start, end, token)
    has_keywords = any(KEYWORD_RE.search(diagnostics.mask_code(s.text)) for s in doc.sentences)
    vre = None
    if variants:
        vre = re.compile(r'(?<![\w-])(' + '|'.join(re.escape(v) for v in sorted(variants, key=len, reverse=True))
                         + r')(?![\w-])', re.I)
    for idx, s in enumerate(doc.sentences):
        h = diagnostics.find(s.text)
        if not s.fragment and s.words > long_n:
            items['long-sentence'].append((s.words, s.line, '[%d words] %s' % (s.words, mdtext.truncate(s.text))))
        ny = len(h['y_clause'])
        if len(h['semicolon']) >= 3 or ny >= 3:
            items['chain'].append((max(len(h['semicolon']), ny), s.line, '[%d semicolons, %d «y» clauses] %s' % (
                len(h['semicolon']), ny, mdtext.truncate(s.text))))
        unit_sents[s.unit].append(s)
        for cat, key in (('initial-pronoun', 'initial_pronoun'), ('ambiguous-modal', 'modal'),
                         ('deber-de', 'deber_de'), ('obligation-without-actor', 'obligation'),
                         ('gerund', 'gerund'), ('vague', 'vague'), ('intensifier-hedge', 'intensifier'),
                         ('filler', 'filler'), ('noun-for-verb', 'noun_for_verb'),
                         ('mismo-dicho', 'mismo_dicho'), ('y-o', 'y_o'), ('de-chain', 'de_chain'),
                         ('mente-chain', 'mente_chain'), ('passive', 'passive'), ('se-passive', 'se_form'),
                         ('estar-gerund', 'estar_gerund')):
            for x in h[key]:
                add(cat, s, x[0], x[1], x[2])
        if has_keywords:
            for x in h['deber']:
                add('ambiguous-modal', s, x[0], x[1], '%s [lowercase beside uppercase keywords]' % x[2])
        masked = diagnostics.mask_code(s.text)
        # opening marks
        for close, opening in (('?', '¿'), ('!', '¡')):
            last = 0
            for m in re.finditer(re.escape(close), masked):
                p = m.start()
                nxt = masked[p + 1:p + 2]
                if nxt and (nxt.isalnum() or nxt in '=/&'):
                    last = p + 1
                    continue
                if opening not in masked[last:p]:
                    add('opening-mark', s, p, p + 1, close)
                last = p + 1
        for m in ACRO_RE.finditer(masked):
            ac = m.group(1)
            if ac in acr_seen or ac in ACRONYM_OK or ac in known or ac in name_words or ac in RFC_WORDS \
                    or ROMAN.match(ac):
                continue
            if expansion_near(masked, m.start(), m.end()):
                acr_seen[ac] = True
                continue
            before = masked[max(0, m.start() - 1):m.start()]
            after = masked[m.end():m.end() + 2]
            expanded = (before == '(' and masked[m.end():m.end() + 1] in '),;') or after.startswith(' (') \
                or after.startswith('(')
            acr_seen[ac] = True
            if not expanded:
                add('acronym', s, m.start(1), m.end(1), ac)
        for m in ACRO_PLURAL_RE.finditer(masked):
            if m.group(1) not in RFC_WORDS:
                add('acronym-plural', s, m.start(), m.end(), m.group())
        toks = diagnostics.tokens_with_offsets(masked)
        for a, b, w in toks:
            lw = w.lower()
            for lab, rxs in _DOUBLET_RX + _REGIONAL_RX:
                for k, rx in enumerate(rxs):
                    if rx.match(lw):
                        conv[lab][k].append((s.line, w))
        for m in NUM_RE.finditer(masked):
            head = masked[:m.start()].rstrip()
            prev = re.findall(r'[\w§]+\.?$', head)
            pw = prev[0].rstrip('.') if prev else ''
            if pw.lower() in NUM_SKIP_BEFORE or pw == '§' or (pw.isupper() and len(pw) >= 2):
                continue
            if head.endswith('(') and masked[m.end():m.end() + 1] == ')':
                continue      # "(8.2)": a reference number alone in parentheses
            if re.match(r'\s?h(?![\w-])', masked[m.end():]):
                continue      # "14.30 h": a time
            fmt = number_format(m.group(1))
            if fmt == 'point' and pw[:1].isupper() and pw[1:].islower() and pw.isalpha():
                continue      # "Python 3.11", "Node 20.4": a version after a product name
            if fmt in ('comma', 'point'):
                decimals[fmt].append((s.line, m.group(1)))
            elif fmt == 'undecided':
                undecided.append((s, m.start(1), m.end(1), m.group(1)))
        if vre is not None:
            for m in vre.finditer(masked):
                add('term-variant', s, m.start(), m.end(), '%s -> %s' % (m.group(1), variants[m.group(1).lower()]))
    for key, ss in unit_sents.items():
        run = []
        for s in ss + [None]:
            if s is not None and not s.fragment and s.words < 10:
                run.append(s)
                continue
            if len(run) >= 5:
                items['staccato'].append((len(run), run[0].line, '[%d sentences under 10 words] %s' % (
                    len(run), mdtext.truncate(' '.join(x.text for x in run)))))
            run = []
    for ab, first, dfn in diagnostics.abbreviations_before_definition(doc):
        items['used-before-defined'].append((0, first.line, '%s: first use L%d, expansion at L%d | %s' % (
            ab, first.line, dfn.line, mdtext.truncate(first.text, 120))))
    if glossary:
        terms = [n for n in glossary.names if len(n.split()) <= 4]
        for t, first, dfn in diagnostics.terms_before_definition(doc, terms):
            items['used-before-defined'].append((0, first.line, '%s: first use L%d, defined at L%d | %s' % (
                t, first.line, dfn.line, mdtext.truncate(first.text, 120))))
    for s, a0, b0, txt, cur, tgt, pointer in diagnostics.forward_refs(doc):
        where = 'current section %s' % ('.'.join(map(str, cur)) if cur else '(unnumbered)')
        items['forward-reference'].append((0, s.line, '%s [%s; %s] | %s' % (
            txt, where, 'pointer' if pointer else 'unmarked', mdtext.snippet(s.text, a0, b0, 140))))
    for cur, prev in diagnostics.unlinked(doc):
        items['unlinked-sentence'].append((0, cur.line, '%s  <- after: %s' % (
            mdtext.truncate(cur.text, 110), mdtext.truncate(prev.text, 70))))
    for s, a, b, tok in undecided:
        sep = 'point' if '.' in tok else 'comma'
        other = 'comma' if sep == 'point' else 'point'
        if decimals[other] and not decimals[sep]:
            continue      # "2.500" in a document whose decimals all use a comma: a digit group
        add('mixed-convention', s, a, b,
            'number format cannot be decided: %s (digit grouping or decimal point?)' % tok)
    if decimals['comma'] and decimals['point']:
        descr = '; '.join('%s at line %s (%s)' % (k, ', '.join(str(l) for l, _ in decimals[k][:5]),
                                                 decimals[k][0][1]) for k in ('comma', 'point'))
        first = min(l for k in ('comma', 'point') for l, _ in decimals[k])
        items['mixed-convention'].append((0, first, 'decimal sign: %s' % descr))
    kinds = {lab: 'doublet' for lab, _ in _DOUBLET_RX}
    kinds.update({lab: 'regional pair' for lab, _ in _REGIONAL_RX})
    for lab, vs in conv.items():
        if len(vs) > 1:
            descr = '; '.join('%s at line %s' % (vs[k][0][1], ', '.join(str(l) for l, _ in vs[k][:5]))
                              for k in sorted(vs))
            first = min(l for v in vs.values() for l, _ in v)
            items['mixed-convention'].append((0, first, '%s %s: %s' % (kinds[lab], lab, descr)))
    for c in ('long-sentence', 'chain', 'staccato'):
        items[c].sort(key=lambda x: (-x[0], x[1]))
    for c, _ in CATS:
        if c not in ('long-sentence', 'chain', 'staccato'):
            items[c].sort(key=lambda x: x[1])
    return items


def main(argv=None):
    ap = argparse.ArgumentParser(description='Candidates for a second look in one Markdown file.',
                                 epilog=HEADER)
    ap.add_argument('file')
    ap.add_argument('--glossary', metavar='PATH',
                    help='Markdown glossary: a table with a term column (Term, Name, Término, Nombre...) and a '
                         'not-to-use column (Do not use, Never, No usar, Nombres que no se usan...)')
    ap.add_argument('--known', metavar='PATH', help='project acronyms and names, one per line, not to flag')
    ap.add_argument('--long', type=int, default=40, metavar='N',
                    help='long-sentence threshold (default 40)')
    ap.add_argument('--max', type=int, default=40, metavar='N', help='items printed per category (default 40)')
    a = ap.parse_args(argv)
    try:
        doc = mdtext.load(a.file)
        glossary = Glossary(a.glossary) if a.glossary else None
        known = read_known(a.known) if a.known else set()
    except (OSError, GlossaryError) as e:
        sys.stderr.write('lint.py: WARNING: %s\n' % e)
        return 2
    variants = glossary.variants if glossary else None
    items = lint(doc, a.long, glossary, known)
    print(HEADER)
    print('File: %s' % a.file)
    print()
    for c, title in CATS:
        if c == 'term-variant' and variants is None:
            continue
        lst = items[c]
        print('== %s: %s (%d)' % (c, title.format(long=a.long), len(lst)))
        for _, ln, text in lst[:a.max]:
            print('  L%-5d %s' % (ln, text))
        if len(lst) > a.max:
            print('  ... %d more (use --max)' % (len(lst) - a.max))
        print()
    print('== Counts per category (complete)')
    for c, _ in CATS:
        if c == 'term-variant' and variants is None:
            print('  %-26s n/a (needs --glossary)' % c)
        else:
            print('  %-26s %d' % (c, len(items[c])))
    if glossary and glossary.conditional:
        print()
        print('== Conditional entries of the glossary, check by hand (not matched): %d' % len(glossary.conditional))
        for c in glossary.conditional[:a.max]:
            print('  - %s' % mdtext.truncate(c, 150))
        if len(glossary.conditional) > a.max:
            print('  ... %d more (use --max)' % (len(glossary.conditional) - a.max))
    return 0


if __name__ == '__main__':
    sys.exit(main())
