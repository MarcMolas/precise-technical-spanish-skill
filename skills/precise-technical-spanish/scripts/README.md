# Scripts for a large document set

These scripts support the workflow for a large document set in Precise Technical Spanish. They
are ported from Precise Technical English 1.0.0 (commit `fda6338`), with the same file names,
command lines, and exit codes; the parts that read language (sentences, numbers, dates,
references, keywords, word patterns, the trap lists) are rebuilt for Spanish. They use the
Python 3 standard library only and read Markdown in UTF-8; a byte order mark at the start of a
file is not part of the text. Every path is an argument; no script writes anywhere else.

The scripts list candidates and give structural evidence: they find places to read, and they
show that protected content is unchanged. They do not judge meaning. A rewrite can pass every
check and still drop a condition, add an obligation, choose a reading of «puede», turn a
subjunctive into an indicative, or invent an actor for a «se» form. The independent check, by
a reader who did not write the rewrite, and the owner's answers to the open questions decide.

Two helper modules are imported by the scripts and are not run on their own:

- `mdtext.py`: Markdown blocks, sentence splitting, word counting, and Spanish syllables. A
  sentence ends at «.», «!», «?», or an ellipsis followed by white space, when the next word
  starts like a sentence (a capital, a digit, «¿», «¡», «») and the word before is not a known
  abbreviation («p. ej.», «art.», «pág.», «cap.», «s.», «tel.», «v.», or a month such as «ene.»
  before a number or a Roman numeral, «Sr.», «Cía.», «EE. UU.»). «etc.», «aprox.», «máx.», and
  «mín.» end a sentence only before a capitalized word. An initial does not end a sentence
  inside a run of initials («J. R. Mora») or after a joining word («y», «de», «por», «según») or
  a verb of authorship («escribió», «firmó», «redactó»). So «v3.11», «3,5», «apartado 5.4»,
  «n.º 4», and «cap. IV» never split. A «?» followed by a lowercase word does not split. A word is a whitespace-separated token with a letter or a digit, after
  Markdown clean-up; an inline code span is one word. Syllables are counted by vowel nuclei
  (diphthongs, hiatus, the silent «u» of «que» and «gui»), from the spelling.
- `diagnostics.py`: the word-level and coherence patterns that `metrics.py` and `lint.py`
  count. Each pattern names its known false hits in the module's header. No pattern looks for
  an omitted subject: without a parser, every heuristic tried lists most finite verbs of a
  text. An omitted subject with two candidates is found by reading.

**Thresholds.** Every number that these scripts use to flag a place is provisional, not
calibrated on a Spanish corpus: the long sentence of `lint.py` (40 words) and of `metrics.py`
(share over 40 words), the length ratios of `integrity.py` and `metrics.py` (1.10 and 0.75;
1.25 for a section), the share of table cells over 80 words that `metrics.py` reports in its
`cells` figures (`over80_pct`, a summary of a whole text, not the signal for one dense cell,
which is about 45 words in SKILL.md), and the pair ratios of
`sidebyside.py` (0.85 and 1.9). They say where to look, and nothing more.

## The depth of a rewrite and the scripts

The owner chooses the depth: `edit`, `restructure`, or `cold-reader rewrite`. Three scripts
behave differently when the rewrite changes the order of the text:

- `sidebyside.py` shows a sentence that moved inside its section as "moved out" and "moved
  in", not as removed and added. At `edit` depth, a move is itself a finding.
- `integrity.py` rates the length of each section and warns when a number, reference, keyword,
  inline code span, or quoted string moved to another section (check 15). At `cold-reader
  rewrite` depth, content that moved between sections makes these warnings; read them against
  the outline that the owner approved. The document ratio and the item counts stay meaningful
  at every depth.
- `sweep.py` evaluates its rules on the changed units only. A sentence that only moved is not
  evaluated; the independent check reads what the new order implies.

## chunk.py

Splits large documents into chunks at structure boundaries (`##` and `###` headings first,
then, inside a section still over the limit, `####` headings and blank lines, then, inside a
single table over the limit, table rows) and writes a manifest for `merge.py`. It never
splits inside a fenced code block or a line. The script does not depend on the language.

```
python3 chunk.py SOURCE --to DIR [--max-single N] [--limit N] [--min-soft N] [--exclude NAME]
```

- `SOURCE`: one Markdown file, or a directory (every `*.md` under it; hidden directories and
  directories named with `--exclude`, which can be repeated, are skipped).
- `--to DIR`: must not exist or must be empty. Output: `DIR/<doc-id>/partNN.md` and
  `DIR/manifest.tsv`; the doc-id is the relative path without `.md`, with `/` written as `__`.
- `--max-single N` (default 6000): a document of at most N words is one chunk.
- `--limit N` (default 5500): the largest chunk of a split document, in words.
- `--min-soft N` (default 1500): chunks under N words get a strong penalty.

Manifest columns, tab-separated: `doc_id`, `rel_path`, `part`, `words`, `start_line`,
`end_line`, `first_line_text`, `join_before` (`none`, `blank`, or `tight`),
`starts_mid_table`, `starts_mid_list`.

Proves: the chunks of each document concatenate to the original byte for byte (checked after
writing). Does not prove: that a boundary is a good place for a writer to start; read the
first lines of each chunk. Exit 0 when every document is verified; 1 when a document does not
rebuild, a chunk is over the limit, or a code block is not closed; 2 for a usage error.

```
python3 chunk.py docs --to chunks --max-single 30 --limit 50 --min-soft 5
```

Output on a document of three sections, with the limits lowered to force a split:

```
guia.md                                                108 words   3 part(s)  49,35,24                       concatenation OK
boundary kinds used: h23 2, h4 0, blank 0, row 0
1 documents, 3 chunks, manifest: chunks/manifest.tsv
verification: every document rebuilds byte-identically from its chunks
```

## merge.py

Rebuilds each document from its rewritten chunks in the order of the manifest. Leading and
trailing blank lines of each part are stripped, and the parts are joined as `join_before`
says (one blank line, or one line break). The parts are read without newline translation: the
line breaks inside each part are kept, the joins use the line break of the first part (CRLF
when it has one, LF otherwise), and the file ends with a line break only when the last part
ends with one.

```
python3 merge.py --manifest MANIFEST --parts DIR --to DIR [doc-id ...]
python3 merge.py --self-test --manifest MANIFEST --src SOURCE
```

Proves: the chunks are joined in the planned order; the self-test merges the unchanged chunks
and compares each result with its original byte for byte. It reports `ok (byte-identical)`,
`ok (not byte-identical: blank-line differences at joins only: …)`, or `DIFFERS: …` for any
other difference, a change of line ending or of the final line break included. Does not
prove: anything about the
content of the rewrite (run `integrity.py` on the merged documents). Exit 0 when done or when
the self-test passed; 1 when a chunk is missing, a doc-id is unknown, or the self-test found a
difference; 2 for a usage error.

```
python3 merge.py --self-test --manifest chunks/manifest.tsv --src docs
python3 merge.py --manifest chunks/manifest.tsv --parts rw --to merged
```

Output of the self-test, then of a merge with one rewritten part missing:

```
guia                                                       ok (byte-identical)
self-test passed
guia                                                       incomplete: missing part03.md
```

## integrity.py

Compares a rewrite with its original and checks the protected content. ORIGINAL and REWRITTEN
are two Markdown files, or two directories whose `*.md` files are paired by relative path. It
works on a whole document and on a chunk; it cannot read a chunk that starts inside a fenced
code block.

```
python3 integrity.py ORIGINAL REWRITTEN [--expected FILE] [--names FILE] [--keywords FILE] [--normalize-numbers] [--ref-pattern REGEX] [--strict-emphasis] [--max-ratio R] [--max-section-ratio R] [--min-ratio R] [--max N] [--quiet]
```

| Option | Default | What it does |
|---|---|---|
| `--expected FILE` | none | Differences that the owner has authorized (below) |
| `--names FILE` | none | Names to track in prose (check 9b): one per line, multi-word names allowed, `#` lines are comments; matched case-insensitively, as whole words |
| `--keywords FILE` | none | Requirement keywords that the document declares, one per line, `#` lines are comments; matched as written (case-sensitive, whole words) and added to the two built-in sets |
| `--normalize-numbers` | off | Compares numbers by value, not as written (below) |
| `--ref-pattern REGEX` | none | A pattern for the set's own reference tokens; repeatable |
| `--strict-emphasis` | off | Bold and italic differences FAIL instead of WARN |
| `--max-ratio R` | 1.10 | Document length warning above R |
| `--max-section-ratio R` | 1.25 | Section length warning above R |
| `--min-ratio R` | 0.75 | Document and section length warning below R |
| `--max N` | 30 | Items listed for each check |
| `--quiet` | off | Prints only the checks that are not PASS |

Items are found in the text of each block with its soft line breaks joined (a paragraph, a
list item, a paragraph of a block quote, a heading) and in each table cell, so a keyword, a
date, a reference, a quoted string, or a number with its unit that a line break cuts in two
(«NO» at the end of a line and «DEBE» at the start of the next) is one item.

**Exact checks (FAIL).** Code blocks (same number, same order, byte-identical), headings
(text, level, and order), table shapes (number of tables, rows, and cells in each row), links
(the multiset of URLs and link targets), quoted text, and the metadata block (the
`**Etiqueta:** …` lines under the H1).

**Quoted text.** Every string in quotation marks, of one word or more, in any of four styles
(«…», "…", “…”, or ‘…’), must occur as a quoted string in the rewrite. Quotation marks and
spaces are normalized, so a change of style alone («Enviar solicitud» to "Enviar solicitud") is
not a loss; a change of spelling or of a word («Guardar» to «Enviar») is.

**Item checks.** Inline code spans, numbers, references, requirement keywords, and the names
of `--names` are compared item by item over the whole document:

- an item of the original that is not in the rewrite (dropped) is a FAIL;
- an item of the rewrite that is not in the original (added) is a FAIL;
- an item with fewer occurrences in the rewrite is a WARN, because it can be a dropped
  statement;
- an item with more occurrences is an INFO line ("repeated"), counted once per item. A split
  can repeat a keyword, a lead's reference, or an inline code span.

**Where an item is (checks 6b and 15).** The document totals do not show an item that moved.
Where the structure pairs the two texts, the script also compares the place of each inline
code span, number, reference, keyword, and quoted string whose count in the document did not
change:

- 6b, table cells: in a pair of tables of the same shape, an item that sits in another cell is
  a FAIL («22» and «80» swapped between two rows). A table whose rows are the same rows in
  another order is a WARN, to be read.
- 15, sections: sections are paired by their headings; an item that sits in another section
  is a WARN.

Values that swap places inside one paragraph, list item, or cell («de 5 a 10» written «de 10 a
5») keep every count and every place: this script does not see them (see the known limits).

**Numbers and dates (check 4).** In prose and tables, each of these is one item: integers;
decimals with a comma or a point («0,75», «0.75»); digit groups with a space, a non-breaking
space, a thin space, a narrow non-breaking space, a point, or a comma («1 048 576»,
«1.048.576», «1,048,576»); percentages with or without the space («25 %», «25%»); ordinals
(«3.º», «1.ª»); a sign that follows a space, the start, or an opening bracket, as part of its
number («-5», «−5», «±5 %», «+2»); dates in ISO form («2026-03-03»), in figures
(«03/03/2026»), with an abbreviated month («3-mar-2026»), and in Spanish words («3 de marzo de
2026», «3 de marzo», «marzo de 2026»; the month name in any case); dotted sequences («1.2.3»,
«192.0.2.10»); versions («v2.1»); numbers joined to letters («10GB», «3er»); and any other run
of digits that no pattern takes. A range gives its two end numbers («3-5» gives «3» and «5»).
Ordered-list markers are not counted. A number written as a word («tres») is not compared
with «3»; it shows as dropped. Each item is compared as written by default, so a change of
decimal sign, of digit grouping, of the space before «%», of the sign, or of a date format is
a dropped and an added item (FAIL), like any other change of protected content.

**Units and comparison signs (check 4b).** A number with the unit after it («5 kg», «30 s»,
«3,5 millones», «10 días», «20 EUR») or with a comparison sign before it («≤ 10», «> 5») is one
item. The units are SI and IEC symbols («kg», «ms», «MiB», «°C», «m²» …), currency symbols and
codes, «mil», «millón», «millardo», «billón», and the Spanish words for units of time
(«segundos» to «años») and for bytes and euros, in singular and plural. A number of one side
that occurs on the other side with another unit or sign is a FAIL («5 kg» → «5 g», «≤ 10» →
«≥ 10», «30 s» → «30 segundos»). A unit or sign that is gone or new while the number keeps its
count is a WARN. A number dropped or added together with its unit is reported by check 4
only.

**`--normalize-numbers`.** Use it only when the house rules direct a number format
conversion. Numbers are then compared by value: the sign, the digits, the decimal places
(trailing zeros included, so «0,50» and «0.5» differ), and the percent and ordinal signs. Each
format change of the same value is an INFO line ("format"). A token whose format cannot be
decided (one point or one comma followed by exactly three digits, after one to three digits
that do not start with 0: «1.500», «12,500») is compared as written and reported as a WARN
("ambiguous"); it is never converted, and its change goes into the `--expected` file. A number
with digit groups separated by spaces matched with the same digits written without any
separator («80 443» and «80443») is a WARN ("regrouped"), because the original can be a list
of two numbers. Dates, dotted sequences, and numbers joined to letters are always compared as
written. In the messages, a non-breaking, thin, or narrow non-breaking space is shown as
`<NBSP>`, `<THIN>`, or `<NNBSP>`; in an `--expected` line, write the character itself.

**References (check 5).** Section signs («§ 5.4»); the Spanish reference words sección,
apartado, capítulo, cláusula, figura, «fig.», tabla, apéndice, anexo, parte, párrafo,
artículo, «art.», epígrafe, título, and libro, with their plurals, followed by a number, a
letter, a Roman numeral, or an ordinal word, with the letter of a subdivision and a Latin
addition as part of the reference («Anexo IV», «artículo 3.º», «apartado 3.1.a)», «apartado 3
b)», «apartado a)», «artículo 5 bis», «Título II», «párrafo segundo»); «letra a)»; «disposición
adicional», «transitoria», «derogatoria», or «final» with an ordinal word or a number
(«disposición adicional primera», «disposición final 2.ª»); an uppercase Roman numeral of two
letters or more after a lowercase word («fase IV», «siglo XXI»); the English reference words
(Section, Chapter, Clause, Figure, Table, Appendix, Annex, Part, Paragraph); RFC, ISO, IEC,
IEEE, EN, FIPS, and UNE identifiers («UNE-EN ISO 9001»); Spanish laws and decrees («Ley
39/2015», «Ley Orgánica 3/2018», «Real Decreto 2032/2009», «RD 2032/2009», «Real Decreto-ley
6/2023», «Orden HAP/1650/2015»); EU acts («Reglamento (UE) 2023/1230», «Directiva
2006/42/CE»); BOE identifiers («BOE-A-2010-927»); identifiers of letters (Spanish letters
included), digits, and hyphens with at least one digit («REQ-12», «DR-0007», «CVE-2024-1234»,
«SEC-3.1», «categoría-3»); file names with a document extension; and the matches of
`--ref-pattern`. A Spanish reference word, a law, and an EU act are shown with a capital first
letter and compared without regard to case or accents, with the reference word in the
singular: «la ley 39/2015» and «La Ley 39/2015», «PARTE 2» and «Parte 2», «artículos 5» and
«artículo 5» are the same item; «art. 5» and «artículo 5» are not.

A list of references counts as each reference in full, so a rewrite that writes each one in
full keeps them:

- a shorthand list after an identifier with a hyphen: «ID-25, 26 y 349» and «REQ-4 o 7» give
  ID-25, ID-26, ID-349, REQ-4, and REQ-7;
- a list after a reference word: «los artículos 5, 6 y 7» gives «Artículos 5», «Artículos 6»,
  and «Artículos 7», which compare equal to «el artículo 5, el artículo 6 y el artículo 7»; «el
  apartado 3 a) y b)» gives «Apartado 3 a)» and «Apartado 3 b)»; «las letras a) y b)» gives
  «Letras a)» and «Letras b)».

The list words are «y», «e», «o», «u», "and", and "or". See the known limits for the last item
of a shorthand list.

**Requirement keywords (check 9).** Uppercase keywords, longest match first, in two built-in
sets:

- English: MUST, MUST NOT, SHALL, SHALL NOT, SHOULD, SHOULD NOT, MAY, REQUIRED, RECOMMENDED,
  NOT RECOMMENDED, OPTIONAL.
- Spanish: DEBE, DEBEN, DEBERÁ, DEBERÁN, DEBERÍA, DEBERÍAN, PUEDE, PUEDEN, PODRÁ, PODRÁN,
  OBLIGATORIO, RECOMENDADO, and OPCIONAL, with their feminine and plural forms, and the same
  forms written without the accent (DEBERA, PODRA).

A negation before a keyword is part of the item: «NO», «NUNCA», or «JAMÁS», in capitals or
not, also with emphasis («**NO** DEBE») and with up to two clitics or a copula between them
(«NO SE DEBE», «NO SE LE PUEDE», «NO ES OBLIGATORIO»). The item is the negation, in lowercase
unless it is written in capitals, and the keyword; the clitic or the copula is not part of it.
So «NO SE DEBE» and «NO DEBE» give the item «NO DEBE», «no DEBE» gives «no DEBE», «NUNCA DEBE»
gives «NUNCA DEBE», and «NO ES OBLIGATORIO» gives «NO OBLIGATORIO». A negation dropped, added,
or changed («NO» to «NUNCA») is a dropped and an added keyword: a FAIL. The negation applies to
the keywords of `--keywords` too.

A keyword that the document declares and the sets do not have («HA DE», «SE PROHÍBE») goes
into the `--keywords` file. Lowercase words of force are not compared here; `sweep.py` and
`lint.py` list them.

**Other warnings.** List item counts for each list (a rewrite can split a step); bold and
italic spans (FAIL with `--strict-emphasis`), each missing span shown with the nearest span of
the rewrite; the document length (above `--max-ratio` or below `--min-ratio`); each section
length (above `--max-section-ratio` or below `--min-ratio`). Documents and sections under 20
words on both sides are not rated. A section with no prose in the original that gains prose
(an orientation sentence under a heading) is not rated; an INFO line names it, so that the
reviewer reads what was added.

**`--expected FILE`.** The differences that the owner has authorized, one per line: `+ TOKEN`
(the rewrite adds one occurrence), `- TOKEN` (the rewrite removes one occurrence), or
`~ OLD => NEW` (the rewrite replaces one occurrence). A line that ends with ` xN` authorizes N
occurrences: `- 5 x2`, `~ 0,75 => 0.75 x3`. An item that is dropped, added, or has fewer
occurrences needs as many occurrences as the difference in its count; a line with too few left
does not authorize it, and the message says `not authorized: line L authorizes …`. TOKEN is
compared exactly, without regard to case: an inline code span without its backticks, a number
as written, a number with its unit or sign as check 4b shows it («5 kg», «≤ 10»), a keyword, a
reference, a URL, an emphasis span, or a quoted string. A matching FAIL or WARN of checks 2, 4,
4b, 5, 8, 9, 9b, 10, or 11 is reported as "authorized" in its own section. A line that matches
no item is compared with the plain words of the prose (case-insensitive, whole words), so that
an authorized rename that happened is never reported as unused. Three kinds of line are
reported as a WARN at the end: a line that matches nothing ("not used"); a line with ` xN` that
was used fewer than N times; and a `~` line whose OLD and NEW were used a different number of
times ("not used as written"). Blank lines and lines that start with `#` are ignored: put the
source of each authorization (the glossary entry, the house rule, or the number of a term fact)
above the lines that it authorizes.

```
# Glosario aprobado: «cuenta de mayor» se sustituye por «cuenta contable»
~ cuenta de mayor => cuenta contable x2
# Reglas de la casa: coma decimal en la prosa
~ 0.75 => 0,75
```

Proves: the listed tokens, names, and structures are the same in the original and the
rewrite, apart from the differences that the owner authorized, and no item moved between the
cells of a table of the same shape. Does not prove: that the meaning is the same. Output: one
line for each check and file pair, in the order 1, 2, 3, 4, 4b, 5, 6, 6b, 7, 8, 9, 9b, 10a,
10b, 11, 12, 13, 14, 15, then `INTEGRITY: PASS (w warnings, r repeated, a authorized)` or
`INTEGRITY: FAIL (f failures, w warnings, r repeated, a authorized)`. Exit 0 when there is no
FAIL, 1 when there is one (or a file is missing from the rewritten directory), 2 for a usage
error.

A rewrite that writes the numbers in another format, compared as written, then by value:

```
python3 integrity.py n-orig.md n-new.md --quiet
python3 integrity.py n-orig.md n-new.md --normalize-numbers --quiet
```

```
[FAIL] 4. Numbers: original 4, rewrite 4; 6 dropped or added
       dropped number '12.500,5' x1 (original line 1)
       dropped number '80%' x1 (original line 1)
       dropped number '1.500' x1 (original line 1)
       added   number '12 500,5' x1 (rewrite line 1)
       added   number '80 %' x1 (rewrite line 1)
       added   number '1500' x1 (rewrite line 1)
```

```
[FAIL] 4. Numbers (by value, --normalize-numbers): original 4, rewrite 4; 2 dropped or added, 1 ambiguous or regrouped, 2 format change(s) (info)
       dropped number '1.500' x1 (original line 1)
       added   number '1500' x1 (rewrite line 1)
       ambiguous number '1.500' (original line 1): one point or comma before three digits can be a digit group or a decimal sign; compared as written, not converted
       INFO format  number '12.500,5' -> '12 500,5' (same value; original line 1; rewrite line 1)
       INFO format  number '80%' -> '80 %' (same value; original line 1; rewrite line 1)
```

With the line `~ 1.500 => 1500` in the `--expected` file, the same comparison ends
`INTEGRITY: PASS (1 warnings, 0 repeated, 2 authorized)`: the ambiguous form stays a WARN, to
be read.

A rewrite that wrote a declared keyword in lowercase and dropped a negation that a line break
cut from its keyword (`k-kw.txt` holds «HA DE»; the original reads «… y NO SE DEBE» at the end of
line 1 and «reiniciar el nodo …» on line 2):

```
python3 integrity.py k-orig.md k-new2.md --keywords k-kw.txt --quiet
```

```
[FAIL] 9. Requirement keywords: original 2, rewrite 1; 3 dropped or added
       dropped keyword 'HA DE' x1 (original line 1)
       dropped keyword 'NO DEBE' x1 (original line 1)
       added   keyword 'DEBE' x1 (rewrite line 1)
```

A rewrite that swapped two timeouts between the rows of a table (every number keeps its count
in the document, so check 4 passes):

```
python3 integrity.py t-orig.md t-new.md --quiet
```

```
[FAIL] 6b. Table cells: 2 cell(s) whose items moved
       table 1, row 2, column 3 (original line 3, rewrite line 3): left: number '30'; arrived: number '5'
       table 1, row 3, column 3 (original line 4, rewrite line 4): left: number '5'; arrived: number '30'
```

## sidebyside.py

Writes a review file for the independent check. Each part of the original is followed by its
rewrite, in small pairs:

- Sections pair at their headings; if the heading lists differ, the whole file is aligned as
  one section, with a warning. In a section, code blocks, tables (row by row when the row
  counts agree), and lists (item by item when the number of top-level items agrees) pair in
  order; the paragraphs between them form a prose group.
- Inside a prose group or a list item, the sentences are aligned. A run of unchanged sentences
  is one pair marked "unchanged", printed in short form (`--full` prints it all). Each changed
  stretch is its own pair; a changed pair longer than `--max-words` (default 250) is split
  further at sentence boundaries where the alignment allows it.
- A sentence of three words or more that occurs unchanged at another place in the same section
  of the rewrite is "moved": it appears as "moved out" and "moved in", each with the number of
  the other, and the moves of a section are listed at its top.
- After each changed pair, a "DIFF" line shows the word-level difference with `[-removed-]`
  and `{+added+}`. The summary at the top lists the changed pairs whose length ratio is below
  0.85 or above 1.9, and every structural warning.

Pair numbers are stable within a run. `DIR/NAME.compare.md` is written for each file pair.

```
python3 sidebyside.py --orig ORIGINAL --new REWRITTEN --to DIR [--max-words N] [--full]
```

Proves: nothing. It arranges the text for a reader who did not write the rewrite. The
alignment is mechanical: a sentence that changed by one word is "changed", not "moved". Exit 0
when done; 2 for a usage error or no file pair.

```
python3 sidebyside.py --orig docs --new rw2 --to review
```

Console line, and a changed pair of the review file:

```
guia.md                                            pairs    6  changed    3  unchanged    3  moved   0  warnings 0 -> review/guia.compare.md
```

```
<<< [2] ORIGINAL (section "1. Arranque", kind: paragraph group)  words: 12
Cada trabajo cuya próxima ejecución ya ha pasado se ejecuta de inmediato.
>>> [2] REWRITE  words: 14   ratio: 1.17
Después, el planificador ejecuta de inmediato cada trabajo cuya próxima ejecución ya ha pasado.
DIFF: [-Cada-] {+Después, el planificador ejecuta de inmediato cada+} trabajo cuya próxima ejecución ya ha [-pasado se ejecuta de inmediato.-] {+pasado.+}
```

The reviewer reads two changes of meaning in this pair that no script names as such: an actor
for a «se» form («el planificador») and a time order («Después»).

## sweep.py, traps.tsv, and traps-logic.tsv

The sweep builds worklists from trap lists. A forward rule finds a precise word of the original
that the rewrite has fewer times: it may have become a near-synonym («vence» written as «debe»,
«puede» as «podrá», «hasta» as «antes de», «conserva» as «guarda»). A reverse rule finds a word
that the rewrite has more often than the original licenses it: «entonces», «después», «porque»,
«solo», «debe», «puede», «siempre», «todos», «nunca», «ya», «cuando», a future, a status word,
and the tempting replacements of the forward rules. Each rule has a note that states the
difference.

The rules are evaluated on changed units, not on whole blocks. The pairing is that of
`sidebyside.py` (same pair numbers with the same `--max-words`; default 250): a unit is a
stretch of changed sentences of the rewrite together with the original sentences that it
replaces. An unchanged occurrence elsewhere in a long paragraph can therefore neither hide a
dropped word nor license an added one. Counting skips code blocks, inline code, headings, the
metadata block under the H1, text in bold spans, and text in quotation marks of the three
styles («…», "…", “…”). Each worklist states how many blocks were compared, how many changed,
and how many units were evaluated, so that "no candidates" can be read correctly; an identical
rewrite is reported as identical. Each side of an entry is cut after 220 words.

- `traps.tsv` (156 rules) is the default: near-synonym substitutions, Spanish force words
  («debe», «deberá», «debería», «puede», «podría», «debe de»), status words, terms of law and of
  data protection, false friends of English, and added words.
- `traps-logic.tsv` (23 rules) holds broad rules on common words of logic: «antes de»,
  «hasta», «a partir de» and «desde», «después de», «entre … y», bounds in four rules, one for
  each kind of bound, so that a swap of kind is a candidate (`cota-minima-incluida`: «al
  menos», «como mínimo»; `cota-maxima-incluida`: «como máximo», «no más de»;
  `cota-minima-excluida`: «más de», «superior a»; `cota-maxima-excluida`: «menos de», «inferior
  a»), «dentro de» and «en el plazo de», «al menos uno», «cualquier», «cada»,
  «si», «si y solo si», «solo si», «mientras», «solo», «salvo» and «excepto», negations, «o»,
  «y/o», and «todos … no». Add them with `--with-logic` for text where a change of meaning has
  a cost: specifications, contracts, policies, safety text. The independent check reads the
  same things pair by pair in the side-by-side file.
- Both files are a seed list, written from knowledge of Spanish technical and legal-technical
  usage, and not yet revised against the changes observed in a Spanish corpus. Expect noise
  from some rules and silence where a pair has no rule. The rules with the broadest patterns
  list many candidates on most rewrites: `futuro` in `traps.tsv`, and `o`, `si`, `cada`, and
  `no-dropped` in `traps-logic.tsv`.
- Rule files are tab-separated, with the header `id`, `direction` (`forward` or `reverse`),
  `pattern`, `counter`, `note`; lines that start with `#` are comments. A forward unit is a
  candidate when its original side matches `pattern`, unless the rewrite side matches `counter`
  at least as many times. A reverse unit is a candidate when its rewrite side matches `pattern`
  more times than its original side matches `pattern` and `counter` together. A pattern is
  case-insensitive unless it contains an uppercase letter (escape sequences such as `\b` and
  `\W` do not count); `(?-i:…)` makes a part case-sensitive.
- Without `--rules` and `--with-logic`, the script uses `traps.tsv`. `--rules FILE` can be
  given more than once, and its files add up; a list of `--rules` files replaces the default,
  so give `--rules traps.tsv` with a project rule file, or `--with-logic`, which adds
  `traps.tsv` and `traps-logic.tsv` to any `--rules`.
- `--to` is always a directory (created if missing); `DIR/NAME.worklist.md` is written for
  every file pair, also when it has no candidate.

At the end of a run the sweep prints the candidates per rule, most first, and the totals, so
that a coordinator sees which rule produces the volume.

```
python3 sweep.py --orig ORIGINAL --new REWRITTEN --to DIR [--with-logic] [--rules RULES.tsv ...] [--max-words N]
```

Proves: nothing. Each entry is a candidate; many are correct rewrites, and a change of a word
that no rule names is not found. Exit 0 when done, with or without candidates; 2 for a usage
error, a bad rule file, or no file pair.

```
python3 sweep.py --orig docs --new rw2 --to sweep --with-logic
```

```
Candidate units per rule, most first (rule files: traps.tsv, traps-logic.tsv):
  cada                          1
  cota-minima-incluida          1
  entonces-added                1
  TOTAL                         3  (rule hits; a unit hit by several rules counts once per rule)
Distinct units with at least one candidate: 2
Blocks compared: 3; changed: 3; changed units evaluated: 3
```

The same rewrite also wrote «comprueba» as «revisa», which no rule names: the sweep is silent
on it, and the side-by-side file shows it.

## metrics.py

Measures documents. The figures, and their keys in the `--json` file:

| Group | What it measures | JSON keys |
|---|---|---|
| `size` | Raw words (as `wc -w`), prose words, characters, headings, tables, table rows, code blocks, list items, paragraphs | `raw_words`, `prose_words`, `chars`, `headings`, `tables`, `table_rows`, `code_blocks`, `list_items`, `paragraphs` |
| `sentences` | Words per sentence: count, mean, median, 90th percentile, maximum, share over 40 words, share under 8 words; fragments (cells and items with no final mark) counted apart | `count`, `mean`, `median`, `p90`, `max`, `over40_pct`, `under8_pct`, `fragments` |
| `paragraphs` | Sentences per paragraph | `mean_sentences`, `max_sentences` |
| `readability` | The Szigriszt-Pazos perspicuity index (206.835 − 62.3 × syllables per word − words per sentence) and its band on the INFLESZ scale («muy difícil», «algo difícil», «normal», «bastante fácil», «muy fácil») | `szigriszt_pazos`, `inflesz` |
| `vocabulary` | Distinct word forms; type-token ratio, as the mean over windows of 1,000 words (the whole text when shorter) | `distinct_forms`, `ttr_1000`, `ttr_basis` |
| `coherence` | The share of non-first sentences of a paragraph with a visible link to the sentence before (a shared content word by stem, a starting pronoun or demonstrative, or a connecting word); abbreviations used before their expansion; forward references | `linked_share`, `linked`, `sentence_pairs`, `used_before_defined`, `forward_references` |
| `cells` | Table cells: count, mean, 90th percentile, maximum, share over 80 words, share of the prose words that are in cells | `count`, `mean`, `p90`, `max`, `over80_pct`, `share_of_prose_words` |
| `diagnostics` | Counts and rates per 1,000 prose words of candidates: semicolons, pasiva perifrástica, «se» forms, gerunds, «estar» + gerund, «poder» forms («puede», «podrá», «podría», «no puede»), lowercase «deber» forms, «deber de», obligations with no actor, vague words, intensifiers and hedges, sentence-initial pronouns, connecting words, «de», «su» / «sus», «el mismo» / «dicho», «y/o», articles. «obligation» counts «hay que» and the impersonal «se ha de» and «se tiene que», and «tiene que» and «ha de» only at the start of a sentence | `counts` and `per_1000_prose_words`, each with `semicolon`, `passive`, `se_form`, `gerund`, `estar_gerund`, `poder`, `deber`, `deber_de`, `obligation`, `vague`, `intensifier`, `initial_pronoun`, `connective`, `de`, `su`, `mismo_dicho`, `y_o`, `article` |

When more than half of the prose words of a document are in table cells, a note says that the
sentence statistics describe less than half of it. The JSON file also holds `generated`,
`note`, and `mode`, then `documents` and `set` (single mode) or `pairs`, `set`,
`length_ratio_note`, and `unpaired` (compare mode); each pair has `original`, `rewrite`,
`length_ratio`, and `length_ratio_flag`.

`--compare` pairs originals with rewrites (two files, or two directories paired by relative
path) and starts with the table "Length ratio and connectives": prose words before and after,
the ratio, and the connecting words per 1,000 words. A ratio above 1.10 or below 0.75 is
flagged "look". The ratio is a signal, not a target: find its cause, and do not pad or cut
text to move it. The other tables follow with original, rewrite, and delta for every measure.

```
python3 metrics.py PATH [PATH ...] [--json OUT.json] [--md OUT.md]
python3 metrics.py --compare ORIG NEW [--json OUT.json] [--md OUT.md]
```

Proves: nothing about quality. The Szigriszt-Pazos index measures syllables per word and words
per sentence only; a text can score better and say less, and a rewrite that splits every
sentence raises it. A visible link between two sentences does not prove that the paragraph is
coherent. The diagnostics are pattern counts with false hits. Exit 0 when done; 2 for a usage
error or a path that does not exist.

```
python3 metrics.py --compare a-original.md a-rewrite.md
```

```
Document       Orig words  New words  Ratio  Flag  Conn/1k orig  Conn/1k new  Conn delta
a-original.md          88         86  0.977                22.7         23.3         0.6
SET                    88         86  0.977                22.7         23.3         0.6
```

## lint.py

Lists candidates for a second look in one file. Code blocks, inline code, and headings are
never checked. The categories, in the order printed:

| Category | What it lists |
|---|---|
| `long-sentence` | Sentences over N words (`--long N`, default 40) |
| `chain` | A sentence with three or more semicolons, or three or more «y» that start a new clause |
| `staccato` | Five or more consecutive sentences under 10 words in one paragraph, item, or cell |
| `initial-pronoun` | A sentence that starts with «Esto», «Ello», «Eso», «Aquello», a personal pronoun, «Este» or «Esta» … followed by a verb, «Dicho» or «Dicha» + a noun, or «El mismo» or «La misma» used as a pronoun |
| `ambiguous-modal` | «puede», «pueden», «podrá», «podrán», «podría», «podrían», «no puede»; in a document that also has uppercase keywords, lowercase «debe», «deberá», «debería» and their plurals |
| `deber-de` | «debe de», «deben de», «debía de» …: probability or obligation |
| `obligation-without-actor` | «hay que» and the impersonal «se ha de» and «se tiene que», in every tense; «tiene que» and «ha de» only at the start of a sentence («Tiene que firmar el parte.»), not after a stated subject |
| `gerund` | Gerunds, with or without clitics, lowercase or at the start of a sentence («Usando la clave, …»), that do not follow «estar» or another verb of a periphrasis: check the relation that each one states |
| `vague` | «varios», «algunos», «pronto», «adecuado», «suficiente», «etc.», «según sea necesario», and the like |
| `intensifier-hedge` | «muy», «claramente», «simplemente», «quizás», «parece que», and the like |
| `filler` | «cabe destacar que», «el hecho de que», «a nivel de», «en lo que respecta a», «con el fin de», «llevar a cabo», «proceder a», and the like |
| `noun-for-verb` | A light verb with an action noun: «realizar la validación», «efectuar una comprobación», «dar respuesta» |
| `mismo-dicho` | «el mismo» or «la misma» used as a pronoun, «dicho» or «dicha» + a noun, «el citado», not at the start of a sentence |
| `y-o` | «y/o» |
| `de-chain` | Four or more «de» complements in a row; a fixed term such as «base de datos» counts as a link |
| `mente-chain` | Two or more adverbs in «-mente» close together |
| `opening-mark` | A «?» or «!» with no «¿» or «¡» before it in the sentence |
| `acronym` | An all-capitals token of 2 to 6 letters whose first use has no expansion nearby; a list of standard identifiers (HTTP, TLS, JSON, API, UTC, DNI, IVA, RGPD, UE, and others), the names of the glossary and of `--known`, and a token with an expansion in parentheses or quotation marks within 12 words are skipped. A candidate for a term question, not an error |
| `acronym-plural` | An acronym with a plural «s» («APIs», «URLs»): a house-rule question, not an error |
| `used-before-defined` | An abbreviation whose expansion («forma larga (SIGLA)», «SIGLA (forma larga)», «SIGLA, la forma larga,») comes later in the file than its first use; with `--glossary`, a glossary term used before the sentence that defines it («X es», «X significa», «X se denomina», «denominado X») |
| `forward-reference` | A reference to a later section of the same file («sección 6» under section 4, «más adelante», «más abajo», «en una sección posterior»); each one is marked "pointer" when the sentence says that it points («describe», «véase», «consulte») and "unmarked" otherwise |
| `unlinked-sentence` | In a paragraph of three or more sentences, a sentence (not the first) that shares no content word, by stem, with the sentence before, does not start with a pronoun or a demonstrative, and has no connecting word near its start |
| `mixed-convention` | One file with two conventions: both decimal signs; a number whose format cannot be decided («1.500»); both forms of a doublet («sólo» and «solo», «período» and «periodo», «vídeo» and «video» …); two words of a regional pair («ordenador» and «computadora», «archivo» and «fichero» …). A number after «versión», «apartado», «sección», «§», «ver», or an uppercase code, alone in parentheses, with a point after a capitalized product name («Python 3.11»), or before «h» («14.30 h») is skipped. In a document whose decimals all use one sign, «2.500» with the other sign is read as a digit group and not listed |
| `term-variant` | With `--glossary`: a name from the not-to-use column of the glossary |
| `passive` | Pasiva perifrástica candidates, for information only |
| `se-passive` | «se» forms (pasiva refleja and impersonal «se»), for information only: correct when the actor is unknown, irrelevant, or everyone |
| `estar-gerund` | «estar», «seguir», «continuar», «llevar», «ir», «venir», or «andar» + gerund, for information only: exact for a status in progress |

**The glossary.** `--glossary PATH` reads the Markdown tables of the file whose header has a
term column, in English or in Spanish:

- Term column: "Term", "Name", "Names to use", «Término», «Términos», «Nombre», «Nombres»,
  «Nombres que se usan», «Término preferido», «Término recomendado», or «Usar». Several names in
  one cell are separated by «;».
- Not-to-use column: "Do not use", "Never", "Names not to use", "Not used", «No usar»,
  «Nunca», «Nombres que no se usan», «Términos que no se usan», «No se usa», «Evitar», or
  «Variantes que no se usan».

Headers are matched without regard to case, after a trailing parenthesis and Markdown
emphasis are removed. A not-to-use cell is split at «;» and «,» outside quotation marks. A part
that is a sentence with conditions (it contains a word such as «para», «excepto», «salvo»,
«cuando», «como», «si», «en», «por», "for", or "unless", or it has more than three words
between commas outside quotation marks) is not matched; it is listed once at the end, under
"check by hand". Without a table that has a term column, the script prints the headers that it
found and the accepted ones, and exits with 2. `--known PATH` takes the project's acronyms and
names, one per line, which the acronym category skips. `--max N` (default 40) limits the items
printed for each category; the counts at the end are always complete.

```
python3 lint.py FILE.md [--glossary GLOSSARY.md] [--known KNOWN.txt] [--long N] [--max N]
```

Proves: nothing. None of these items is an error by itself; the script matches patterns and
does not read meaning. Exit 0 when the file was read, 2 when it or the glossary could not be
used.

```
python3 lint.py l.md --glossary glosario.md --max 3
```

Selected lines of the output (the glossary has the headers «Término | Definición | No usar |
Contexto»):

```
== gerund: Gerunds (check the relation each one states) (1)
  L3     quedando | Los informes se generan cada noche y el SGC los publica, pero el backup puede fallar si el disco está lleno, >>quedando<< el informe incompleto.
== mixed-convention: Two conventions in one file: decimal signs, number formats, doublets, regional words (2)
  L3     number format cannot be decided: 1.500 (digit grouping or decimal point?) | La copia completa de >>1.500<< registros ocupa 0,5 GB y la del lunes 2.5 GB.
  L3     decimal sign: comma at line 3 (0,5); point at line 3 (2.5)
== term-variant: Names that the glossary says not to use (1)
  L3     réplica secundaria -> réplica de lectura | La >>réplica secundaria<< atiende las consultas.
== Conditional entries of the glossary, check by hand (not matched): 1
  - backup para las copias del domingo
```

## Known limits

- `integrity.py` compares counts and places, not order inside one block. Values that swap
  places inside one paragraph, list item, or table cell keep every count and every place, and
  pass: «de 5 a 10» written «de 10 a 5», «el tiempo de espera es 30 s y el reintento 5 s» with
  the two values swapped, «3/4» written «4/3», «14:30» written «30:14». Two rows of a table that
  swap their text cells while every number stays («22 | SSH» and «80 | HTTP» written «22 | HTTP»
  and «80 | SSH») pass too, because the service names are not items. The side-by-side reading
  is the check for all of them: the reviewer compares each pair of `sidebyside.py`, and each
  table row by row.
- `integrity.py` protects the words that it extracts as items and nothing else. A weekday
  («lunes» written «martes»), a unit written as a word that is not in its list («5 metros»), a
  single-letter Roman numeral outside a reference word («fase V» written «fase X»), and an
  uppercase word that is not a declared keyword («NO RECOMENDABLE») are not compared; the
  side-by-side reading is the check. Give a project's own names to `--names` and its keywords to
  `--keywords`.
- `integrity.py` joins a negation to a keyword only when nothing but white space, emphasis
  marks, up to two clitics, or a copula stands between them. A negation farther away («no
  siempre DEBE», «NO, en ningún caso, DEBE») is not part of the item; the side-by-side reading
  is the check.
- `integrity.py` expands a shorthand list of references only for whole numbers after a prefix
  with a hyphen («REQ-4, 7»); a list of dotted numbers («SEC-3.1, 3.2») is compared as
  written. The last item of a shorthand list is expanded only before punctuation, a list word,
  or the end of the text: in «REQ-4, 7 y 9 del pliego», «9» stays a number, so a rewrite that
  writes «REQ-4, REQ-7 y REQ-9 del pliego» shows a dropped number «9» and an added reference
  «REQ-9». Authorize the pair with `~ 9 => REQ-9` in the `--expected` file. A list after a
  reference word («los artículos 5, 6 y 7 de la ley») also ends before «de» and «del». Its
  continued items are shown with the word as written («Artículos 6») and compared in the
  singular.
- `integrity.py` reads a list of numbers separated only by spaces («80 443») as one number with
  digit groups. By default a rewrite that separates them shows a change (FAIL); with
  `--normalize-numbers`, a rewrite that joins them («80443») is a WARN ("regrouped"), so read
  that line.
- A unit of check 4b is the unit right after the number. In «de 6 a 12 meses» only «12» has a
  unit, so a rewrite «de 6 meses a 12 meses» shows a WARN for the unit added to «6».
- `integrity.py` cannot authorize what an orientation sentence repeats from elsewhere in the
  set: add those items to the `--expected` file. A number written as a word is not compared
  with a figure.
- No script shows a change of punctuation after a lead. In cell mode, where a cell changes both
  its punctuation and its order, the units of `sweep.py` and `sidebyside.py` do not line up
  with the statements: a word can show as dropped in one unit and added in another. The
  independent check reads each cell in cell mode as a whole.
- No script finds an omitted subject with two candidates, a «su» with two owners, a mood that
  changed, or a resolved ambiguity. `sweep.py` finds some changed force words and added words;
  reading finds the rest.
- The rules of `sweep.py` that name a family of words (`expira`, `suprimir`, `mientras`,
  `no-dropped`) accept any word of the family as kept, so a swap inside the family («expira»
  written «caduca», «suprimir» written «eliminar», «sin» written «no») gives no candidate. The
  side-by-side reading is the check.
- `lint.py` decides whether a document uses uppercase keywords from a fixed list; it does not
  read the `--keywords` file of `integrity.py`. It judges first use and acronyms within one
  file; on a chunk, a term defined in an earlier chunk is reported as used before its
  definition. It reads a version after a lowercase product name («openssl 3.0») as a decimal
  point; check the mixed-convention lines by reading them.
- The sentence splitter splits after an initial that follows a word other than a listed joiner
  or verb of authorship («Lo envió J. Ruiz.» gives two sentences), and does not split after
  «Cía.» before a capitalized word. Read the long-sentence and staccato candidates near
  initials and abbreviations.
- `merge.py` joins the parts of a document with mixed line endings (LF and CRLF) with the line
  break of the first part; the self-test then reports DIFFERS. Compare such a document with
  `cmp` after the merge.
- The syllable count of `metrics.py` follows the spelling; words of other languages get an
  estimate.

## Order of use in a large document set

1. `metrics.py` on the originals: the baseline.
2. `chunk.py` on the originals, if a document is too large for one writer; read the first
   lines of each chunk.
3. Rewrite each chunk at the depth that the owner chose. After each one: `integrity.py`
   (original chunk against its rewrite, with `--expected` for the owner's authorized changes,
   `--names` for the project's names, `--keywords` for the keywords that the set declares, and
   `--normalize-numbers` only where the house rules direct a number format change), and
   `lint.py` on the rewrite.
4. `sweep.py` over the whole set, with the trap list and any project rules; add
   `--with-logic` for text where a change of meaning has a cost. The writer checks every entry
   and corrects the rewrite.
5. `sidebyside.py` for each chunk, for the independent check by a reviewer who did not write
   the rewrite. Then the cold-read check where the depth requires it, and the owner's answers;
   a reviewer reads again any change made after the independent check.
6. `merge.py` to rebuild the documents, then `integrity.py` on the whole documents.
7. `metrics.py --compare` on the originals and the rewrites: the length ratio first, then the
   sentence distribution, the connecting words, the cohesion figure, and the cell lengths.
   Report what was checked and what was not.
