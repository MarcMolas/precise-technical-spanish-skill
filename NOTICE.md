# Notice

This notice explains how this repository relates to ASD-STE100, to Precise Technical English, and to the works on Spanish that it draws on. It is not legal advice.

## An independent method

Precise Technical Spanish is an independent method for technical writing in Spanish. It is the Spanish counterpart of Precise Technical English, a skill by the same author under the MIT license (repository `MarcMolas/precise-technical-english-skill`), and it takes from it the method, the four rule families, the procedures, and the scripts. It shares general ideas of controlled language (one meaning for each word, one name for each thing, full sentences, named actors) that also appear in ASD-STE100 Simplified Technical English, in plain-language guidelines, and in requirement-writing practice such as RFC 2119 and RFC 8174. Its rules, examples, and word lists are written for this repository.

## Not a standard and not a norm of Spanish

No official controlled Spanish equivalent to ASD-STE100 exists, and this repository is not one. The rule set is this skill's own, and it has no official status of any kind. On correct Spanish, the works of the Real Academia Española (RAE) and the Asociación de Academias de la Lengua Española (ASALE) are the authority; on units of measurement, Real Decreto 2032/2009 and the SI Brochure are. Where this repository and one of those sources differ, the source is correct. Before you quote a position that this repository attributes to a source, read it at the source.

## ASD-STE100

ASD-STE100 Simplified Technical English is a standard of ASD, the Aerospace, Security and Defence Industries Association of Europe, maintained by the STE Maintenance Group (STEMG). "ASD-STE100" is a registered trademark of ASD. This repository uses the name only to describe how the method relates to the standard, and it uses no ASD or STEMG logo.

The repository contains no part of the standard: no rules, no dictionary entries, and no examples from it. The skill makes no claim of compliance with ASD-STE100. Version 0.1.0 of this repository was a controlled Spanish modeled on ASD-STE100; version 0.2.0 replaces it and no longer follows the standard's structure.

For aerospace maintenance documentation, or for any contract that requires ASD-STE100, use the standard itself with a person trained in it. The standard is available from the STEMG website, asd-ste100.org.

## No affiliation and no endorsement

None of the bodies or authors named in this notice has reviewed, approved, or endorsed this repository or the skill in it, and the repository is not affiliated with any of them. No permission has been requested from or given by any of them.

## What the repository contains

- The skill: 28 rules in four families (P, C, L, M), with Spanish examples written for this repository; ten reference files, among them the Spanish conventions and a sources guide that gives the origin and the reading status of each position.
- Scripts in Python 3, ported from Precise Technical English, and two seed lists of near-synonym traps and words of logic, written for this repository.
- Unit tests with invented Spanish fixtures.

From its sources, the repository contains only:

- titles of works and standards;
- the signal words PELIGRO, ADVERTENCIA, PRECAUCIÓN, ATENCIÓN, and NOTA;
- unit symbols and the forms of numbers that the units regulation prescribes;
- single words or set expressions of at most three words, each named with its source, that are the subject of a source's position or an alternative that the source recommends (for example «deber de» or «con base en»);
- the constants of the Szigriszt-Pazos formula and the names and limits of the INFLESZ bands, which `metrics.py` applies.

No sentence, clause, rule statement, example, definition, or word list of any source appears in the skill. The [sources guide](skills/precise-technical-spanish/references/sources-guide.md) states the same limits.

**Comparison with the sources.** On 2026-12-06, before publication, the text of the files in this repository (the skill, its scripts and tables, the tests and fixtures, and the root documents) was compared with the text of 24 documents of the private library of sources consulted while the skill was designed. A script lowercased both texts, stripped punctuation and Markdown marks, kept accents, and reported every run of 5 or more consecutive words that appears in both; a second check looked up every quotation of 4 or more words, and a third compared each word list of 10 or more entries in the scripts, the tables, and the tests with the sources, entry by entry and in order. The documents were extracted from PDF with `pdftotext` or read as wikitext or Markdown: Gobbi (2014); Ruiz and Sutcliffe (2003); Ramírez Polo (2012); Fernández Vivanco and Bustos Gisbert (2025); Madina, González-Dios and Siegel (2024); Real Decreto 2032/2009; the Centro Español de Metrología edition of the SI brochure (2019); the RAE-ASALE *Ortografía* (2010, prepublication extract); the RAE-ASALE *Guía panhispánica de lenguaje claro y accesible* (2024); Directive 2006/42/EC and Regulation (EU) 2023/1230; Real Decreto 485/1997; the European Commission's *Cómo escribir con claridad*; the Ayuntamiento de Madrid's *Comunicación Clara*; the *Manual de lenguaje claro* of the Ciudad de Buenos Aires (2024); the Colombian DNP *Guía de lenguaje claro* (2015); the GNOME localisation chapter (2006); and the style guides of LibreOffice, Mozilla, ArchWiki and Wikipedia in Spanish. Every one of them was extracted; none had to be left out.

The sources consulted that are not in that library were not compared: the Fundéu notes read on fundeu.es, the INFLESZ validation article read on recyt.fecyt.es, Precise Technical English, and the works known only through Fundéu notes, search summaries, a sample, or a table of contents (the DPD, the DLE, the NGLE, ISO 3864-2, ANSI Z535, ISO 24495-1). Works that the library lists as not obtained (IEC/IEEE 82079-1, ISO 20607, the Debian notes, and three further papers) were not compared either.

Before the last run, the entries of the word lists in `scripts/diagnostics.py` that hold Spanish demonstratives, articles, and pronouns, which a table of the Gobbi thesis also gives in the standard order of the grammar, were put in alphabetical order. The last run found 180 shared runs of 5 or more words, of which 54 have 6 or more. They are titles of works, laws, and institutions, short fixed phrases of Spanish administrative prose, short phrases of English, and identifiers of laws used as test strings. No example sentence, definition, or table of the sources was found in the files, and no source is quoted; no word list of the scripts, the tables, or the tests has more than four entries in a row in the order of a list of a source. One borderline coincidence remains: one pair of a wordy phrase and its shorter form («con anterioridad a», «antes de»), which is also in two plain-language guides. This is a record of that comparison, not a guarantee: it finds shared wording only, not shared ideas or structure, and it does not replace the rule of this repository that nothing is taken from the sources.

## Sources, their rights status, and what each supplies

**Precise Technical English 1.0.0.** Marc Molas, MIT license. Supplies: the method, the rule identifiers and subjects, the procedures, the output formats, and the scripts that this repository ports.

**Español Técnico Simplificado (ETS).** PhD thesis by Ilaria Gobbi, Alma Mater Studiorum Università di Bologna, 2014, DOI 10.6092/unibo/amsdottorato/6681. No license is stated on the repository record or in the PDF, so this repository treats it as all rights reserved. Supplies: positions that the skill shares (one name for one thing, consistency of variant, the instruction form of a controlled Spanish, the order of a safety message, the split of safety labels by what is at risk), each named by its ETS rule number and paraphrased. The limits and the closed set of verb forms that 0.1.0 took from it are no longer rules.

**Simplified Technical Spanish (STS).** Remedios Ruiz Cascales and Richard F. E. Sutcliffe, "A Specification and Validating Parser for Simplified Technical Spanish", EAMT Workshop, 2003, ACL Anthology 2003.eamt-1.15. Licensed under CC BY-NC-SA 3.0. Supplies: the precedent of a controlled Spanish and its instruction form, in this repository's own words.

**Works of the RAE and ASALE.** The *Guía panhispánica de lenguaje claro y accesible* (2024), the *Diccionario panhispánico de dudas* (DPD), the *Diccionario de la lengua española* (DLE), and the *Ortografía de la lengua española* (2010): all rights reserved. Supply: positions on words and constructions (the passive with «ser» and the pasiva refleja, distant references such as «el mismo», the gerund, archaic forms of legal text, inclusive language, accents and opening signs, foreign words), summarized in this repository's own words, with page numbers for the *Guía*. The DPD, the DLE, and the *Ortografía* were not read at the source; their positions are cited through Fundéu notes or a style guide that reports them, or marked as known only from search summaries.

**Fundéu.** The recommendations of the Fundación del Español Urgente on fundeu.es: CC BY-SA 3.0. Supply: positions on words and on numbers, cited by the date of each note and summarized in this repository's own words.

**Real Decreto 2032/2009, de 30 de diciembre, por el que se establecen las unidades legales de medida.** Spain, Boletín Oficial del Estado, BOE-A-2010-927, https://www.boe.es. The BOE permits reuse with the source cited and without altering the meaning. **El Sistema Internacional de Unidades (SI), 9th edition, Spanish edition, 2019.** Centro Español de Metrología, a translation of the BIPM brochure, whose copyright the BIPM retains. Supply: the conventions for numbers and units, paraphrased, with the sections they come from.

**Spanish style guides of free-software projects.** GNOME (CC BY), LibreOffice (CC BY-SA 3.0), the ArchWiki (GNU FDL 1.3), Mozilla (CC BY-SA 4.0), and Wikipedia en español (CC BY-SA 4.0). Supply: the practice of each project on the instruction form, sentence case in headings, and related conventions, summarized in this repository's own words.

**European Commission, "Cómo escribir con claridad"** (2012; reproduction authorized with the source acknowledged). Cited as giving the same advice on nominalizations.

**Barrio-Cantalejo et al., "Validación de la Escala INFLESZ para evaluar la legibilidad de los textos dirigidos a pacientes",** *Anales del Sistema Sanitario de Navarra*, 2008, 31(2). This repository does not record a license for it and treats it as all rights reserved. Supplies: the constants of the Szigriszt-Pazos formula and the INFLESZ bands that `metrics.py` applies. The sources guide records how the script reads the formula as printed.

**ISO 3864-2 and ANSI Z535.** ISO and ANSI, all rights reserved. Named as alternative schemes of safety labels. Their current editions were not read.

**Other works named.** RFC 2119, RFC 8174, and EARS are background to the method, as in Precise Technical English; no position is attributed to them. The skill also names works it did not use as a basis, among them ISO 24495-1, UNE 153101 EX, plain-language guides for administrative text, the EU machinery legislation, Real Decreto 485/1997, IEC/IEEE 82079-1, and ISO 20607.

## Positions known from secondary reports

Some positions attributed to the DPD and the DLE rest on Fundéu notes that report them, and a few rest only on search summaries, because the pages of the RAE could not be read at the source. The sources guide labels each one, and the skill tells the user to check the entry before quoting it or calling a use an error.

## AI-assisted output

The STEMG position paper ["ASD-STE100 Simplified Technical English and Artificial Intelligence (AI)"](https://www.asd-europe.org/news-media/publications/asd-position-papers/asd-ste100-simplified-technical-english-and-artificial-intelligence-ai/) concerns STE, not this method. Its principle is adopted here all the same: an AI tool can assist the writing and the checking, but it does not replace human oversight, and content should say when it is AI-assisted.

Every text that this skill produces is AI-assisted. A person who knows the subject must review it before use. Every delivery of the skill ends with a status line, in Spanish, that says what was checked, what was not, and that the text is AI-assisted. Where your own rules or your customers require it, label such content as AI-assisted.

The skill itself is AI-assisted too. Version 0.2.0 was written and checked by AI agents, and no person has reviewed it so far. It has not yet been tested on a corpus of Spanish documents.

## Safety messages

The skill words warnings and cautions. It does not assess risk. The facts of each hazard and its consequences must come from the manufacturer or the owner of the content, and the skill asks for them instead of inventing them. The label scheme must follow the standard that applies to the product. A qualified person must validate every safety message before use.

## No warranty and no compliance claim

This repository is provided without any warranty of correctness or completeness, as the [LICENSE](LICENSE) states. Neither the skill nor its output is a statement that any text complies with any standard, regulation, contract, or academy recommendation. Where compliance matters, a qualified person must check the output against the documents that apply.

## For rights holders

If you hold rights in any work named here and you have a concern about any material in this repository, open an issue in this repository. The maintainers will reply, and they will correct or remove the material promptly.

## Not legal advice

This notice is not legal advice, and the skill gives none. When the skill rewrites a policy, terms, a contract, or a regulatory text, it keeps the terms of law and does not judge their legal effect. If you need to know what you may do with any of the works named here, read their terms or ask their owners.
