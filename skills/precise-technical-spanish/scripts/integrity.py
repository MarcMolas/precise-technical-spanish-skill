#!/usr/bin/env python3
"""Check that a rewrite kept the protected content of its original.

Ported from Precise Technical English 1.0.0 (commit fda6338). The structural
checks are unchanged; numbers, dates, references, requirement keywords, and
quoted text are rebuilt for Spanish documents.

Usage:
  python3 integrity.py ORIGINAL REWRITTEN [options]
ORIGINAL and REWRITTEN are two Markdown files, or two directories whose *.md
files are paired by relative path. It works on a whole document and on one
chunk of a document (a chunk can start in the middle of a table or have no
heading). It cannot read a chunk that starts inside a fenced code block. A
UTF-8 byte order mark is not part of the text.

Options:
  --ref-pattern REGEX   add a reference pattern (repeatable), for example a
                        project's requirement identifiers
  --expected FILE       differences that the owner has authorized (see below)
  --names FILE          names to track in prose (check 9b): one per line, a
                        term, a status word, or a fixed name; multi-word names
                        are allowed; lines that start with "#" are comments
  --keywords FILE       requirement keywords that the document declares (check
                        9), one per line, matched as written (case-sensitive,
                        whole words); they add to the built-in sets; lines
                        that start with "#" are comments
  --normalize-numbers   compare numbers by value, not as written (check 4),
                        for a format conversion that the house rules direct
                        (see "Numbers" below)
  --strict-emphasis    make bold and italic differences FAIL (default WARN)
  --max-ratio R         document length warning above R (default 1.10)
  --max-section-ratio R section length warning above R (default 1.25)
  --min-ratio R         document and section length warning below R
                        (default 0.75)
  --max N               items listed per check (default 30)
  --quiet               print only the checks that are not PASS

Items are found in the text of each block with its soft line breaks joined
(a paragraph, a list item, a paragraph of a block quote, a heading) and in
each table cell, so an item cut by a line break is one item.

Item checks (2, 4, 5, 9, 9b): inline code spans, numbers, reference tokens
and identifiers, requirement keywords, and the names of --names (in prose,
case-insensitive, whole words) are compared item by item over the document:
  dropped    an item of the original that does not occur in the rewrite: FAIL
  added      an item of the rewrite that does not occur in the original: FAIL
  fewer      an item that occurs in both, fewer times in the rewrite: WARN
             (one occurrence is gone; it can be a dropped statement)
  repeated   an item that occurs more times in the rewrite: INFO line only,
             counted as "repeated" in the summary (one per item, as many as
             the INFO lines; a split requirement can repeat its keyword, its
             identifier, or its inline code)

Checks:
   1 code blocks       FAIL: same number, same order, byte-identical (fences
                       and info strings included)
   2 inline code       item check
   3 headings          FAIL: identical text, level, and order
   4 numbers           item check on numbers in prose and tables: integers,
                       decimals with a comma or a point (0,75; 0.75), digit
                       groups with a space, a thin or non-breaking space, a
                       point, or a comma (1 048 576; 1.048.576; 1,048,576),
                       percentages with or without a space (25 %; 25%),
                       ordinals (3.º, 1.ª), a sign after a space, the start,
                       or an opening bracket (-5, −5, ±5 %, +2), dates
                       (2026-03-03, 03/03/2026, 3-mar-2026, "3 de marzo de
                       2026", "3 de marzo", "marzo de 2026"; the month name
                       in any case), dotted sequences (1.2.3, 192.0.2.10),
                       versions (v2.1), numbers joined to letters (10GB,
                       3er), and any other run of digits ("ab_2026"); a range
                       gives its two end numbers; ordered-list markers are
                       not counted. Each is one item, compared as written
                       (see "Numbers" below)
   4b units and signs  a number with the unit after it (5 kg, 30 s, 3,5
                       millones, 10 días, 20 EUR) or the comparison sign
                       before it (≤ 10, > 5) is one item. FAIL: a number of
                       one side that occurs on the other side with another
                       unit or sign (5 kg -> 5 g, ≤ 10 -> ≥ 10). WARN: a unit
                       or sign that is gone or new while the number keeps its
                       count. A number dropped or added with its unit is
                       reported by check 4 only
   5 references        item check on reference tokens: section signs (§ 5.4),
                       Sección / Secciones / Apartado / Capítulo / Cláusula /
                       Figura / Fig. / Tabla / Apéndice / Anexo / Parte /
                       Párrafo / Artículo / art. / Epígrafe / Título / Libro
                       (and plurals) and Section / Chapter / Clause / Figure /
                       Table / Appendix / Annex / Part / Paragraph + number,
                       letter, Roman numeral, or ordinal word, with the letter
                       of a subdivision and a Latin addition (apartado
                       3.1.a), apartado 3 b), artículo 5 bis, párrafo
                       segundo); letra a); disposición adicional / transitoria
                       / derogatoria / final + ordinal word or number
                       (disposición adicional primera); an uppercase Roman
                       numeral of two letters or more after a lowercase word
                       (fase IV, siglo XXI); RFC, ISO / IEC / IEEE / EN /
                       FIPS, UNE / UNE-EN / UNE-EN ISO / UNE-ISO/IEC
                       identifiers; Spanish laws and decrees (Ley 39/2015, Ley
                       Orgánica 3/2018, Real Decreto 2032/2009, RD 2032/2009,
                       Real Decreto-ley 6/2023, Orden HAP/1650/2015); EU acts
                       (Reglamento (UE) 2023/1230, Directiva 2006/42/CE,
                       Regulation (EU) 2016/679); BOE identifiers
                       (BOE-A-2010-927); identifiers of letters (Spanish
                       letters included), digits, and hyphens with at least
                       one digit (REQ-12, DR-0007, CVE-2024-1234, SEC-3.1,
                       x86, categoría-3), file names with a document
                       extension, and --ref-pattern matches. A Spanish
                       reference word, a law, and an EU act are shown with a
                       capital first letter and compared without regard to
                       case or accents, with the reference word in the
                       singular ("la ley 39/2015" = "Ley 39/2015", "PARTE 2"
                       = "Parte 2", "Artículos 5" = "artículo 5"; "art. 5" is
                       another item). A shorthand list ("ID-25, 26 y 349",
                       "REQ-4 o 7") and a list after a reference word ("los
                       artículos 5, 6 y 7", "las letras a) y b)") count as
                       each reference in full, so a rewrite can write each one
                       in full; the list words are "y", "e", "o", "u", "and",
                       "or"
   6 tables            FAIL: same number of tables; per table the same number
                       of rows and the same number of cells in each row
   6b table cells      for each pair of tables of the same shape: FAIL when an
                       inline code span, number, reference, keyword, or quoted
                       string keeps its count in the document but sits in
                       another cell; WARN when the rows are the same rows in
                       another order
   7 lists             WARN: item counts per list (a rewrite can split a step)
   8 links             FAIL: same multiset of URLs and link targets
   9 keywords          item check on uppercase requirement keywords, longest
                       match first: the English set (MUST, MUST NOT, SHALL,
                       SHALL NOT, SHOULD, SHOULD NOT, MAY, REQUIRED,
                       RECOMMENDED, NOT RECOMMENDED, OPTIONAL), the Spanish set
                       (DEBE, DEBERÁ, DEBERÍA, PUEDE, PODRÁ, OBLIGATORIO,
                       RECOMENDADO, OPCIONAL, with their plural and feminine
                       forms and the forms written without an accent, such as
                       DEBERA), and the keywords of --keywords. A negation
                       before a keyword is part of the item: "NO", "NUNCA", or
                       "JAMÁS" in any case, also with emphasis ("**NO**
                       DEBE") and with up to two clitics or a copula between
                       them ("NO SE DEBE", "NO SE LE PUEDE", "NO ES
                       OBLIGATORIO"); the item is the negation (lowercase
                       unless written in capitals) and the keyword: "NO
                       DEBE", "no DEBE", "NUNCA DEBE", "NO OBLIGATORIO". A
                       dropped or added negation is a FAIL. Lowercase words
                       of force are not compared here (the sweep lists them)
  10 emphasis          WARN (FAIL with --strict-emphasis): the multisets of
                       bold and of italic span texts; each missing span is
                       shown with the nearest span of the rewrite
  11 quoted text       FAIL: every string in quotation marks («...», "...",
                       “...”, or ‘...’), of one word or more, in the original
                       occurs as a quoted string in the rewrite (quote
                       characters and spaces normalized, so a change of
                       quotation-mark style alone is not a loss; spelling
                       counts)
  12 metadata          FAIL: the "**Label:** ..." lines under the H1, when
                       present, are byte-identical
  9b names            with --names: item check on the listed names in prose
  13 document length   WARN: rewritten prose words / original prose words above
                       --max-ratio (growth suggests over-splitting and
                       repeated nouns) or below --min-ratio (a large shrink
                       suggests dropped content)
  14 section length    WARN: the same per heading-delimited section, with
                       --max-section-ratio; sections and documents under 20
                       words on both sides are not rated; a section with no
                       prose in the original that gains prose (for example
                       an orientation sentence) is an INFO line, not rated
  15 items/section     WARN: an item of check 6b's kinds that keeps its count
                       in the document but not in a section (sections paired
                       by their headings)

Authorized differences (--expected FILE): one per line; blank lines and
lines that start with "#" are ignored.
  + TOKEN          the rewrite adds TOKEN once
  - TOKEN          the rewrite removes one occurrence of TOKEN
  ~ OLD => NEW     the rewrite replaces OLD with NEW once
A line that ends with " xN" (N a whole number, 1 or more) authorizes N
occurrences: "- 5 x2", "~ 0,75 => 0.75 x3". An item dropped, added, or with
fewer occurrences needs as many as the difference in its count; a line with
too few left does not authorize it, and the message says so. A FAIL or WARN
item of checks 2, 4, 4b, 5, 8, 9, 9b, 10, and 11 that matches a line becomes
"authorized" and is listed in its own section. A line that matches no item
is then compared with the plain words of the prose (case-insensitive, whole
words): "~ OLD => NEW" is used when OLD occurs fewer times and NEW more
times in the rewrite, "+ T" when T occurs more times, "- T" when it occurs
fewer times. So an authorized rename is never reported as not used when it
happened. A line that matches nothing is reported as unused (a warning); so
is a line with " xN" that was not used N times, and a "~" line whose OLD and
NEW were used a different number of times. TOKEN is compared exactly
(case-insensitive): the text of an inline code span without backticks, a
number as written, a number with its unit or sign as check 4b shows it, a
keyword, a reference, a URL, an emphasis span, or a quoted string.

Numbers: by default a number is compared as written, so that a change of
decimal sign, of digit grouping, of the space before "%", or of the sign
("−5" and "-5") shows as a dropped and an added item (FAIL), like any other
change of protected content. When the house rules direct a format
conversion, either authorize each change with "~ OLD => NEW" lines in the
--expected file, or give --normalize-numbers: then numbers are compared by
value (sign, digits, decimal places, percent sign, and ordinal sign; "0,50"
and "0.5" differ), each format change is an INFO line ("format"), and a
token whose format cannot be decided (one point or one comma followed by
exactly three digits, after one to three digits that do not start with 0:
"1.234", "12,500") is compared as written and reported as a WARN
("ambiguous"), never converted. A group of digits after a space ("3 000") is
read as part of the number before it; a list of numbers separated only by
spaces ("80 443") is therefore one item, and with --normalize-numbers a
space-grouped number matched with a number written without any separator
("80 443" and "80443") is a WARN ("regrouped"), not an INFO line. Dates,
dotted sequences, and numbers joined to letters are always compared as
written. In the messages, a non-breaking, thin, or narrow non-breaking space
is shown as <NBSP>, <THIN>, or <NNBSP>; in an --expected line, write the
character itself.

What it proves: the listed tokens and structures are unchanged, and in a
table of the same shape no item moved to another cell. What it does not
prove: that the meaning is unchanged. A rewrite can pass every check and
still drop a condition, add an obligation, or change a term. Values that
swap places inside one paragraph, list item, or cell ("de 5 a 10" written
"de 10 a 5") keep every count and pass: the side-by-side reading is the
check for them. A number written as a word ("tres") is not compared with
"3"; it shows as missing.

Output: one line per check per file pair, then the summary line
"INTEGRITY: PASS (w warnings, r repeated, a authorized)" or
"INTEGRITY: FAIL (f failures, w warnings, r repeated, a authorized)".
Exit codes: 0 no FAIL; 1 at least one FAIL (or a file missing from the
rewritten directory); 2 usage error.
"""

import argparse
import bisect
import difflib
import os
import re
import sys
import unicodedata
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import mdtext  # noqa: E402

# Requirement keywords, longest match first (see keyword_re()).
KEYWORDS_EN = ['MUST NOT', 'SHALL NOT', 'SHOULD NOT', 'NOT RECOMMENDED', 'MUST', 'SHALL', 'SHOULD', 'MAY',
               'REQUIRED', 'RECOMMENDED', 'OPTIONAL']
_KW_ES_BASE = ['DEBE', 'DEBEN', 'DEBERÁ', 'DEBERÁN', 'DEBERÍA', 'DEBERÍAN', 'PUEDE', 'PUEDEN', 'PODRÁ', 'PODRÁN',
               'OBLIGATORIO', 'OBLIGATORIA', 'OBLIGATORIOS', 'OBLIGATORIAS',
               'RECOMENDADO', 'RECOMENDADA', 'RECOMENDADOS', 'RECOMENDADAS', 'OPCIONAL', 'OPCIONALES']
KEYWORDS_ES = list(_KW_ES_BASE)
# the same forms written without an accent (DEBERA, PODRA), as uppercase text often has them
KEYWORDS_ES += sorted({k.translate(str.maketrans('ÁÍ', 'AI')) for k in KEYWORDS_ES} - set(KEYWORDS_ES))
# A negation before a keyword is part of it ("NO DEBE", "no DEBE", "NUNCA DEBE", "**NO** DEBE"), also
# with a clitic or a copula between them ("NO SE DEBE", "NO ES OBLIGATORIO", "NO SE LE PUEDE").
NEGATIONS = r'(?i:no|nunca|jam[aá]s)'
_KW_BETWEEN = (r'(?i:se|le|les|lo|la|los|las|me|te|nos|os|es|son|ser[aá]|ser[aá]n|est[aá]|est[aá]n|'
               r'resulta|resultan|resultar[aá]|resultar[aá]n)')


def keyword_re(keywords):
    """One regex for a set of keywords: whole words (Spanish letters
    included), any white space between the words of a keyword, longest
    keyword first, matched as written. A negation before a keyword (with up
    to two clitics or a copula between them) is matched with it: group
    'neg' is the negation, group 'kw' the keyword (see keyword_item())."""
    ks = sorted({' '.join(k.split()) for k in keywords if k.strip()}, key=lambda k: (-len(k), k))
    alt = '|'.join(r'\s+'.join(re.escape(w) for w in k.split()) for k in ks)
    return re.compile(r'(?<![^\W\d_])(?:(?P<neg>' + NEGATIONS + r')\s+(?:' + _KW_BETWEEN + r'\s+){0,2})?'
                      r'(?P<kw>' + alt + r')(?![^\W\d_])')


def keyword_item(m):
    """The item of a keyword match: the negation (as written when it is
    uppercase, else in lowercase) and the keyword; a clitic or a copula
    between them is not part of the item ("NO SE DEBE" -> "NO DEBE")."""
    kw = re.sub(r'\s+', ' ', m.group('kw'))
    neg = m.group('neg')
    if not neg:
        return kw
    return (neg if neg.isupper() else neg.lower()) + ' ' + kw


RFC_RE = keyword_re(KEYWORDS_EN + KEYWORDS_ES)
EMPH_MARK_RE = re.compile(r'\*+|(?<!\w)_+|_+(?!\w)')
URL_RE = re.compile(r'(?:https?|ftp|mailto):[^\s<>()\[\]`"\']+')
LINK_TARGET_RE = re.compile(r'\]\((<[^>]*>|[^)\s]*)(?:\s+"[^"]*")?\)')
LINKDEF_RE = re.compile(r'^\s*\[[^\]]+\]:\s*(\S+)')
# number, letter, or Roman numeral after a reference word ("Anexo IV", "artículo 3.º"), with a
# letter of a subdivision ("apartado 3.1.a)", "3 b)") and a Latin addition ("artículo 5 bis")
_REF_LETTER = r'(?:\.?\s?[a-zñ]\))'
_REF_LATIN = r'(?:\s+(?:bis|ter|qu[aá]ter|quinquies|sexies|septies|octies|nonies|decies))'
_REF_ORDINAL = (r'(?i:primer[oa]|segund[oa]|tercer[oa]|cuart[oa]|quint[oa]|sext[oa]|s[eé]ptim[oa]|octav[oa]|'
                r'noven[oa]|d[eé]cim[oa]|[uú]nic[oa])')
_REF_ID = (r'\s+(?:\d+(?:\.\d+)*[a-z]?(?:\.?[ºª])?' + _REF_LETTER + '?'
           r'|(?:[IVXLC]+|[A-Z])(?:\.\d+)*' + _REF_LETTER + r'?|[a-zñ]\)|' + _REF_ORDINAL + ')'
           + _REF_LATIN + r'?(?![\w])')
REF_WORDS_ES = (r'(?<![\w])(?i:secci[oó]n|secciones|apartados?|cap[ií]tulos?|cl[aá]usulas?|figuras?|fig\.|tablas?|'
                r'ap[eé]ndices?|anexos?|partes?|p[aá]rrafos?|art[ií]culos?|arts?\.|ep[ií]grafes?|t[ií]tulos?|'
                r'libros?)' + _REF_ID)
REF_LETTER_ES = r'(?<![\w])(?i:letras?)\s+(?:[a-zñ]\)|[A-Z](?![\w]))'
_ORDINAL_WORDS = (r'[uú]nica|primera|segunda|tercera|cuarta|quinta|sexta|s[eé]ptima|octava|novena|d[eé]cima|'
                  r'und[eé]cima|duod[eé]cima|decimo\w+|vig[eé]sim\w+')
REF_DISP_ES = (r'(?<![\w])(?i:disposici[oó]n(?:es)?\s+(?:adicional|transitoria|derogatoria|final)(?:es)?)'
               r'\s+(?:(?i:' + _ORDINAL_WORDS + r')|\d+(?:\.?[ªa])?|[IVXLC]+)(?![\w])')
REF_WORDS_EN = (r'\b(?:Section|Sections|Chapter|Clause|Figure|Fig\.|Table|Appendix|Annex|Part|Paragraph)'
                + _REF_ID)
REF_LAWS_ES = (r'(?<![\w])(?:(?i:real\s+decreto(?:\s+legislativo|-ley)?|decreto(?:-ley|\s+legislativo)?|'
               r'ley(?:\s+org[aá]nica)?)|RDL|RDLeg|RD|R\.\s?D\.|LO)\s+\d{1,5}/\d{4}(?![\w/])'
               r'|(?<![\w])(?i:orden)\s+[A-Z]{2,5}/\d{1,5}/\d{4}(?![\w/])')
REF_EU = (r'(?<![\w])(?:(?i:reglamento|directiva|decisi[oó]n)(?:\s+(?i:delegad[oa]|de\s+ejecuci[oó]n))?'
          r'|(?:Delegated\s+|Implementing\s+)?(?:Regulation|Directive|Decision))'
          r'\s+(?:\((?:UE|CE|CEE|EU|EC|EEC|Euratom)\)\s+)?(?:(?:n\.?\s?º|No\.?)\s*)?'
          r'\d{1,4}/\d{1,4}(?:/(?:UE|CE|CEE|EU|EC|EEC|Euratom))?(?![\w/])')
# An uppercase Roman numeral of two letters or more after a lowercase word ("fase IV", "siglo XXI").
REF_ROMAN = (r'(?<=[a-záéíóúüñ] )(?=[IVXLCDM]{2,}(?![\w]))'
             r'M{0,3}(?:CM|CD|D?C{0,3})(?:XC|XL|L?X{0,3})(?:IX|IV|V?I{0,3})(?![\w])')
BUILTIN_REFS = [
    r'§+\s?\d+(?:\.\d+)*[a-z]?',
    REF_DISP_ES,
    REF_LETTER_ES,
    REF_WORDS_ES,
    REF_WORDS_EN,
    REF_LAWS_ES,
    REF_EU,
    r'\bBOE-[A-Z]-\d{4}-\d+\b',
    r'\bRFC\s?\d{3,5}\b',
    r'\b(?:UNE(?:[ -](?:EN|ISO(?:/IEC)?|CEN/TS|CLC/TS|HD))*|EN(?:\s+ISO(?:/IEC)?)?|ISO(?:/IEC)?|IEC|IEEE|FIPS'
    r'|NIST\s+SP)\s?(?!\d{4}-\d{2}-\d{2}(?![\w-]))\d+(?:[.\-:]\d+)*\b',   # not "ISO 2026-03-03"
    r'(?<![\w/.-])[\w./-]*[\w-]\.(?:md|txt|pdf|json|ya?ml|xml|csv|html?)\b',
    # identifiers of letters (Spanish letters included), digits, and hyphens with a digit
    r'(?<![\w.-])(?!v\d+(?:\.\d+)*(?![\w-]))(?=[\w.-]*\d)[^\W\d_][^\W_]*'
    r'(?:[-.][^\W_]+)*(?![\w-])',
    REF_ROMAN,
]
# Reference patterns whose words can be written in either case in running
# Spanish text ("la tabla 3", "el art. 5", "la ley 39/2015", "PARTE 2"): the
# item is shown with a capital first letter, and compared case-insensitively,
# without accents, and with the reference word in the singular (see ref_key()).
CAPFIRST_REFS = {REF_WORDS_ES, REF_LAWS_ES, REF_EU, REF_DISP_ES, REF_LETTER_ES}
_REF_SINGULAR = {'secciones': 'seccion', 'apartados': 'apartado', 'capitulos': 'capitulo', 'clausulas': 'clausula',
                 'figuras': 'figura', 'tablas': 'tabla', 'apendices': 'apendice', 'anexos': 'anexo',
                 'partes': 'parte', 'parrafos': 'parrafo', 'articulos': 'articulo', 'arts.': 'art.',
                 'epigrafes': 'epigrafe', 'titulos': 'titulo', 'libros': 'libro', 'letras': 'letra',
                 'disposiciones': 'disposicion', 'adicionales': 'adicional', 'transitorias': 'transitoria',
                 'derogatorias': 'derogatoria', 'finales': 'final'}
MONTHS_ES = r'enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre'
MONTHS_ABBR_ES = r'ene|feb|mar|abr|may|jun|jul|ago|sept?|set|oct|nov|dic'
DATE_RE = re.compile(r'(?<![\w-])\d{4}-\d{2}-\d{2}(?![\w-])')
DATE_NUM_RE = re.compile(r'(?<![\w/.-])\d{1,2}([/.-])\d{1,2}\1\d{4}(?![\w/-]|\.\d)')
DATE_ES_RE = re.compile(r'(?<![\w.,])(?:\d{1,2}(?:\.?º)?\s+de\s+(?i:' + MONTHS_ES + r')(?:\s+del?\s+\d{4})?'
                        r'|(?i:' + MONTHS_ES + r')\s+del?\s+\d{4})(?![\w])')
DATE_ABBR_RE = re.compile(r'(?<![\w.,-])\d{1,2}([-/ ])(?i:' + MONTHS_ABBR_ES + r')\.?\1\d{2,4}(?![\w-])')
VERSION_RE = re.compile(r'(?<![\w.-])v\d+(?:\.\d+)*(?![\w])')
# Space, non-breaking space, thin space, narrow non-breaking space.
NUM_SPACES = '    '
_SP = '[' + NUM_SPACES + ']'
SIGNS = '-−±+∓'
# A sign is part of the number when it follows a space, the start, or an opening bracket ("-5", "−5", "±5 %").
NUM_RE = re.compile(r'(?:(?<![^\s(\[{=:;/])[' + SIGNS + r']|(?<![\w.,§])(?<![^\W\d_]-))'
                    r'(?:\d{1,3}(?:' + _SP + r'\d{3})+(?:[.,]\d+)?'     # 1 048 576   1 234,5
                    r'|\d{1,3}(?:\.\d{3})+(?:,\d+)?'                      # 1.048.576   1.234,5
                    r'|\d{1,3}(?:,\d{3})+(?:\.\d+)?'                      # 1,048,576   1,234.5
                    r'|\d+(?:[.,]\d+)?)'                                  # 1234   0,75   0.75
                    r'(?!\d)(?![.,]\d)'
                    r'(?:[' + NUM_SPACES + r'\n]?%|\.?[ºª]|[a-z](?![^\W\d_]))?(?!\w)')
# Dotted sequences and lists without spaces (1.2.3, 192.0.2.10, 1,2,3): as written.
SEQ_RE = re.compile(r'(?<![\w.,§])\d+(?:[.,]\d+){2,}(?!\d)(?![.,]\d)')
# A number joined to letters ("10GB", "3er", "4K"): one item, as written.
ATTACHED_RE = re.compile(r'(?<![\w.,§])[' + SIGNS + r']?\d+(?:[.,]\d+)?[^\W\d_]+(?![\w])')
# Any digits that no other pattern took ("mar-2026" in a date written another way): as written.
DIGITS_RE = re.compile(r'\d+')
# A unit after a number and a comparison sign before it (check 4b).
_UNITS = ['°C', 'ºC', '°F', '°', '‰', 'm²', 'm³', 'cm²', 'cm³', 'mm²', 'km²', 'km/h', 'm/s', 'rpm', 'ppm',
          'kB', 'KB', 'MB', 'GB', 'TB', 'PB', 'KiB', 'MiB', 'GiB', 'TiB', 'PiB', 'B', 'bit', 'bits',
          'kbit', 'Mbit', 'Gbit', 'bps', 'kbps', 'Kbps', 'Mbps', 'Gbps', 'Hz', 'kHz', 'MHz', 'GHz',
          'ns', 'µs', 'us', 'ms', 's', 'min', 'h', 'nm', 'µm', 'mm', 'cm', 'm', 'km', 'mg', 'g', 'kg', 't',
          'ml', 'mL', 'cl', 'dl', 'l', 'L', 'mV', 'V', 'kV', 'mA', 'A', 'mAh', 'Ah', 'mW', 'W', 'kW', 'MW', 'GW',
          'Wh', 'kWh', 'MWh', 'GWh', 'VA', 'kVA', 'J', 'kJ', 'cal', 'kcal', 'N', 'Pa', 'kPa', 'MPa', 'hPa',
          'bar', 'mbar', 'mmHg', 'dB', 'dBm', 'dBA', 'Ω', 'kΩ', 'MΩ', 'lx', 'K',
          '€', '$', '£', 'EUR', 'USD', 'GBP',
          'euro', 'euros', 'céntimo', 'céntimos', 'dólar', 'dólares', 'byte', 'bytes',
          'mil', 'miles', 'millón', 'millones', 'millardo', 'millardos', 'billón', 'billones',
          'segundo', 'segundos', 'minuto', 'minutos', 'hora', 'horas', 'día', 'días', 'semana', 'semanas',
          'mes', 'meses', 'año', 'años']
UNIT_RE = re.compile(r'[' + NUM_SPACES + r']?(' + '|'.join(re.escape(u) for u in sorted(_UNITS, key=lambda u: -len(u)))
                     + r')(?![^\W\d_²³/])')
COMPARE_RE = re.compile(r'(<=|>=|!=|==|[<>≤≥≠=≈])[' + NUM_SPACES + r']?$')
BOLD_RE = re.compile(r'(\*\*|__)(?=\S)(.+?)(?<=\S)\1')
QUOTE_RE = re.compile(r'"([^"]+)"|“([^”]+)”|«([^»]+)»|‘([^’]+)’')
HEAD_STRIP_RE = re.compile(r'^\s{0,3}#{1,6}\s*')
LIST_STRIP_RE = re.compile(r'^\s*(?:[-*+]|\d{1,9}[.)])\s+')
QUOTE_STRIP_RE = re.compile(r'^\s{0,3}>\s?')
MIN_SECTION_WORDS = 20
MASK = ''          # fills a code span in the text used for emphasis and quotes
# A shorthand list of references ("ID-25, 26 y 349", "REQ-4 o 7"): the first
# reference, then the numbers that continue it.
_LIST_WORD = r'(?:and|or|y|e|o|u)'
SHORT_HEAD_RE = re.compile(r'(?<![\w.-])([A-Za-z][A-Za-z0-9]*-)(\d+)(?![\w-]|\.\d)')
SHORT_NEXT_RE = re.compile(r'(?:\s*,\s*(?:' + _LIST_WORD + r'\s+)?|\s+' + _LIST_WORD + r'\s+)(\d+)(?![\w-]|\.\d)')
SHORT_END_RE = re.compile(r'\s*(?:[,;:)\]]|\.(?!\d)|$|' + _LIST_WORD + r'\b)')
# The list after a reference word ("los artículos 5, 6 y 7", "las letras a) y b)").
REF_NEXT_RE = re.compile(r'(?:\s*,\s*(?:' + _LIST_WORD + r'\s+)?|\s+' + _LIST_WORD + r'\s+)'
                         r'(\d+(?:\.\d+)*[a-z]?(?:\.?[ºª])?' + _REF_LETTER + '?' + _REF_LATIN + r'?(?![\w])'
                         r'|[IVXLC]+' + _REF_LATIN + r'?(?![\w])|[a-zñ]\))')
REF_END_RE = re.compile(r'\s*(?:[,;:)\]]|\.(?!\d)|$|' + _LIST_WORD + r'\b|(?:de|del)\b)')


SPACE_NAMES = {' ': '<NBSP>', ' ': '<THIN>', ' ': '<NNBSP>'}


def visible(t):
    """t with the spaces that do not show as a space named (<NBSP>, <THIN>,
    <NNBSP>), so that a change of the space in "1 048 576" can be read."""
    for ch, name in SPACE_NAMES.items():
        t = t.replace(ch, name)
    return t


def fold(s):
    """s in lowercase and without accents, for comparing reference words."""
    s = unicodedata.normalize('NFD', s.casefold())
    return unicodedata.normalize('NFC', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))


def ref_key(t):
    """Comparison key of a reference of CAPFIRST_REFS: case-insensitive,
    accents ignored, reference words in the singular ("Artículos 5" and
    "artículo 5" are the same reference; "Art. 5" is not)."""
    return ' '.join(_REF_SINGULAR.get(w, w) for w in fold(t).split(' '))


def parse_number(tok):
    """Value key of a number token for --normalize-numbers, or None when its
    format cannot be decided ("1.234", "12,500": a group or a decimal sign).
    The key keeps the sign, the digits, the decimal places (trailing zeros
    included), the ordinal sign, the letter suffix, and the percent sign."""
    s, tail, sign = tok, '', ''
    if s[:1] in SIGNS:
        sign, s = s[0].replace('−', '-'), s[1:]
    if s.endswith('%'):
        s, tail = s[:-1].rstrip(NUM_SPACES), '%'
    m = re.search(r'\.?([ºª])$', s)
    if m:
        s, tail = s[:m.start()], m.group(1) + tail
    if s and s[-1].isalpha():
        s, tail = s[:-1], s[-1] + tail
    dec = None
    if any(c in NUM_SPACES for c in s):
        groups = re.split(_SP, s)
        last = groups[-1]
        sep = re.search(r'[.,]', last)
        if sep:
            last, dec = last[:sep.start()], last[sep.end():]
        whole = ''.join(groups[:-1]) + last
    else:
        dots, commas = s.count('.'), s.count(',')
        if dots and commas:
            dsep = '.' if s.rfind('.') > s.rfind(',') else ','
            gsep = ',' if dsep == '.' else '.'
            whole, dec = s.replace(gsep, '').split(dsep)
        elif dots > 1 or commas > 1:
            whole = s.replace('.', '').replace(',', '')
        elif dots or commas:
            whole, dec = s.split('.' if dots else ',')
            if len(dec) == 3 and 1 <= len(whole) <= 3 and whole[0] != '0':
                return None
        else:
            whole = s
    return sign + whole + ('.' + dec if dec is not None else '') + tail


def expand_shorthand(text):
    """[(reference, start, end)] for each number that continues a shorthand
    list of references: "ID-25, 26, 349" gives ID-26 and ID-349, so that a
    rewrite that writes each reference in full is compared item by item."""
    out = []
    for m in SHORT_HEAD_RE.finditer(text):
        prefix, first, pos = m.group(1), m.group(2), m.end()
        while True:
            n = SHORT_NEXT_RE.match(text, pos)
            if not n or not SHORT_END_RE.match(text, n.end()):
                break
            num = n.group(1)
            if first.startswith('0') and len(num) < len(first):
                num = num.zfill(len(first))
            out.append((prefix + num, n.start(1), n.end(1)))
            pos = n.end()
    return out


def expand_ref_list(text, m):
    """[(reference, start, end)] for each identifier that continues a list
    after a reference word: "los artículos 5, 6 y 7" gives "Artículo 6" and
    "Artículo 7"; "el apartado 3 a) y b)" gives "Apartado 3 b)"."""
    word, ident = m.group().split(None, 1)
    word = word[:1].upper() + word[1:]
    lm = re.search(r'(\.?\s?)[a-zñ]\)$', ident)
    base = ident[:lm.start()] + lm.group(1) if lm else None
    out, pos = [], m.end()
    while True:
        n = REF_NEXT_RE.match(text, pos)
        if not n or not REF_END_RE.match(text, n.end()):
            break
        nxt = n.group(1)
        if re.fullmatch(r'[a-zñ]\)', nxt):
            if base is None:
                break
            nxt = base + nxt
        out.append((word + ' ' + re.sub(r'\s+', ' ', nxt), n.start(1), n.end(1)))
        pos = n.end()
    return out


def norm_q(s):
    s = s.replace('“', '"').replace('”', '"').replace('«', '"').replace('»', '"')
    s = s.replace('‘', "'").replace('’', "'")
    return re.sub(r'\s+', ' ', s).strip()


def blank_out(text, a, b):
    return text[:a] + ' ' * (b - a) + text[b:]


def blank_all(rx, text):
    """text with every match of rx replaced by as many spaces (offsets kept)."""
    return rx.sub(lambda m: ' ' * len(m.group()), text)


class Segment:
    """The text of one block, with its soft line breaks joined (a paragraph,
    a list item, a block quote, a heading), or of one table cell. cell is
    (table, row, column) for a table cell, else None."""

    def __init__(self, parts, section, cell=None):
        self.text = '\n'.join(t for _, t in parts)
        self.offsets, self.lines, pos = [], [], 0
        for ln, t in parts:
            self.offsets.append(pos)
            self.lines.append(ln)
            pos += len(t) + 1
        self.section, self.cell = section, cell

    def line_at(self, pos):
        return self.lines[bisect.bisect_right(self.offsets, pos) - 1]


# The item kinds compared by cell (6b) and by section (15).
PLACED_KINDS = ('codespans', 'numbers', 'refs', 'rfc', 'quoted')
KIND_LABEL = {'codespans': 'span', 'numbers': 'number', 'refs': 'reference', 'rfc': 'keyword', 'quoted': 'quoted'}


class Extract:
    def __init__(self, text, refs, names=(), kw_rx=None):
        self.kw_rx = kw_rx or RFC_RE
        self.names_rx = [(n, re.compile(r'(?<![\w-])' + r'\s+'.join(re.escape(w) for w in n.split()) + r'(?![\w-])',
                                        re.I)) for n in names]
        self.names = []
        self.prose = []
        self.blocks = b = mdtext.parse_blocks(text)
        self.code = [(x.start, '\n'.join(x.lines)) for x in b if x.kind == 'code']
        self.headings = [(x.start, x.level, x.text) for x in b if x.kind == 'heading']
        self.tables = [(x.start, [(r.line, len(r.cells), r.delimiter, r.cells[0] if r.cells else '')
                                  for r in x.rows]) for x in b if x.kind == 'table']
        self.table_rows = [[tuple(' '.join(c.split()) for c in r.cells) for r in x.rows if not r.delimiter]
                           for x in b if x.kind == 'table']
        lists = {}
        for x in b:
            if x.kind == 'item':
                lists.setdefault(x.list_id, []).append(x.start)
        self.lists = [(v[0], len(v)) for _, v in sorted(lists.items())]
        self.codespans, self.urls, self.rfc, self.refs, self.numbers = [], [], [], [], []
        self.number_kind = []    # parallel to self.numbers: date, number, attached, digits, or sequence
        self.ref_keys = []       # parallel to self.refs: the comparison key (see ref_key())
        self.units = []          # (number, comparison sign, unit, line) for check 4b
        self.bold, self.italic, self.quoted = [], [], []
        # parallel to each list of PLACED_KINDS: (section, cell) of the item
        self.place = {k: [] for k in PLACED_KINDS}
        for seg in self.segments():
            self._scan(seg, refs)
        self.meta = self._metadata(text)
        units = mdtext.prose_units(b)
        words = Counter()
        for u in units:
            words[u.section] += mdtext.count_words(u.text)
        titles = {0: '(text before the first heading)'}
        for x in b:
            if x.kind == 'heading':
                titles[x.section] = '#' * x.level + ' ' + x.text
        n = max([x.section for x in b], default=0)
        self.sections = [(titles.get(i, '?'), words.get(i, 0)) for i in range(n + 1)]

    def segments(self):
        tno = -1
        for x in self.blocks:
            if x.kind in ('code', 'hr', 'html'):
                continue
            if x.kind == 'table':
                tno += 1
                for ri, r in enumerate(r for r in x.rows if not r.delimiter):
                    for ci, c in enumerate(r.cells):
                        yield Segment([(r.line, c)], x.section, (tno, ri, ci))
                continue
            parts = []
            for i, raw in enumerate(x.lines):
                t = raw
                if x.kind == 'heading':
                    t = HEAD_STRIP_RE.sub('', t)
                elif x.kind == 'item' and i == 0:
                    t = LIST_STRIP_RE.sub('', t, count=1)
                elif x.kind == 'quote':
                    t = QUOTE_STRIP_RE.sub('', t)
                if not t.strip():            # a blank line ends a paragraph inside a quote or an item
                    if parts:
                        yield Segment(parts, x.section)
                    parts = []
                    continue
                parts.append((x.start + i, t))
            if parts:
                yield Segment(parts, x.section)

    def _add(self, kind, item, seg, pos):
        getattr(self, kind).append((item, seg.line_at(pos)))
        if kind in self.place:
            self.place[kind].append((seg.section, seg.cell))

    def _scan(self, seg, refs):
        line = seg.text
        spans = mdtext.find_code_spans(line)
        for a, _, c in spans:
            self._add('codespans', re.sub(r'\s*\n\s*', ' ', c), seg, a)
        masked = line            # code masked by non-space filler (keeps emphasis pairing)
        blank = line             # code removed (for tokens)
        for a, b, _ in reversed(spans):
            masked = masked[:a] + MASK * (b - a) + masked[b:]
            blank = blank_out(blank, a, b)
        for m in BOLD_RE.finditer(masked):
            self.bold.append((line[m.start(2):m.end(2)], seg.line_at(m.start())))
        nb = BOLD_RE.sub(lambda m: ' ' * len(m.group()), masked)
        for r in (mdtext.ITAL_STAR_RE, mdtext.ITAL_UND_RE):
            for m in r.finditer(nb):
                self.italic.append((line[m.start(1):m.end(1)], seg.line_at(m.start())))
        for m in QUOTE_RE.finditer(masked):
            if MASK in m.group():
                continue
            q = norm_q(next(g for g in m.groups() if g is not None))
            if q:
                self._add('quoted', q, seg, m.start())
        nc = blank
        self.prose.append(blank)
        for name, rx in self.names_rx:
            for m in rx.finditer(blank):
                self.names.append((name, seg.line_at(m.start())))
        m = LINKDEF_RE.match(nc)
        if m:
            self.urls.append((m.group(1), seg.line_at(m.start(1))))
            nc = blank_out(nc, m.start(1), m.end(1))
        for m in LINK_TARGET_RE.finditer(nc):
            self.urls.append((m.group(1).strip('<>'), seg.line_at(m.start())))
        nc = LINK_TARGET_RE.sub(lambda m: ']' + ' ' * (len(m.group()) - 1), nc)
        for m in URL_RE.finditer(nc):
            self.urls.append((m.group().rstrip('.,;:!?'), seg.line_at(m.start())))
        nc = blank_all(URL_RE, nc)
        # keywords: on the text without emphasis marks, so that "**NO** DEBE" is one keyword
        for m in self.kw_rx.finditer(blank_all(EMPH_MARK_RE, nc)):
            self._add('rfc', keyword_item(m), seg, m.start())
        for ref, a, b in reversed(expand_shorthand(nc)):
            self._add('refs', ref, seg, a)
            self.ref_keys.append(ref)
            nc = blank_out(nc, a, b)
        for rx in refs:
            capfirst = rx.pattern in CAPFIRST_REFS
            for m in rx.finditer(nc):
                t = re.sub(r'\s+', ' ', m.group())
                if capfirst:
                    t = t[:1].upper() + t[1:]
                self._add('refs', t, seg, m.start())
                self.ref_keys.append(ref_key(t) if capfirst else t)
                if rx.pattern in (REF_WORDS_ES, REF_LETTER_ES):
                    for ref, a, b in expand_ref_list(nc, m):
                        self._add('refs', ref, seg, a)
                        self.ref_keys.append(ref_key(ref))
                        nc = blank_out(nc, a, b)
            nc = blank_all(rx, nc)
        for rx in (VERSION_RE, DATE_RE, DATE_NUM_RE, DATE_ES_RE, DATE_ABBR_RE):
            for m in rx.finditer(nc):
                self._add('numbers', re.sub(r'\s+', ' ', m.group()), seg, m.start())
                self.number_kind.append('date')
            nc = blank_all(rx, nc)
        for m in NUM_RE.finditer(nc):
            self._add('numbers', m.group().replace('\n', ' '), seg, m.start())
            self.number_kind.append('number')
            op = COMPARE_RE.search(nc[max(0, m.start() - 3):m.start()])
            u = UNIT_RE.match(nc, m.end()) if not m.group().endswith('%') else None
            if op or u:
                self.units.append((m.group(), op.group(1) if op else '', u.group(1) if u else '',
                                   seg.line_at(m.start())))
        nc = blank_all(NUM_RE, nc)
        for kind, rx in (('sequence', SEQ_RE), ('attached', ATTACHED_RE), ('digits', DIGITS_RE)):
            for m in rx.finditer(nc):
                self._add('numbers', m.group(), seg, m.start())
                self.number_kind.append(kind)
            nc = blank_all(rx, nc)

    @staticmethod
    def _metadata(text):
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if re.match(r'^ {0,3}# ', line):
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                out = []
                while j < len(lines) and mdtext.META_RE.match(lines[j]):
                    out.append((j + 1, lines[j]))
                    j += 1
                return out
            if line.strip():
                return []
        return []


class Expected:
    """Owner-authorized differences (--expected FILE). Each line authorizes
    one occurrence, or N occurrences when it ends with " xN"."""

    COUNT_RE = re.compile(r'^(.*?\S)\s+x(\d+)$')

    def __init__(self, path):
        self.lines = []          # (lineno, kind, old, new, text)
        self.count = {}          # lineno -> occurrences authorized (on each side of a "~" line)
        with open(path, encoding='utf-8-sig') as f:
            for n, raw in enumerate(f, 1):
                t = raw.strip()
                if not t or t.startswith('#'):
                    continue
                body, k = t, 1
                c = self.COUNT_RE.match(t)
                if c:
                    body, k = c.group(1), int(c.group(2))
                    if k < 1:
                        raise ValueError('%s:%d: the count after "x" must be 1 or more' % (path, n))
                if body.startswith('~'):
                    inner = body[1:].strip()
                    if '=>' not in inner:
                        raise ValueError('%s:%d: "~ OLD => NEW" expected' % (path, n))
                    old, new = (x.strip() for x in inner.split('=>', 1))
                    self.lines.append((n, '~', old, new, t))
                elif body[0] in '+-' and body[1:].strip():
                    self.lines.append((n, body[0], body[1:].strip(), None, t))
                else:
                    raise ValueError('%s:%d: a line must start with "+ ", "- ", or "~ "' % (path, n))
                self.count[n] = k
        self.used = set()
        self.short = set()       # lines that matched an item with too few occurrences left
        self.spent = {}          # (lineno, side) -> occurrences used; side "old" or "new"

    def _match(self, token, kinds, k):
        """The label of the first line that matches token with k occurrences
        left, which it spends; else (None, note) where note names a line that
        matches with too few occurrences left."""
        def eq(x):
            return x == token or (x is not None and x.lower() == token.lower())
        note = None
        for n, kind, old, new, text in self.lines:
            if (kind == '+' and '+' in kinds and eq(old)) or (kind == '-' and '-' in kinds and eq(old)):
                side = 'old'
            elif kind == '~' and '~old' in kinds and eq(old):
                side = 'old'
            elif kind == '~' and '~new' in kinds and eq(new):
                side = 'new'
            else:
                continue
            left = self.count[n] - self.spent.get((n, side), 0)
            if k <= left:
                self.spent[(n, side)] = self.spent.get((n, side), 0) + k
                self.used.add(n)
                return 'line %d: %s' % (n, text), None
            note = 'line %d authorizes %d occurrence(s), %d left; %d needed: %s' % (n, self.count[n], left, k, text)
            self.short.add(n)
        return None, note

    def added(self, token, k=1):
        return self._match(token, ('+', '~new'), k)

    def dropped(self, token, k=1):
        return self._match(token, ('-', '~old'), k)

    def prose_check(self, prose_a, prose_b, rep):
        """Mark unused lines as used when the change shows in the prose words:
        '~ OLD => NEW' when OLD occurs fewer times and NEW more times in the
        rewrite; '+ T' when T occurs more times; '- T' when fewer times."""
        def count(text, tok):
            rx = re.compile(r'(?<![\w-])' + r'\s+'.join(re.escape(w) for w in tok.split()) + r'(?![\w-])', re.I)
            return len(rx.findall(text))
        for n, kind, old, new, text in self.lines:
            if n in self.used or n in self.short:
                continue
            oa, ob = count(prose_a, old), count(prose_b, old)
            if kind == '~':
                na, nb = count(prose_a, new), count(prose_b, new)
                ok = ob < oa and nb > na
                detail = '%r %d -> %d, %r %d -> %d' % (old, oa, ob, new, na, nb)
            elif kind == '+':
                ok, detail = ob > oa, '%r %d -> %d' % (old, oa, ob)
            else:
                ok, detail = ob < oa, '%r %d -> %d' % (old, oa, ob)
            if ok:
                self.used.add(n)
                rep.authorized.append('prose words: %s [line %d: %s]' % (detail, n, text))

    def unused(self):
        return [(n, text) for n, _, _, _, text in self.lines if n not in self.used]

    def partly_used(self):
        """[(lineno, text, detail)] for a used line with an explicit count that
        was not spent in full, and for a "~" line whose two sides were spent a
        different number of times (OLD dropped 2 times, NEW added once)."""
        out = []
        for n, kind, old, new, text in self.lines:
            so, sn = self.spent.get((n, 'old'), 0), self.spent.get((n, 'new'), 0)
            if n not in self.used or not (so or sn):
                continue
            if kind == '~' and so and sn and so != sn:
                out.append((n, text, 'OLD dropped %d time(s), NEW added %d time(s)' % (so, sn)))
            elif self.count[n] > 1 and max(so, sn) < self.count[n]:
                out.append((n, text, 'used %d of %d' % (max(so, sn), self.count[n])))
        return out


class Report:
    def __init__(self, maxn, quiet):
        self.maxn, self.quiet, self.fail, self.warn, self.lines = maxn, quiet, 0, 0, []
        self.repeated = 0
        self.authorized = []

    def add(self, status, title, details=()):
        self.fail += status == 'FAIL'
        self.warn += status == 'WARN'
        if self.quiet and status == 'PASS':
            return
        self.lines.append('[%s] %s' % (status, title))
        details = list(details)
        self.lines += ['       ' + d for d in details[:self.maxn]]
        if len(details) > self.maxn:
            self.lines.append('       ... %d more' % (len(details) - self.maxn))


def where_lines(items, t, k=6):
    ls = [str(ln) for x, ln in items if x == t]
    return ', '.join(ls[:k]) + (', ...' if len(ls) > k else '')


def keyed(items, keys):
    """(items with their key in place of the written form, {key: [written forms]})."""
    out, forms = [], {}
    for (t, ln), key in zip(items, keys):
        out.append((key, ln))
        forms.setdefault(key, []).append(t)
    return out, forms


def itemcheck(rep, title, a_items, b_items, label, exp, forms=None, warn_extra=(), info_extra=()):
    """Item comparison: dropped / added FAIL, fewer WARN, more INFO.
    forms: ({item: [written forms in the original]}, {item: [... in the
    rewrite]}) when an item is a comparison key (a value with
    --normalize-numbers, a reference compared without case); the messages
    and the --expected lines then use the written forms."""
    ca, cb = Counter(t for t, _ in a_items), Counter(t for t, _ in b_items)
    fail, warn, info = [], list(warn_extra), list(info_extra)
    n_auth = len(rep.authorized)

    def show(t, side):
        if not forms:
            return visible(t)
        fs = list(dict.fromkeys(forms[side].get(t, []) or forms[1 - side].get(t, [t])))
        return ' / '.join(visible(f) for f in fs)

    def authorize(t, side, k):
        """(label, note): the --expected line that authorizes k occurrences."""
        if not exp:
            return None, None
        note = None
        for f in (dict.fromkeys(forms[side].get(t, [t])) if forms else [t]):
            ok, why = exp.dropped(f, k) if side == 0 else exp.added(f, k)
            if ok:
                return ok, None
            note = note or why
        return None, note

    def record(ok, note, msg, bucket):
        if ok:
            rep.authorized.append('%s: %s [%s]' % (title, msg, ok))
        else:
            bucket.append(msg + (' [not authorized: %s]' % note if note else ''))
    for t in sorted(ca, key=lambda x: min(ln for y, ln in a_items if y == x)):
        if t not in cb:
            ok, note = authorize(t, 0, ca[t])
            record(ok, note, 'dropped %s %r x%d (original line %s)' % (
                label, mdtext.truncate(show(t, 0), 80), ca[t], where_lines(a_items, t)), fail)
        elif cb[t] < ca[t]:
            ok, note = authorize(t, 0, ca[t] - cb[t])
            record(ok, note, 'fewer   %s %r: %d -> %d (original line %s; rewrite line %s)' % (
                label, mdtext.truncate(show(t, 0), 80), ca[t], cb[t], where_lines(a_items, t),
                where_lines(b_items, t)), warn)
        elif cb[t] > ca[t]:
            rep.repeated += 1
            info.append('INFO repeated %s %r: %d -> %d (rewrite line %s)' % (
                label, mdtext.truncate(show(t, 1), 80), ca[t], cb[t], where_lines(b_items, t)))
    for t in sorted(cb, key=lambda x: min(ln for y, ln in b_items if y == x)):
        if t not in ca:
            ok, note = authorize(t, 1, cb[t])
            record(ok, note, 'added   %s %r x%d (rewrite line %s)' % (
                label, mdtext.truncate(show(t, 1), 80), cb[t], where_lines(b_items, t)), fail)
    status = 'FAIL' if fail else 'WARN' if warn else 'PASS'
    summary = '%s: original %d, rewrite %d' % (title, sum(ca.values()), sum(cb.values()))
    parts = []
    if fail:
        parts.append('%d dropped or added' % len(fail))
    if warn:
        n_amb = len(warn_extra)
        if len(warn) > n_amb:
            parts.append('%d with fewer occurrences' % (len(warn) - n_amb))
        if n_amb:
            parts.append('%d ambiguous or regrouped' % n_amb)
    n_fmt = sum(1 for x in info if x.startswith('INFO format'))
    if n_fmt:
        parts.append('%d format change(s) (info)' % n_fmt)
    if len(info) > n_fmt:
        parts.append('%d repeated (info)' % (len(info) - n_fmt))
    if len(rep.authorized) > n_auth:
        parts.append('%d authorized' % (len(rep.authorized) - n_auth))
    rep.add(status, summary + ('; ' + ', '.join(parts) if parts else '; same items'), fail + warn + info)


def number_keys(X, normalize):
    """Comparison key of each number of X: as written (a date with its month
    in lowercase), or with normalize the value key of parse_number() for a
    number whose format can be decided. Returns (keys, ambiguous tokens)."""
    keys, ambiguous = [], []
    for (tok, ln), kind in zip(X.numbers, X.number_kind):
        if kind == 'date':
            key = '\x00' + tok.lower()
        elif normalize and kind == 'number':
            v = parse_number(tok)
            if v is None:
                ambiguous.append((tok, ln))
                key = '\x00' + tok
            else:
                key = '\x01' + v
        else:
            key = '\x00' + tok
        keys.append(key)
    return keys, ambiguous


def numbercheck(rep, A, B, exp, normalize):
    """Check 4. As written by default (a month name in any case); with
    normalize, by value key (see parse_number), with an INFO line per format
    change, and a WARN line per ambiguous token and per space-grouped number
    matched with an ungrouped one ("80 443" and "80443")."""
    title = '4. Numbers (by value, --normalize-numbers)' if normalize else '4. Numbers'
    ka, amb_a = number_keys(A, normalize)
    kb, amb_b = number_keys(B, normalize)
    (ia, fa), (ib, fb) = keyed(A.numbers, ka), keyed(B.numbers, kb)
    forms = (fa, fb)
    warn_extra = []
    for side, amb in ((0, amb_a), (1, amb_b)):
        seen = {}
        for tok, ln in amb:
            seen.setdefault(tok, []).append(str(ln))
        for tok, lines in seen.items():
            warn_extra.append('ambiguous number %r (%s line %s): one point or comma before three digits can be a '
                              'digit group or a decimal sign; compared as written, not converted' % (
                                  visible(tok), 'original' if side == 0 else 'rewrite', ', '.join(lines[:6])))
    info_extra = []
    for key in fa:
        if key in fb and key.startswith('\x01'):
            xa, xb = list(dict.fromkeys(fa[key])), list(dict.fromkeys(fb[key]))
            if xa != xb:
                spaced = any(re.search(r'\d' + _SP + r'\d', x) for x in xa + xb)
                plain = any(not re.search(r'\d[.,' + NUM_SPACES + r']\d', x) for x in xa + xb)
                line = 'number %s -> %s (same value; original line %s; rewrite line %s)' % (
                    ' / '.join(repr(visible(x)) for x in xa), ' / '.join(repr(visible(x)) for x in xb),
                    where_lines(ia, key), where_lines(ib, key))
                if spaced and plain:
                    warn_extra.append('regrouped %s: a space between digit groups was read as part of one '
                                      'number; check that the original is not a list ("80 443")' % line)
                else:
                    info_extra.append('INFO format  ' + line)
    itemcheck(rep, title, ia, ib, 'number', exp, forms=forms, warn_extra=warn_extra, info_extra=info_extra)


def unitcheck(rep, A, B, exp):
    """Check 4b. A number with its unit ("5 kg", "3,5 millones", "30 s") or
    its comparison sign ("≤ 10") is one item. An item of one side whose
    number occurs on the other side with another unit or sign is a FAIL
    ("5 kg" -> "5 g", "≤ 10" -> "≥ 10"). A unit or sign that is gone or new
    while the number keeps its count is a WARN. A number dropped or added
    with its unit is reported by check 4 only."""
    title = '4b. Units and comparison signs'

    def item(num, op, unit):
        return ' '.join(x for x in (op, num, unit) if x)
    ua = Counter(item(n, o, u) for n, o, u, _ in A.units)
    ub = Counter(item(n, o, u) for n, o, u, _ in B.units)
    num_of = {item(n, o, u): n for X in (A, B) for n, o, u, _ in X.units}
    lines = ({}, {})
    for side, X in enumerate((A, B)):
        for n, o, u, ln in X.units:
            lines[side].setdefault(item(n, o, u), []).append(str(ln))
    na, nb = Counter(t for t, _ in A.numbers), Counter(t for t, _ in B.numbers)
    gone, new = ua - ub, ub - ua
    fail, warn, n_auth = [], [], len(rep.authorized)

    def where(side, t):
        ls = lines[side].get(t, [])
        return ', '.join(ls[:6]) + (', ...' if len(ls) > 6 else '')

    def authorized(t, side, k):
        if not exp:
            return None, None
        return exp.dropped(t, k) if side == 0 else exp.added(t, k)
    for t in sorted(gone):
        k = gone[t]
        num = num_of[t]
        repl = [x for x in new if num_of[x] == num]
        ok, note = authorized(t, 0, k)
        if repl:
            msg = 'changed %r -> %s (original line %s; rewrite line %s)' % (
                visible(t), ' / '.join(repr(visible(x)) for x in repl), where(0, t), ', '.join(where(1, x) for x in repl))
            bucket = fail
        elif nb[num] >= na[num]:
            msg = 'unit or sign gone: %r x%d, the number %r stays (original line %s)' % (
                visible(t), k, visible(num), where(0, t))
            bucket = warn
        else:
            continue
        if ok:
            rep.authorized.append('%s: %s [%s]' % (title, msg, ok))
        else:
            bucket.append(msg + (' [not authorized: %s]' % note if note else ''))
    for t in sorted(new):
        k = new[t]
        num = num_of[t]
        replaced = any(num_of[x] == num for x in gone)
        ok, note = authorized(t, 1, k)
        if replaced:           # reported with the item it replaced
            if ok:
                rep.authorized.append('%s: added %r [%s]' % (title, visible(t), ok))
            continue
        if na[num] >= nb[num]:
            msg = 'unit or sign new: %r x%d, the number %r was there (rewrite line %s)' % (
                visible(t), k, visible(num), where(1, t))
            if ok:
                rep.authorized.append('%s: %s [%s]' % (title, msg, ok))
            else:
                warn.append(msg + (' [not authorized: %s]' % note if note else ''))
    status = 'FAIL' if fail else 'WARN' if warn else 'PASS'
    parts = []
    if fail:
        parts.append('%d changed' % len(fail))
    if warn:
        parts.append('%d gone or new' % len(warn))
    if len(rep.authorized) > n_auth:
        parts.append('%d authorized' % (len(rep.authorized) - n_auth))
    rep.add(status, '%s: original %d, rewrite %d; %s' % (title, sum(ua.values()), sum(ub.values()),
                                                         ', '.join(parts) if parts else 'no unit or sign changed'),
            fail + warn)


def multiset(rep, status, title, a_items, b_items, label, nearest=False, exp=None):
    ca, cb = Counter(t for t, _ in a_items), Counter(t for t, _ in b_items)
    missing, added = ca - cb, cb - ca
    if exp:
        for t in list(missing):
            ok, _ = exp.dropped(t, missing[t])
            if ok:
                rep.authorized.append('%s: missing %s %r [%s]' % (title, label, mdtext.truncate(t, 80), ok))
                del missing[t]
        for t in list(added):
            ok, _ = exp.added(t, added[t])
            if ok:
                rep.authorized.append('%s: added %s %r [%s]' % (title, label, mdtext.truncate(t, 80), ok))
                del added[t]
    if not missing and not added:
        rep.add('PASS', '%s: %d = %d%s' % (title, sum(ca.values()), sum(cb.values()),
                                          ', same' if ca == cb else ', differences authorized'))
        return
    sa, sb = [t for t, _ in a_items], [t for t, _ in b_items]
    dels, ins = {}, {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=sa, b=sb, autojunk=False).get_opcodes():
        if op in ('delete', 'replace'):
            for i in range(i1, i2):
                dels.setdefault(sa[i], []).append(a_items[i][1])
        if op in ('insert', 'replace'):
            for j in range(j1, j2):
                ins.setdefault(sb[j], []).append(b_items[j][1])

    def where(found, items, t):
        ls = found.get(t) or [ln for x, ln in items if x == t]
        return ', '.join(str(x) for x in ls[:6]) + (', ...' if len(ls) > 6 else '')
    pool = list(added.elements()) or list(cb)
    det = []
    for t, n in sorted(missing.items(), key=lambda kv: min(where(dels, a_items, kv[0]).split(', ')[:1] or ['0'])):
        extra = ''
        if nearest:
            near = difflib.get_close_matches(t, pool, n=1, cutoff=0.0)
            extra = '; nearest in rewrite: %r' % mdtext.truncate(near[0], 80) if near else ''
        det.append('missing %s %r x%d (original line %s)%s' % (label, mdtext.truncate(t, 80), n,
                                                               where(dels, a_items, t), extra))
    for t, n in sorted(added.items()):
        det.append('added   %s %r x%d (rewrite line %s)' % (label, mdtext.truncate(t, 80), n,
                                                           where(ins, b_items, t)))
    rep.add(status, '%s: original %d, rewrite %d; %d missing, %d added' % (
        title, sum(ca.values()), sum(cb.values()), sum(missing.values()), sum(added.values())), det)


def placed_items(X, number_keys_):
    """[(kind, key, written form, (section, cell), line)] for the items of
    PLACED_KINDS, with the keys that the item checks compare."""
    out = []
    for kind in PLACED_KINDS:
        items = getattr(X, kind)
        keys = {'numbers': number_keys_, 'refs': X.ref_keys}.get(kind) or [t for t, _ in items]
        for (t, ln), key, place in zip(items, keys, X.place[kind]):
            out.append((kind, key, t, place, ln))
    return out


def placecheck(rep, A, B, pa, pb, section_pairs, which):
    """Checks 6b (which='cells') and 15 (which='sections'): an item whose
    count in the document is the same on both sides, but that sits in
    another table cell (6b, FAIL; a whole row that moved is a WARN) or in
    another section (15, WARN)."""
    tot_a = Counter((k, key) for k, key, _, _, _ in pa)
    tot_b = Counter((k, key) for k, key, _, _, _ in pb)
    same = {x for x in tot_a if tot_a[x] == tot_b.get(x)}
    shown = {}
    for k, key, t, _, _ in pa + pb:
        shown.setdefault((k, key), t)

    def name(x):
        return '%s %r' % (KIND_LABEL[x[0]], mdtext.truncate(visible(shown[x]), 60))
    if which == 'sections':
        return sectioncheck(rep, A, pa, pb, section_pairs, same, name)
    # 6b: tables of the same shape, cell by cell
    shapes_a = [[(c, d) for _, c, d, _ in rows] for _, rows in A.tables]
    shapes_b = [[(c, d) for _, c, d, _ in rows] for _, rows in B.tables]
    fail, warn = [], []
    for tno in range(min(len(A.tables), len(B.tables))):
        if shapes_a[tno] != shapes_b[tno]:
            continue
        cells = ({}, {})
        rowlines = ({}, {})
        for side, (P, X) in enumerate(((pa, A), (pb, B))):
            for k, key, t, (sec, cell), ln in P:
                if cell and cell[0] == tno and (k, key) in same:
                    cells[side].setdefault((cell[1], cell[2]), Counter())[(k, key)] += 1
                    rowlines[side][cell[1]] = ln
        if cells[0] == cells[1]:
            continue
        head = 'table %d (original line %d, rewrite line %d)' % (tno + 1, A.tables[tno][0], B.tables[tno][0])
        if Counter(A.table_rows[tno]) == Counter(B.table_rows[tno]):
            warn.append('%s: the same rows in another order (read the table)' % head)
            continue
        for rc in sorted(set(cells[0]) | set(cells[1])):
            ca, cb = cells[0].get(rc, Counter()), cells[1].get(rc, Counter())
            if ca == cb:
                continue
            gone = ', '.join(name(x) for x in sorted(ca - cb))
            new = ', '.join(name(x) for x in sorted(cb - ca))
            fail.append('table %d, row %d, column %d (original line %s, rewrite line %s): %s%s%s' % (
                tno + 1, rc[0] + 1, rc[1] + 1, rowlines[0].get(rc[0], '?'), rowlines[1].get(rc[0], '?'),
                ('left: ' + gone) if gone else '', '; ' if gone and new else '', ('arrived: ' + new) if new else ''))
    rep.add('FAIL' if fail else 'WARN' if warn else 'PASS',
            '6b. Table cells: ' + ('%d cell(s) whose items moved' % len(fail) if fail else
                                   'rows reordered' if warn else 'no item moved between cells'), fail + warn)


def sectioncheck(rep, A, pa, pb, section_pairs, same, name):
    """Check 15: sections paired by their headings."""
    det = []
    by_sec = ({}, {})
    for side, P in enumerate((pa, pb)):
        for k, key, t, (sec, cell), ln in P:
            if (k, key) in same:
                by_sec[side].setdefault((k, key), Counter())[sec] += 1
    for x in sorted(same, key=lambda x: (x[0], x[1])):
        sa, sb = by_sec[0].get(x, Counter()), by_sec[1].get(x, Counter())
        moved = []
        for i, j in section_pairs:
            if sa[i] != sb[j]:
                moved.append('%s %d -> %d' % (mdtext.truncate(A.sections[i][0], 50), sa[i], sb[j]))
        if moved:
            det.append('%s: same count in the document, other sections: %s' % (name(x), '; '.join(moved)))
    rep.add('WARN' if det else 'PASS', '15. Items per section: ' + (
        '%d item(s) moved between sections' % len(det) if det else 'no item moved between paired sections'), det)


def check(ta, tb, refs, opts, exp=None, names=(), keywords=()):
    kw_rx = keyword_re(KEYWORDS_EN + KEYWORDS_ES + list(keywords)) if keywords else RFC_RE
    A, B = Extract(ta, refs, names, kw_rx), Extract(tb, refs, names, kw_rx)
    rep = Report(opts.max, opts.quiet)
    normalize = getattr(opts, 'normalize_numbers', False)
    # 1 code
    ca, cb = [c for _, c in A.code], [c for _, c in B.code]
    if ca == cb:
        rep.add('PASS', '1. Code blocks: %d = %d, byte-identical' % (len(ca), len(cb)))
    else:
        det = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=ca, b=cb, autojunk=False).get_opcodes():
            if op == 'equal':
                continue
            if op == 'replace' and i2 - i1 == j2 - j1:
                for k in range(i2 - i1):
                    la, lb = ca[i1 + k].split('\n'), cb[j1 + k].split('\n')
                    d = next(i for i in range(max(len(la), len(lb)))
                             if (la[i] if i < len(la) else None) != (lb[i] if i < len(lb) else None))
                    det.append('block %d changed (original line %d, rewrite line %d); first difference at '
                               'block line %d: %r -> %r' % (i1 + k + 1, A.code[i1 + k][0], B.code[j1 + k][0],
                                                            d + 1, mdtext.truncate(la[d] if d < len(la) else '', 60),
                                                            mdtext.truncate(lb[d] if d < len(lb) else '', 60)))
                continue
            det += ['block missing or changed (original line %d)' % A.code[k][0] for k in range(i1, i2)]
            det += ['block added or changed (rewrite line %d)' % B.code[k][0] for k in range(j1, j2)]
        rep.add('FAIL', '1. Code blocks: original %d, rewrite %d; differences' % (len(ca), len(cb)), det)
    itemcheck(rep, '2. Inline code', A.codespans, B.codespans, 'span', exp)
    ha, hb = [(l, t) for _, l, t in A.headings], [(l, t) for _, l, t in B.headings]
    if ha == hb:
        rep.add('PASS', '3. Headings: %d = %d, identical' % (len(ha), len(hb)))
    else:
        det = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=ha, b=hb, autojunk=False).get_opcodes():
            if op != 'equal':
                det += ['original line %d: %s %s' % (A.headings[k][0], '#' * ha[k][0], ha[k][1]) for k in range(i1, i2)]
                det += ['rewrite  line %d: %s %s' % (B.headings[k][0], '#' * hb[k][0], hb[k][1]) for k in range(j1, j2)]
        rep.add('FAIL', '3. Headings: original %d, rewrite %d; differences' % (len(ha), len(hb)), det)
    numbercheck(rep, A, B, exp, normalize)
    unitcheck(rep, A, B, exp)
    ra, fa = keyed(A.refs, A.ref_keys)
    rb, fb = keyed(B.refs, B.ref_keys)
    itemcheck(rep, '5. References', ra, rb, 'reference', exp, forms=(fa, fb))
    det = []
    if len(A.tables) != len(B.tables):
        det.append('table count: original %d, rewrite %d' % (len(A.tables), len(B.tables)))
    for k, (x, y) in enumerate(zip(A.tables, B.tables), 1):
        ra_, rb_ = x[1], y[1]
        if [(c, d) for _, c, d, _ in ra_] == [(c, d) for _, c, d, _ in rb_]:
            continue
        head = 'table %d (original line %d, rewrite line %d)' % (k, x[0], y[0])
        na, nb = sum(not r[2] for r in ra_), sum(not r[2] for r in rb_)
        if na != nb:
            det.append('%s: rows %d -> %d' % (head, na, nb))
            fa_ = [mdtext.inline_to_plain(r[3]).strip().lower() for r in ra_]
            fb_ = [mdtext.inline_to_plain(r[3]).strip().lower() for r in rb_]
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=fa_, b=fb_, autojunk=False).get_opcodes():
                if op in ('delete', 'replace'):
                    det += ['  row missing or changed: original line %d, first cell %r' % (
                        ra_[i][0], mdtext.truncate(ra_[i][3], 60)) for i in range(i1, i2)]
                if op in ('insert', 'replace'):
                    det += ['  row added or changed: rewrite line %d, first cell %r' % (
                        rb_[j][0], mdtext.truncate(rb_[j][3], 60)) for j in range(j1, j2)]
        else:
            det += ['%s: row at original line %d has %d cells, rewrite line %d has %d' % (head, p[0], p[1], q[0], q[1])
                    for p, q in zip(ra_, rb_) if p[1] != q[1] or p[2] != q[2]]
    if det:
        rep.add('FAIL', '6. Tables: original %d, rewrite %d; shape differs' % (len(A.tables), len(B.tables)), det)
    else:
        rep.add('PASS', '6. Tables: %d = %d, same shape' % (len(A.tables), len(B.tables)))
    sa, sb = A.sections, B.sections
    section_pairs = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=[t for t, _ in sa], b=[t for t, _ in sb],
                                                      autojunk=False).get_opcodes():
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
            section_pairs += list(zip(range(i1, i2), range(j1, j2)))
    pa = placed_items(A, number_keys(A, normalize)[0])
    pb = placed_items(B, number_keys(B, normalize)[0])
    placecheck(rep, A, B, pa, pb, section_pairs, 'cells')
    det = []
    if len(A.lists) != len(B.lists):
        det.append('list count: original %d, rewrite %d' % (len(A.lists), len(B.lists)))
    det += ['list %d (original line %d, rewrite line %d): items %d -> %d' % (k, x[0], y[0], x[1], y[1])
            for k, (x, y) in enumerate(zip(A.lists, B.lists), 1) if x[1] != y[1]]
    rep.add('WARN' if det else 'PASS', '7. Lists: ' + ('differences' if det else '%d lists, same item counts' % len(A.lists)), det)
    multiset(rep, 'FAIL', '8. Links', A.urls, B.urls, 'link', exp=exp)
    itemcheck(rep, '9. Requirement keywords', A.rfc, B.rfc, 'keyword', exp)
    if names:
        itemcheck(rep, '9b. Names (--names)', A.names, B.names, 'name', exp)
    st = 'FAIL' if opts.strict_emphasis else 'WARN'
    multiset(rep, st, '10a. Bold spans', A.bold, B.bold, 'span', nearest=True, exp=exp)
    multiset(rep, st, '10b. Italic spans', A.italic, B.italic, 'span', nearest=True, exp=exp)
    qset = set(q for q, _ in B.quoted)
    det = []
    for q, ln in A.quoted:
        if q not in qset:
            ok, note = exp.dropped(q) if exp else (None, None)
            if ok:
                rep.authorized.append('11. Quoted text: missing "%s" [%s]' % (mdtext.truncate(q, 80), ok))
                continue
            near = difflib.get_close_matches(q, list(qset), n=1, cutoff=0.0)
            det.append('missing (original line %d): "%s"; nearest quoted in rewrite: %s' % (
                ln, mdtext.truncate(q, 80), ('"%s"' % mdtext.truncate(near[0], 80)) if near else 'none'))
    rep.add('FAIL' if det else 'PASS', '11. Quoted text: ' + ('%d of %d missing' % (len(det), len(A.quoted)) if det
                                                             else '%d quoted strings present' % len(A.quoted)), det)
    if [l for _, l in A.meta] == [l for _, l in B.meta]:
        rep.add('PASS', '12. Metadata block: %d lines, identical' % len(A.meta))
    else:
        det = []
        for k in range(max(len(A.meta), len(B.meta))):
            x = A.meta[k] if k < len(A.meta) else (0, '<none>')
            y = B.meta[k] if k < len(B.meta) else (0, '<none>')
            if x[1] != y[1]:
                det += ['original line %d: %r' % (x[0], mdtext.truncate(x[1], 90)),
                        'rewrite  line %d: %r' % (y[0], mdtext.truncate(y[1], 90))]
        rep.add('FAIL', '12. Metadata block differs', det)
    ta_, tb_ = sum(w for _, w in sa), sum(w for _, w in sb)
    whole = tb_ / ta_ if ta_ else 0.0
    why_long = 'growth suggests over-splitting and repeated nouns'
    why_short = 'a large shrink suggests dropped content'
    if max(ta_, tb_) < MIN_SECTION_WORDS:
        rep.add('PASS', '13. Document length: %d -> %d prose words (too short to rate)' % (ta_, tb_))
    elif whole > opts.max_ratio or not ta_:
        rep.add('WARN', '13. Document length: %d -> %d prose words, ratio %.2f, above %.2f: %s' % (
            ta_, tb_, whole, opts.max_ratio, why_long))
    elif whole < opts.min_ratio:
        rep.add('WARN', '13. Document length: %d -> %d prose words, ratio %.2f, below %.2f: %s' % (
            ta_, tb_, whole, opts.min_ratio, why_short))
    else:
        rep.add('PASS', '13. Document length: %d -> %d prose words, ratio %.2f (within %.2f-%.2f)' % (
            ta_, tb_, whole, opts.min_ratio, opts.max_ratio))
    det, info = [], []
    for i, j in section_pairs:
        wa, wb = sa[i][1], sb[j][1]
        if max(wa, wb) < MIN_SECTION_WORDS:
            continue
        if not wa:
            info.append('INFO %s: had no prose, now %d prose words (not rated; read what was added)' % (
                mdtext.truncate(sa[i][0], 60), wb))
            continue
        r = wb / wa
        if r > opts.max_section_ratio:
            det.append('%s: %d -> %d prose words, ratio %.2f, above %.2f: %s' % (
                mdtext.truncate(sa[i][0], 60), wa, wb, r, opts.max_section_ratio, why_long))
        elif r < opts.min_ratio:
            det.append('%s: %d -> %d prose words, ratio %.2f, below %.2f: %s' % (
                mdtext.truncate(sa[i][0], 60), wa, wb, r, opts.min_ratio, why_short))
    rep.add('WARN' if det else 'PASS', '14. Section length: %s' % (
        '%d section(s) outside %.2f-%.2f' % (len(det), opts.min_ratio, opts.max_section_ratio) if det
        else 'all rated sections within %.2f-%.2f' % (opts.min_ratio, opts.max_section_ratio)), det + info)
    placecheck(rep, A, B, pa, pb, section_pairs, 'sections')
    if exp:
        exp.prose_check('\n'.join(A.prose), '\n'.join(B.prose), rep)
    return rep


def read_text(path):
    """A file as text; a UTF-8 byte order mark is not part of the text."""
    with open(path, encoding='utf-8-sig') as f:
        return f.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description='Check that a rewrite kept the protected content of its original.',
                                 epilog='Exit 0: no FAIL. Exit 1: a FAIL. Exit 2: usage error.')
    ap.add_argument('original')
    ap.add_argument('rewritten')
    ap.add_argument('--ref-pattern', action='append', default=[], metavar='REGEX')
    ap.add_argument('--strict-emphasis', action='store_true')
    ap.add_argument('--expected', metavar='FILE', help='differences that the owner has authorized')
    ap.add_argument('--names', metavar='FILE', help='names to track in prose, one per line (terms, status words)')
    ap.add_argument('--keywords', metavar='FILE',
                    help='requirement keywords that the document declares, one per line (added to the built-in sets)')
    ap.add_argument('--normalize-numbers', action='store_true',
                    help='compare numbers by value; format changes INFO, ambiguous tokens WARN')
    ap.add_argument('--min-ratio', type=float, default=0.75)
    ap.add_argument('--max-ratio', type=float, default=1.10)
    ap.add_argument('--max-section-ratio', type=float, default=1.25)
    ap.add_argument('--max', type=int, default=30)
    ap.add_argument('--quiet', action='store_true')
    a = ap.parse_args(argv)
    try:
        refs = [re.compile(p) for p in a.ref_pattern] + [re.compile(p) for p in BUILTIN_REFS]
    except re.error as e:
        sys.stderr.write('integrity.py: bad --ref-pattern: %s\n' % e)
        return 2
    names = []
    if a.names:
        try:
            names = [l.strip() for l in read_text(a.names).split('\n') if l.strip() and not l.strip().startswith('#')]
        except OSError as e:
            sys.stderr.write('integrity.py: %s\n' % e)
            return 2
    keywords = []
    if a.keywords:
        try:
            keywords = [l.strip() for l in read_text(a.keywords).split('\n')
                        if l.strip() and not l.strip().startswith('#')]
        except OSError as e:
            sys.stderr.write('integrity.py: %s\n' % e)
            return 2
    exp = None
    if a.expected:
        try:
            exp = Expected(a.expected)
        except (OSError, ValueError) as e:
            sys.stderr.write('integrity.py: %s\n' % e)
            return 2
    if os.path.isdir(a.original) != os.path.isdir(a.rewritten) or not os.path.exists(a.original) \
            or not os.path.exists(a.rewritten):
        sys.stderr.write('integrity.py: give two existing files or two existing directories\n')
        return 2
    if os.path.isdir(a.original):
        fa, fb = set(mdtext.md_files(a.original)), set(mdtext.md_files(a.rewritten))
        pairs = [(os.path.join(a.original, r), os.path.join(a.rewritten, r), r) for r in sorted(fa & fb)]
        only = sorted(fa - fb), sorted(fb - fa)
    else:
        pairs, only = [(a.original, a.rewritten, None)], ([], [])
    fails = warns = repeated = authorized = 0
    for pa, pb, rel in pairs:
        rep = check(read_text(pa), read_text(pb), refs, a, exp, names, keywords)
        print('== %s' % (rel or '%s  vs  %s' % (pa, pb)))
        if rep.lines:
            print('\n'.join(rep.lines))
        if rep.authorized:
            print('Authorized differences (--expected):')
            print('\n'.join('       ' + x for x in rep.authorized))
        print('   -> %s (%d failures, %d warnings, %d repeated, %d authorized)\n' % (
            'FAIL' if rep.fail else 'PASS', rep.fail, rep.warn, rep.repeated, len(rep.authorized)))
        fails += rep.fail
        warns += rep.warn
        repeated += rep.repeated
        authorized += len(rep.authorized)
    for r in only[0]:
        print('[FAIL] missing in the rewritten directory: %s' % r)
        fails += 1
    for r in only[1]:
        print('[WARN] only in the rewritten directory: %s' % r)
        warns += 1
    if exp:
        for n, text in exp.unused():
            print('[WARN] expected difference not used (line %d): %s' % (n, text))
            warns += 1
        for n, text, detail in exp.partly_used():
            print('[WARN] expected difference not used as written (line %d): %s; %s' % (n, text, detail))
            warns += 1
    if fails:
        print('INTEGRITY: FAIL (%d failures, %d warnings, %d repeated, %d authorized)' % (
            fails, warns, repeated, authorized))
        return 1
    print('INTEGRITY: PASS (%d warnings, %d repeated, %d authorized)' % (warns, repeated, authorized))
    return 0


if __name__ == '__main__':
    sys.exit(main())
