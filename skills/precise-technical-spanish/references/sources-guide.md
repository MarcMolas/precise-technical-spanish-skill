# Sources guide

Where each position of Precise Technical Spanish comes from, and how it was read. Read this file before you tell a user that a position rests on an authority, and before you call a word or a structure incorrect Spanish.

The method of this skill is the method of Precise Technical English, adapted to Spanish. The conventions of written Spanish come from the works listed below. No academy, standard body, or author has reviewed or endorsed this skill.

## What the skill takes from a source

Every source is paraphrased. No sentence, clause, rule statement, example, definition, or word list of any source appears in this skill. What does appear from the sources is limited to:

- titles of works and standards;
- the signal words PELIGRO, ADVERTENCIA, PRECAUCIÓN, ATENCIÓN, and NOTA;
- unit symbols and the forms of numbers that the units regulation prescribes;
- single words or set expressions of at most three words, each named with its source, that are the subject of a source's position or an alternative that the source recommends (for example «deber de», «con base en», «admitir»);
- the constants of the Szigriszt-Pazos formula (206.835 and 62.3) and the names and limits of the INFLESZ bands, which `scripts/metrics.py` applies.

The examples are written for this repository.

---

## Relation to Precise Technical English

Precise Technical English 1.0.0 is a skill by the same author, under the MIT license (public repository `MarcMolas/precise-technical-english-skill`, commit `fda6338`). This skill takes from it:

- the method and its goal: a reader who knows only the stated prerequisites understands each sentence and each paragraph at the first reading, with no word list and no numeric limit as a rule;
- the four rule families, P (precision), C (coherence), L (legibility), and M (meaning protection), with the same identifiers and the same subjects, so that findings are comparable between the two skills;
- the three depths of a rewrite (edit, restructure, cold-reader rewrite), cell mode, the owner's facts, open questions and term questions, the independent check, the cold-read check, the paragraph map, the workflow for a large document set, severities, and the findings table;
- the scripts, ported to Spanish with the same file names, command lines, and exit codes.

What this skill rebuilds for Spanish: how Spanish hides an actor (P2), the sources of two readings of a referent (P3), the Spanish forms of force (P4), quantity and logic words (P5), connecting words (L2), the verb forms and what each one states (L4), the instruction form (L5, L6), readers with Spanish as a second language (L7), the changes that a Spanish rewrite makes without noticing (M rules), and the conventions in [Spanish conventions](spanish-conventions.md). The method is untested in Spanish.

## Relation to ASD-STE100

ASD-STE100 Simplified Technical English is a standard of ASD, the Aerospace, Security and Defence Industries Association of Europe, maintained by the STE Maintenance Group. "ASD-STE100" is a registered trademark of ASD, used here only to describe how this skill relates to the standard.

This skill shares with ASD-STE100 general ideas of controlled language only: one meaning for each word, and one name for each thing. It contains no rule, no dictionary entry, and no example of the standard, and it makes no claim of conformity with it. Version 0.1.0 of this repository was a controlled Spanish modeled on ASD-STE100; version 0.2.0 replaces it.

Correction to 0.1.0: one place in 0.1.0 gave the ASD-STE100 dictionary as 875 approved words. The figure of 875 belongs to the general vocabulary of the 2003 STS paper (read in `sources/`). Gobbi (2014) gives 860 entries for Issue 6 of ASD-STE100; no figure for the current issue was verified, so this guide states none.

## Common background

These practices are background to the method, as the notice of Precise Technical English names them. They were not read for this skill, and no position in it is attributed to them.

- Plain-language guidelines in general.
- RFC 2119 and RFC 8174, on requirement keywords. This skill imposes no Spanish translation of the keywords and claims no official Spanish version of them ([P4](precision-rules.md#p4-exact-force)).
- EARS, the Easy Approach to Requirements Syntax.

---

## How a position was read

| Label | Meaning |
|---|---|
| Read | Read in this session, in `sources/` or on the publisher's own site, with the page, the section, or the year of the note |
| Through Fundéu | A position of the RAE and ASALE, read in a Fundéu note that reports it, on fundeu.es; the academy's own page was not read |
| Search summary | Known only from search summaries of a page that could not be opened (rae.es and dle.rae.es refuse automated clients). Check the entry at the source before you quote it or call a use an error |
| Not read | Paid or not obtained; known from its title, a table of contents, a sample, or secondary descriptions, as the row says |
| Own choice | A decision of this skill, with its reason. Report a departure as a departure from the house rules or from this skill's guidance, never as incorrect Spanish |
| PTE | Taken from Precise Technical English 1.0.0 |

---

## Positions carried over from 0.1.0

A rule of 0.1.0 that 0.2.0 drops (the sentence, paragraph, and noun-group limits, the closed set of verb forms, the five periphrases, the closed list of connectors, the bans on the gerund, the subjunctive, and the semicolon, and the word-count conventions) has no row here. Where an observation of a dropped rule survives as a convention, a signal, or a note in a rule, the row says where it lives now.

| Position | Where it lives in 0.2.0 | Origin | How it was read |
|---|---|---|---|
| One name for one thing; one meaning for each name | P1, P6 | PTE. ETS rules 1.3, 1.12, 1.15 make the same demand. | PTE: repository at commit `fda6338`. ETS: thesis in `sources/` |
| The project glossary decides the technical terms | Glossary (SKILL.md); [Spanish conventions](spanish-conventions.md#9-the-glossary), section 9 | PTE. ETS leaves technical nouns and verbs to national or company practice (Gobbi 2014, p. 103). | Read |
| International Spanish by default; one variant for the set | Spanish conventions, sections 1 and 4; L7 | Own choice. ETS leaves the spelling variation between Iberian and American Spanish unregulated and asks for consistency (Gobbi 2014, p. 103). | Read |
| The regional neutrality table | Spanish conventions, section 4 | Own choice. Two rows changed in 0.2.0: "mobile phone" and "push a button" now go to the glossary. | |
| Anglicisms and false friends in three levels | Spanish conventions, section 5; L7 for new text | DPD and DLE (search summary, or through Fundéu, as each row says); Fundéu; own choice | See the next table |
| Preferred verbs, shorter words, nominalization rewrites | Spanish conventions, section 6, as guidance for new text only; L3, P2 | Own choice. Rows that folded verbs of different meaning were dropped or split in 0.2.0. Guía 2024, pp. 35 and 79 (nominalizations and verb-and-noun periphrases); European Commission booklet, tip 6, p. 8. | Read |
| Inclusive language: options, and the default for new text | Spanish conventions, section 7; M6 in a rewrite | Guía 2024, pp. 89 to 93. The ban on slashed doublets is an own choice (they cannot be read aloud, and they complicate translation). | Read |
| Instruction form: infinitive by default, usted as the alternative | Spanish conventions, section 1; L5, L6 | Own choice. ETS (rule 5.4) and STS use the infinitive. RAE guidance on the infinitive for a generic reader. The usted imperative: LibreOffice, GNOME (8.2.1), ArchWiki style guides. | ETS, STS, style guides: read. RAE guidance: search summary |
| «deber de» for obligation | P4 | DPD, 2nd edition: no longer censured; «deber» preferred for obligation | Through Fundéu (2025) |
| «el mismo» as a pronoun; «el mismo», «aquel», and other references to distant expressions create indeterminacy and ambiguity | P3; Spanish conventions, section 5 | DPD, 2nd edition, and NGLE; Guía 2024, p. 121 | DPD, NGLE: through Fundéu (2026). Guía: read in `sources/` |
| The gerund: the correct uses (among them simultaneity, manner, and «estar» + gerundio) and the uses advised against (posteriority that is not immediate, the gerund that specifies a noun, the linking gerund) | L4 | Guía 2024, pp. 79 to 82 | Read in `sources/` |
| The passive with «ser» is correct but rigid; the pasiva refleja is the more natural form; no agent complement with the pasiva refleja, and an active sentence when the agent must appear | P2 | Guía 2024, pp. 99 to 101 | Read in `sources/` |
| The future subjunctive, the impersonal imperative («notifíquese»), and the future of obligation in legal and administrative text | P4; M4 | Guía 2024, p. 38, recommends replacing them with current forms; this skill treats that advice as a decision for the house rules, never a change that a rewrite makes on its own, and keeps «deberá» and the future of mandate where a document uses them (own choice, after PTE, M4) | Read in `sources/` |
| Spanish signs and accents | Spanish conventions, section 3 | Guía 2024, p. 155 (accents on capitals) and p. 158 (opening signs). ETS rule 1.16 (correct spelling). | Read |
| Sentence case in headings; no title case | Spanish conventions, section 3 | Style guides of LibreOffice, GNOME (8.4.1.1), Mozilla (es), and the ArchWiki. The Wikipedia *Manual de estilo* asks for the same in the titles of article sections (section «Títulos de las secciones»). No academy text read for this skill governs document headings. | Read in `sources/` |
| «y/o» | Spanish conventions, section 3; P5 | DPD: a calque, usually unnecessary. 0.2.0 adds that «y/o» has one reading and stays in a rewrite (own choice, P5). | DPD: search summary |
| Numbers and units | Spanish conventions, section 2 | Real Decreto 2032/2009, annex, chapter III (1.1 to 1.7, 2.6 to 2.10) and chapter IV (note d, the litre). SI Brochure, 5.2, 5.4.3, 5.4.4, 5.4.7. Fundéu (2025) on the decimal sign and the Ortografía. | Read |
| Decimal comma by default | Spanish conventions, sections 1 and 2 | Own choice, after the preference of the Real Decreto (2.8) | Read |
| Safety label schemes | Spanish conventions, section 8 | Default: own choice; in 0.1.0 it carried the two levels of ASD-STE100 into Spanish, which 0.2.0 no longer claims. ETS rule 7.4 (Gobbi 2014, p. 141). ISO 3864-2: only a sample of the 2004 edition with its 2011 amendment, seen in the research for 0.1.0. ANSI Z535: secondary descriptions. | ETS: read. ISO, ANSI: not read |
| Writing a safety message: the command or condition first, the risk and its consequence, the message before the step | [Text types](text-types.md) | ETS rules 7.1 to 7.3, 7.5, and 4.5 | Read |
| A note informs and never instructs | [Text types](text-types.md) | ETS rule 7.6 | Read |
| One instruction in each step; the condition before the command; the result after the step | [Text types](text-types.md); L1, L5 | PTE. ETS rules 5.2, 5.3. | Read |
| Vertical lists for parallel items | L5, C6 | PTE. ETS rule 4.3. | Read |
| No telegraphic style | P7 | PTE. ETS rule 4.2. | Read |
| Long noun groups and chains of «de» complements | L7, as a signal, not a limit | PTE (noun stacks). The three-noun limit of 0.1.0 is dropped. | |
| Status line on every delivery | SKILL.md | PTE. The 0.1.0 wording, which named ASD-STE100, is replaced. | |

---

## Origins of positions added in 0.2.0

One row for each position that 0.2.0 adds, and for each attribution that 0.2.0 verified again or corrected. Rows from other files of the skill are added below the rows of [Spanish conventions](spanish-conventions.md).

| Position | Where it lives (file, rule) | Origin | How it was read |
|---|---|---|---|
| Conventions are house rules; in a rewrite they change the original only where the house rules direct it; a format change to a number, a unit, a date, or a name is authorized through the `--expected` file or `integrity.py --normalize-numbers` | spanish-conventions.md, "How these conventions bind"; M1, M6 | PTE (house rules, M1, M6); own choice for the Spanish settings | PTE: read |
| A missing accent or opening sign is corrected outside protected content; an accent that selects between two words is an open question | spanish-conventions.md, "How these conventions bind"; M5 | Own choice | |
| «Tú» is a legitimate owner's choice for consumer interface text | spanish-conventions.md, section 1; L6 | Mozilla style guides for Firefox (es) and its support site use «tú» | Read in `sources/` |
| The GNOME guide keeps the infinitive for menus, dialog boxes, and buttons, and asks for the third-person imperative in instructions | spanish-conventions.md, section 1 | GNOME Spanish team, 2006, 8.2.1 | Read in `sources/` |
| Default date format; ISO 8601 where the set uses it; 24-hour times with the time zone | spanish-conventions.md, section 1; P5 | Own choice: a date in figures with slashes has two readings for a mixed readership | |
| The decimal sign in common use by country; the Ortografía recommends the point and keeps the comma valid; the apostrophe is not valid | spanish-conventions.md, section 2 | Ortografía (2010) and DPD, 2nd edition, through Fundéu (2025-08-26) | Through Fundéu |
| One number format in a table column | spanish-conventions.md, section 2 | Real Decreto 2032/2009, chapter III, 2.9; SI Brochure, 5.4.4 | Read |
| Some fields do not group digits (technical drawing, financial documents, codes read by a computer) | spanish-conventions.md, section 2 | SI Brochure, 5.4.4 | Read |
| Identifiers, versions, ports, and years take no grouping; a value in code keeps its form | spanish-conventions.md, section 2; M1 | Own choice, from M1 | |
| A point that groups thousands («1.500») has two readings for an international reader | spanish-conventions.md, section 2; P5 | Own choice | |
| A space before currency symbols, as before %, citing the Ortografía | spanish-conventions.md, section 2 | Fundéu (2025-04-04) | Read on fundeu.es |
| «Billón» is 10¹²; in the Spanish of the United States the academic dictionary records it as 10⁹ | spanish-conventions.md, sections 2 and 5; P5 | DPD and DLE through Fundéu (2022-04-26). 0.1.0 cited a Fundéu note of 2026; this session did not find it, and cites the 2022 note instead. | Through Fundéu |
| The meaning of "billion" depends on the language; avoid «ppb» and «ppt» | spanish-conventions.md, section 2 | SI Brochure, 5.4.7 | Read |
| The plural of an acronym is invariable in writing; an acronym in capitals takes no accent | spanish-conventions.md, section 3 | ArchWiki Spanish style page; for the plural, the page cites the Ortografía (2010) | ArchWiki: read in `sources/`. The Ortografía itself: not read |
| Headings from English "-ing" forms take an infinitive or a noun | spanish-conventions.md, section 3 | Style guides of Mozilla (es-ES), GNOME (8.2.7), LibreOffice, and the ArchWiki | Read in `sources/` |
| Days, months, and adjectives of nationality in lowercase | spanish-conventions.md, section 3 | Style guides of LibreOffice and GNOME (8.4.1.2) | Read in `sources/` |
| «Noun + a + infinitive» is avoided in documentation | spanish-conventions.md, section 3 | GNOME Spanish team, 2006, 8.2.8 | Read in `sources/` |
| An explicit «usted» is not needed in every sentence | spanish-conventions.md, section 3 | LibreOffice style guide | Read in `sources/` |
| An unadapted foreign word in marked type, usually italics | spanish-conventions.md, section 3 | Guía 2024, p. 164 | Read |
| Promote the Spanish word when it has the same meaning as the foreign one | spanish-conventions.md, section 5; L7 | Guía 2024, pp. 162 to 163 | Read |
| The semicolon and parentheses are signals, not bans | spanish-conventions.md, section 3; L1, P4, P5 | Own choice, after PTE | |
| In a rewrite, an anglicism licenses no swap; a word with two readings in context is an open question | spanish-conventions.md, section 5; P6, M5, M6 | Own choice, after PTE | |
| «a nivel de»: admissible for a height or a rank, not advisable for «en» or «con respecto a» | spanish-conventions.md, section 5 | DPD through Fundéu (2021-04-27). 0.1.0 had it from a search summary only. | Through Fundéu |
| «en base a»: admissible, other phrases preferred; «con base en» adequate; «con base a» not appropriate | spanish-conventions.md, section 5 | DPD, 2nd edition, through Fundéu (2025-04-18); Guía 2024, p. 40. Corrects 0.1.0, which said that the DPD prefers «con base en». | Through Fundéu; Guía read |
| «severo» is not a synonym of «grave» | spanish-conventions.md, section 5 | DPD through Fundéu (2021-08-11). 0.1.0 had it from a search summary only. | Through Fundéu |
| «eventualmente» means 'uncertainly or by chance' | spanish-conventions.md, section 5 | DLE through Fundéu (2024-02-28). The DPD censure: search summary. | Through Fundéu; search summary |
| «aplicar», intransitive senses added to the DLE in December 2019 | spanish-conventions.md, section 5 | DLE through Fundéu (2020-01-24) | Through Fundéu |
| «chequear» and «checar» are recorded in the DLE and the Diccionario de americanismos | spanish-conventions.md, section 5 | Fundéu consultation (2011-09-14) | Through Fundéu |
| «remover» in the senses of moving a thing away and removing a person from a post | spanish-conventions.md, section 5 | Fundéu (2023-08-22); DPD: search summary | Read on fundeu.es; search summary |
| «soportar» and «soporte» as false friends of "support" | spanish-conventions.md, section 5 | Fundéu (2011-11-04) | Read on fundeu.es |
| «resetear» is close to «reiniciar»; 0.2.0 adds that it has two readings (restart, reset to factory settings) | spanish-conventions.md, section 5; P6 | Fundéu consultation (2024-12-06); the two readings are an own observation | Read on fundeu.es |
| «testar» and «testear» are adequate; «testear» is mostly Southern Cone | spanish-conventions.md, section 5 | Fundéu (2015-12-10) | Read on fundeu.es |
| Each row of the verb list states the difference between its words; rows that folded verbs of different meaning are dropped or split | spanish-conventions.md, section 6 | Own choice, after PTE (P6, near-synonym traps) | |
| «con» also means 'together with', so «mediante» can be the exact word | spanish-conventions.md, section 6; P5 | Own choice | |
| A nominalization hides the actor, and its «de» complement can name the agent or the patient | spanish-conventions.md, section 6; P2 | Guía 2024, p. 35 (ambiguous nominalizations) and p. 101 (nominal passive) | Read |
| A collective role noun can turn a distributive statement into a collective one; dropping the article changes the content | spanish-conventions.md, section 7; P5, M3, M6 | Own observation (distributive reading); Guía 2024, pp. 91 and 93 (non-equivalence, numerals, articles) | Read |
| PRECAUCIÓN in the default scheme also covers loss of data | spanish-conventions.md, section 8 | Own choice, for software and operations documents | |
| A safety label in a rewrite keeps its level; a change of label is a change of force | spanish-conventions.md, section 8; M4 | Own choice, after PTE (M4) | |
| The glossary columns Term, Definition, Do not use, Context, and Status | spanish-conventions.md, section 9; P1 | PTE | Read |
| The Szigriszt-Pazos perspicuity index and its INFLESZ bands, reported as a measure of sentence length and word length only | scripts/metrics.py | Barrio-Cantalejo et al., «Validación de la Escala INFLESZ para evaluar la legibilidad de los textos dirigidos a pacientes», *Anales del Sistema Sanitario de Navarra*, 2008, 31(2). The article prints the formula with a misplaced parenthesis; the script applies 206.835 − 62.3 × syllables per word − words per sentence, the reading that keeps an ordinary text on the scale of 0 to 100. The band limits come from the same article; the band to which a limit value belongs is the script's own reading. | Read on recyt.fecyt.es |

---

## Sources

Reading status as of 2026-12-06. Page numbers are printed page numbers.

1. Precise Technical English 1.0.0. Repository `MarcMolas/precise-technical-english-skill`, commit `fda6338`. MIT. Read.
2. Gobbi, Ilaria. *Español Técnico Simplificado*. PhD thesis, Alma Mater Studiorum Università di Bologna, 2014. DOI 10.6092/unibo/amsdottorato/6681. The guide in Spanish is on pages 97 to 257, the rule list on pages 105 to 109. A prototype: 59 rules in 8 sections, and a dictionary. Read in `sources/`.
3. Ruiz Cascales, Remedios, and Richard F. E. Sutcliffe. "A Specification and Validating Parser for Simplified Technical Spanish". EAMT Workshop, Budapest, 2003. ACL Anthology 2003.eamt-1.15. Its abstract gives 36 rules and a general vocabulary of 875 words; the body mentions 39 rules in nine sections. Built on the 1998 issue of AECMA Simplified English and on extracts of an aircraft maintenance manual. Read in `sources/`.
4. Real Academia Española and Asociación de Academias de la Lengua Española. *Guía panhispánica de lenguaje claro y accesible*. Espasa, 2024. Read in `sources/`: pp. 34 to 35, 38, 40, 79 to 82, 89 to 93, 99 to 101, 121, 155, 158, 162 to 164.
5. Real Academia Española and ASALE. *Diccionario panhispánico de dudas*, second edition. rae.es/dpd. Not read at the source: rae.es refuses automated clients. Positions are cited through Fundéu notes or marked as search summaries.
6. Real Academia Española and ASALE. *Diccionario de la lengua española*. dle.rae.es. Not read at the source; cited through Fundéu notes.
7. Real Academia Española and ASALE. *Ortografía de la lengua española*, 2010. Only a 31-page prepublication extract (index and sample) is in `sources/`. Its positions are cited through Fundéu notes or through a style guide that cites it.
8. Fundación del Español Urgente (FundéuRAE). Notes read on fundeu.es in this session: «deber» and «deber de» with an infinitive (2025-09-19); the decimal sign (2025-08-26); the space before % and other symbols (2025-04-04); «con base en» and «en base a» (2025-04-18); «el mismo» and «la misma» (2026-10-21); «resetear», consultation (2024-12-06); «eventualmente» (2024-02-28); «remover» (2023-08-22); English "billion" and «billón» (2022-04-26); «severo» and «grave» (2021-08-11); «a nivel de» (2021-04-27); «aplicar» (2020-01-24); «testar» and «testear» (2015-12-10); «soporte» and «soportar» (2011-11-04); «checar» and «chequear», consultation (2011-09-14).
9. Spain. Real Decreto 2032/2009, de 30 de diciembre, por el que se establecen las unidades legales de medida. BOE-A-2010-927, consolidated text. Annex, chapters III and IV. Read in `sources/`.
10. Centro Español de Metrología. *El Sistema Internacional de Unidades (SI)*, 9th edition, Spanish edition, 2019, a translation of the BIPM brochure. Read in `sources/`: sections 5.2, 5.4.3, 5.4.4, 5.4.7.
11. European Commission, Directorate-General for Translation. *Cómo escribir con claridad*. Publications Office of the European Union, 2012. DOI 10.2782/54330. Read in `sources/`.
12. Spanish style guides of software projects, read in `sources/`: GNOME Spanish team, *Localización de GNOME al español* (2006, chapter 8 extract); The Document Foundation, *Guía de traducción y estilo de LibreOffice en español*; ArchWiki Spanish translation team, style page; Mozilla localization style guides (es-ES; Firefox, es; support site, es). Wikipedia en español, *Manual de estilo*, read in `sources/` for the sentence case of section titles.
13. ISO 3864-2, *Graphical symbols, Safety colours and safety signs, Part 2: Design principles for product safety labels*. Paid. Only a sample of the 2004 edition with its 2011 amendment was seen, in the research for 0.1.0. Not read for 0.2.0.
14. ANSI Z535.4, *Product safety signs and labels*. Paid. Not read; known from secondary descriptions.
15. ISO 24495-1:2023, *Plain language, Part 1: Governing principles and guidelines*; Spanish adoption UNE-ISO 24495-1:2024. Paid. Only the table of contents was read, for 0.1.0. No position of 0.2.0 rests on it.
16. *ASD-STE100, Simplified Technical English*. ASD. Not read for 0.2.0. Named only to describe the relation above.
17. Barrio-Cantalejo et al. «Validación de la Escala INFLESZ para evaluar la legibilidad de los textos dirigidos a pacientes». *Anales del Sistema Sanitario de Navarra*, 2008, 31(2). Read on recyt.fecyt.es, for the formula and the bands that `scripts/metrics.py` applies.

## Not used as a basis

- **UNE 153101 EX, Lectura Fácil.** It serves readers with reading or cognitive difficulties, with different rules and a different goal. A trained reader of technical text needs exact terms, not an easy-to-read adaptation. Paid and not read.
- **Plain-language guides for administrative text** (the Ayuntamiento de Madrid presentation, the manual of the Ciudad de Buenos Aires, and the guide of the Departamento Nacional de Planeación of Colombia, in `sources/`). Consulted as background for 0.1.0. No position rests on them.
- **Machinery Directive 2006/42/EC and Regulation (EU) 2023/1230.** They require instructions and warnings in a language the user understands, but they define no signal words and no writing rules.
- **Real Decreto 485/1997 on safety signs.** It gives "atención, precaución" as the meaning of the color yellow on signs. It has no hierarchy of signal words for manuals.
- **The ETS dictionary and the STS word list.** Not reused, for copyright and because neither is maintained.
- **IEC/IEEE 82079-1 and ISO 20607,** on instructions for use. Paid and not read.
- **Other controlled-language and pre-editing studies in `sources/`** (Ramírez Polo, 2012; Fernández Vivanco and Bustos Gisbert, 2025; Madina, González-Dios, and Siegel, 2024). Background on controlled Spanish. No position rests on them.
