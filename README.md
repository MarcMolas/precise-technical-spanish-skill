# Precise Technical Spanish

A Claude skill that writes, rewrites, and reviews technical Spanish so that each sentence has one reading, and a reader who knows only the stated prerequisites understands each paragraph at the first reading, in as few words as the content needs. In Spanish: «Español Técnico Preciso».

It is for people who write or review Spanish specifications, procedures, runbooks, API references, architecture descriptions, white papers, policies, contracts and tender documents, roadmaps, incident reports, and READMEs, and for readers with Spanish as a second language or who read through translation.

Version 0.2.0. The method is untested on Spanish documents: see [Status and evidence](#status-and-evidence).

## What it does

The skill has 28 rules in four families. Each rule has a stable identifier that findings cite, the same identifiers and subjects as in Precise Technical English, so that findings are comparable between the two skills:

- **P, precision (8 rules, strict):** one name for one thing, a named actor for each action that matters, one referent for each pronoun and possessive, the exact force of each statement (obligation, permission, plan, schedule, claim), exact quantities and logic, the exact word, complete statements, and a clear line between what is known and what is claimed.
- **C, coherence (6 rules):** announce what a block is about before explaining it, introduce each term before its use, follow one thread in an order the reader can follow, go from the known to the new, link each sentence to the one before, and frame lists and dense table cells.
- **L, legibility (7 rules, judgment):** one main idea in each sentence with its condition and its exception, visible logic, economy, verb forms that tell the truth about time (tense and mood), structure that fits the content, a register that fits the document, and wording that a second-language reader or a translation engine reads correctly.
- **M, meaning protection (7 rules, strict, for every rewrite):** no protected item (code, placeholders, numbers, references, requirement keywords, defined terms) is dropped, changed, or invented; no statement or condition is dropped; nothing is added; force and status stay; an ambiguity stays open and becomes a question; names change only where an approved glossary maps them; and a reviewer who did not write the rewrite compares it with the original.

Precision and meaning protection come first, then coherence, then legibility. There is no word list and no numeric limit as a rule. Numbers are signals to look at a sentence, never targets: for example, `lint.py` marks a sentence of more than about 40 words, a mark that is provisional, not calibrated on a Spanish corpus.

A rewrite works at the depth that the owner of the text chooses:

- **Edit** («edición»): words and sentences only.
- **Restructure** («reestructuración»): also the order of sentences and paragraphs within a section, and orientation sentences, labels, and glosses that add no content.
- **Cold-reader rewrite** («reescritura para un lector nuevo»): also introductions and moves between sections, after the owner approves an outline.

**Cell mode** («modo celda») handles dense table cells and list items from restructure depth up: one statement in each sentence inside the cell, in the order of the cell's kind, with each statement still under the status, date, or reference that governs it.

**The owner's facts** («hechos del propietario») settle open questions. Before a question goes to the owner, the skill looks for the answer in the owner's own sources (decision records, cited specifications, code, changelog, history), where the owner gives access, and records each answer with its source. A reading or a term is applied to the text. A fact that supplies a value, an actor, a status, or the support of a claim that the original does not state, or that says that the original is wrong, out of date, or overstated, is a `correction`: the rewrite keeps the original statement, records a finding, and lists the correction for the owner with the wording ready to apply; the owner changes the source.

Each delivery has the Spanish text, a findings table, the open questions, a length line, and a status line in Spanish that says what was checked, what was not, and that the text is AI-assisted. Rule identifiers, depth names, and severities stay in English; the body of each finding and question is in the language of the user.

## What is specific to Spanish

The method is the method of Precise Technical English. What the skill rebuilds for Spanish:

- **The actor behind «se».** Spanish hides who acts with the pasiva refleja («se validará la firma»), the impersonal «se», a passive with no agent, the omitted subject, an infinitive outside a procedure, a nominalization, «hay que», and a «nosotros» with no stated referent. A «se» form is right when the actor is unknown, irrelevant, or everyone. The skill never invents an actor (P2).
- **The referent.** «Su» and «sus» can point to any third person or to «usted»; «lo», «la», «le», «este», «aquel», «el mismo», «dicho», and a relative pronoun can each have two candidates; an omitted subject can too. Gender and number agreement often selects one. With two candidates, the noun is repeated where the facts of the text permit only one; in a rewrite where they permit both, the wording stays and becomes an open question (P3, M5).
- **Force words.** «Puede» can state permission, capability, or possibility; «no puede», prohibition or incapacity; «deber de», supposition or obligation; the future, a plan, a mandate, or a conjecture. «Deberá» and the future of mandate are the normal forms of contracts and tender documents, and they stay as the document uses them. In a rewrite, a form with two live readings is kept and becomes an open question (P4, M4, M5). For requirement keywords, the document's own convention decides; the skill claims no official Spanish version of the RFC 2119 keywords.
- **Mood and tense.** A subjunctive is never turned into an indicative, a compound tense is never flattened, and a future is never turned into a present: each change would turn a hypothesis or a plan into a fact. The gerund uses that the academies' *Guía panhispánica de lenguaje claro y accesible* (2024) advises against are findings; every other gerund is a signal to check the relation it states (L2, L4).
- **Quantity and logic.** The skill checks the words of limits and periods («hasta», «a partir de», «en 5 días» against «dentro de 5 días», «días hábiles» against «días naturales»), «o» against «y/o», the position of «solo» and «no», and «billón», which is 10¹² and not the English "billion" (only the Spanish of the United States also records 10⁹). Double negation is normal Spanish and is never "corrected" (P5).
- **House rules of written Spanish.** The instruction form (infinitive by default; «usted» as the alternative; «tú» as an owner's choice for consumer interface text), the variant (international Spanish by default), the decimal sign and digit grouping, units and their symbols, dates, inclusive language, the safety label scheme, sentence case in headings, and accents on capitals and opening «¿» and «¡». The defaults rest on Real Decreto 2032/2009 on legal units of measurement, the Spanish edition of the SI Brochure, the *Guía panhispánica* (2024), Fundéu notes, and the Spanish style guides of free-software projects; where no source decides, the skill states its own choice and the reason. In a rewrite, a convention changes the original only where the owner's house rules direct it. The details are in [`spanish-conventions.md`](skills/precise-technical-spanish/references/spanish-conventions.md), and the origin and reading status of each position in [`sources-guide.md`](skills/precise-technical-spanish/references/sources-guide.md).

## Scripts

In `skills/precise-technical-spanish/scripts/`, Python 3 standard library only, ported from Precise Technical English with the same command lines:

- `integrity.py` proves that protected content is present, unchanged, and in the same table cell, apart from the differences the owner authorized; it knows English RFC keywords and Spanish uppercase keywords, and it can compare numbers by value when the house rules change their format.
- `sweep.py` lists near-synonym traps and added words, from `traps.tsv` and `traps-logic.tsv`, a seed list not yet revised against a Spanish corpus.
- `sidebyside.py` prepares the pairs for the independent check.
- `metrics.py` measures length, sentence shape, cell length, and cohesion before and after, with the Szigriszt-Pazos index and its INFLESZ band, which measure sentence and word length only.
- `lint.py` lists diagnostics for one file, among them «se» forms, «puede» and «podrá», «deber de», gerunds, «el mismo» and «dicho», «y/o», and chains of «de» complements.
- `chunk.py` and `merge.py` split and rebuild large documents.

They find candidates and prove structure; they do not judge meaning. Usage is in the [scripts README](skills/precise-technical-spanish/scripts/README.md). The unit tests run with `python3 -m unittest discover -s tests -v`.

## What it does not claim

- It is not ASD-STE100 Simplified Technical English or a Spanish version of it, and it claims no conformity with that standard or any other. Where a contract requires ASD-STE100, use the standard with a trained person. See [NOTICE.md](NOTICE.md).
- It is not an official norm of Spanish. On correct Spanish, the works of the RAE and ASALE are the authority.
- It is not a translator. It writes and rewrites Spanish text; it does not translate from another language.
- It does not assess risk. It words safety messages; the facts of each hazard come from the manufacturer or the owner, and a qualified person validates each message.
- It gives no legal advice. When it rewrites a policy, a contract, or a regulatory text, it keeps the terms of law and does not judge their legal effect.
- Its output is AI-assisted. A person who knows the subject must review it before use.
- It does not invent a value, an actor, a term, or a status, and it does not pick one reading of an ambiguous sentence. It keeps the original wording and records the question.

## Install

```bash
git clone https://github.com/MarcMolas/precise-technical-spanish-skill.git
cp -r precise-technical-spanish-skill/skills/precise-technical-spanish ~/.claude/skills/
```

Or as a Claude Code plugin:

```
/plugin marketplace add MarcMolas/precise-technical-spanish-skill
/plugin install precise-technical-spanish@precise-technical-spanish
```

## Use

Ask in Spanish or in English. The skill triggers on its own:

```
Revisa docs/especificacion.md en busca de ambigüedades. No lo reescribas.
```

```
Corrige la sección 3 de este pliego en español técnico preciso: solo palabras y oraciones. Mantén mis términos definidos.
```

```
Reestructura la tabla de estado de docs/hoja-de-ruta.md. Las decisiones están en docs/decisiones/: búscalas ahí antes de preguntarme.
```

```
Rewrite the Spanish runbooks in docs/es/. Build the glossary from their defined terms first and show it to me.
```

## Example

An invented example, for illustration only.

**Before:**

> Se procederá a la renovación de la clave de firma de la pasarela por parte del operador de guardia antes de la fecha de caducidad, debiendo el mismo registrar la operación en el sistema de incidencias. Si la renovación falla, se puede revocar la clave anterior.

**After, at edit depth:**

> El operador de guardia renovará la clave de firma de la pasarela antes de la fecha de caducidad. El operador de guardia deberá registrar la operación en el sistema de incidencias. Si la renovación falla, se puede revocar la clave anterior.

**Open questions for the owner:**

1. (critical, ambiguity) «Se puede revocar la clave anterior»: ¿«se puede» expresa un permiso (alguien está autorizado a revocarla), una capacidad (el sistema permite revocarla) o una posibilidad (puede ocurrir que se revoque)?
2. (major, missing fact) ¿Quién revoca la clave anterior?

The impersonal «se procederá a», with «por parte de» on the nominalization «la renovación», already named the actor, so the actor becomes the subject, and the empty verb «proceder a» with its nominalization becomes the verb «renovar». The future of the original stays a future. The linking gerund «debiendo» and the pronoun «el mismo» become a sentence with its own subject: «el mismo» agrees with one noun only, «el operador de guardia» (every other noun before it is feminine), so that noun is the subject of the new sentence, and «deberá» keeps the obligation. The «se puede» stays in the text, because only the owner knows whether it grants a permission, states a capability, or states a possibility, and who acts.

## Status and evidence

Version 0.2.0.

This method comes from Precise Technical English, a skill by the same author, which replaced a controlled-language skill after a test on English documents. Precise Technical Spanish has not yet been tested on a corpus of Spanish documents. The signals in its files (sentence length, cell length, length ratios) are provisional, not calibrated for Spanish.

This version was written and checked by AI agents. No person has reviewed it so far.

## History

This repository first held Simplified Technical Spanish 0.1.0, a controlled Spanish modeled on ASD-STE100, with fixed sentence limits, a closed set of verb forms, a closed list of connectors, and a preferred-verb list. It was removed because its English counterpart was replaced after a test on English documents. Precise Technical Spanish 0.2.0 replaces it. The researched material of 0.1.0 on the conventions of written Spanish and on its sources is kept, checked again, in [`spanish-conventions.md`](skills/precise-technical-spanish/references/spanish-conventions.md) and [`sources-guide.md`](skills/precise-technical-spanish/references/sources-guide.md). Its vocabulary lists survive as guidance for new text only.

## En español

Español Técnico Preciso es una *skill* de Claude para redactar, reescribir y revisar texto técnico en español: cada oración con una sola lectura, el actor de cada acción, el referente de cada «su» y la fuerza exacta de «puede» y «deberá». No usa una lista cerrada de palabras ni límites numéricos. Ante una ambigüedad, no elige una lectura: conserva el texto original y formula una pregunta al propietario del texto. Es la versión 0.2.0 y aún no se ha probado con documentos en español. La han escrito y comprobado agentes de IA, y ninguna persona la ha revisado todavía.

## Attribution

Precise Technical Spanish is an independent method, adapted to Spanish from Precise Technical English by the same author (MIT). It takes one meaning for each word and one name for each thing from controlled languages such as ASD-STE100 Simplified Technical English, plain and direct sentences from plain-language guidelines, and the force of requirement keywords from RFC 2119 and RFC 8174. "ASD-STE100" is a registered trademark of ASD, the Aerospace, Security and Defence Industries Association of Europe. This repository contains no part of that standard and makes no claim of compliance with it. The sources of the Spanish conventions, and what each one supplies, are in [NOTICE.md](NOTICE.md). The structure of the skill follows the authoring conventions of the rampstackco/claude-skills catalog (MIT).

## License

MIT © Marc Molas, [marc@mintid.net](mailto:marc@mintid.net)
