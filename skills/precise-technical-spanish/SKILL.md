---
name: precise-technical-spanish
description: "Write, rewrite, and review Spanish technical text that a reader who knows only the stated prerequisites understands at the first reading. Strict about precision, coherent above the sentence, balanced about legibility, with no word list and no numeric limit as a rule. A rewrite keeps the meaning at the depth the owner chooses (edit, restructure, or cold-reader rewrite), and each ambiguity becomes an open question. Use for español técnico preciso, precise technical Spanish, Spanish technical writing, redacción técnica clara y precisa, haz que esto no sea ambiguo, revisa esta especificación, reescribe este documento técnico, pliego de prescripciones técnicas, memoria técnica, hoja de ruta, manual, procedimiento, or instrucciones, lenguaje controlado, lenguaje técnico claro, readers with Spanish as a second language, and translation-ready Spanish; also when the user pastes Spanish technical text and asks to make it clearer, more precise, or easier to follow. It is not an ASD-STE100 compliance tool."
license: MIT
metadata:
  version: "0.2.0"
---

# Precise Technical Spanish

Precise Technical Spanish («Español Técnico Preciso») is a way to write and review technical text in Spanish so that each sentence has one reading, and the reader gets that reading the first time, in as few words as the content needs. Its goal above the sentence: a reader who knows only the stated prerequisites and the text read so far understands each paragraph at the first reading, without going back and without reading ahead.

The method is strict about precision, asks for coherence above the sentence, and uses judgment about legibility. It has no fixed word list and no numeric limit as a rule; numbers are diagnostics, never targets. All tenses, moods, and connecting words of standard Spanish are available; the subjunctive, the compound tenses, the gerund, and the semicolon are not banned.

**Status of this skill.** Precise Technical Spanish is the Spanish counterpart of Precise Technical English 1.0.0, a skill by the same author. Precise Technical English replaced a controlled-language skill after a test on English documents; this skill takes its method, its rule identifiers, its procedures, and its scripts, and rebuilds for Spanish each part that depends on the language. This version, 0.2.0, was written and checked by AI agents. It has not yet been tried on a Spanish corpus, and no person has reviewed it; its numeric signals are provisional. It replaces version 0.1.0 of this repository, a controlled Spanish modeled on ASD-STE100. Like the English skill, it takes one meaning for each word and one name for each thing from controlled languages such as ASD-STE100 Simplified Technical English, plain sentences from plain-language guidelines, keyword force from RFC 2119 and RFC 8174, and requirement patterns from EARS. It does not use the rules or the dictionary of ASD-STE100 and claims no compliance with any standard; where a contract requires ASD-STE100, use the standard with a trained person. "ASD-STE100" is a registered trademark of ASD. No academy, standard body, or author has reviewed or endorsed this skill; the [sources guide](references/sources-guide.md) says where each position comes from and how it was read. All text that this skill produces is AI-assisted, and a person who knows the subject must review it before use.

## Terms used in this skill

This table defines the words that the rest of the skill uses in a fixed sense. The process terms are English identifiers in every delivery; where a Spanish deliverable needs a gloss, the table gives it.

| Term | Meaning |
|---|---|
| Original | The existing text before a rewrite |
| Rewrite | Any change to existing text, from one word to a document set; also the changed text |
| Depth | How far a rewrite can go: `edit` («edición»), `restructure` («reestructuración»), or `cold-reader rewrite` («reescritura para un lector nuevo»); the owner chooses |
| Block | A heading, paragraph, list item, table row, or code block |
| Owner | The person responsible for the content, who answers open questions and approves the glossary and the depth |
| Writer | The person or agent who writes new text or a rewrite |
| Reviewer | A person or agent who reads text that someone else wrote and reports findings |
| Prerequisites | What the reader is assumed to know; stated by the owner, or assumed and said |
| Glossary | The set's names with their definitions, including status words, abbreviations, and names not to use |
| House rules | The set's own conventions: style guide, status words, keyword convention, instruction form, variant of Spanish, decimal sign and digit grouping, date format, safety label scheme, inclusive-language directive, fixed sentences ([Spanish conventions](references/spanish-conventions.md)) |
| Conventions line | The line at the top of a delivery of new text that names the conventions applied and says which ones are defaults of this skill ([Spanish conventions](references/spanish-conventions.md#how-these-conventions-bind)) |
| Protected content | What M1 lists; its form and presence stay in a rewrite. A number is protected as written, with its decimal sign and its digit grouping |
| Orientation sentence | A sentence that says what a block is about. With a frame (the count or idea of an enumeration), a label («Estado:»), and a gloss (a short definition at first use), an addition a rewrite permits; it adds no content |
| Lead | The words at the start of a group that govern the statements after them (in Spanish text, *lead* in italics, glossed once as «elemento rector»): a status lead, a dated lead («Decidido el <fecha>:»), a topic lead with a colon, a scope phrase («Solo para <X>:»), or a requirement keyword; also an element at the end of a group that governs it backward, such as a closing reference ([M4](references/meaning-protection.md#an-element-that-governs-from-the-end)) |
| Cell mode | «Modo celda»: the procedure for a table cell or list item that holds more than one statement, from restructure depth up ([cell mode](references/coherence-rules.md#cell-mode)) |
| Discourse pass | The first step: the point of each section and paragraph in one line, and their order checked |
| Paragraph map | One line for each paragraph: its point, and what changed in its order ([paragraph map](references/coherence-rules.md#the-paragraph-map)) |
| Cold-read check | A reading by a reviewer who knows only the prerequisites and the text |
| Finding | One problem, with its rule identifier and severity |
| Open question | «Pregunta abierta»: a question only the owner can answer: an ambiguity with its readings, a missing fact, or a term question |
| Owner's fact | «Hecho del propietario»: an answer to an open question or a term question, from the owner or from a source of the owner that states it, recorded with its number, kind (reading, term, or correction), and source; a rewrite applies only readings and terms ([the owner's facts](references/meaning-protection.md#the-owners-facts)) |
| Term question | A question about a name or an unexpanded abbreviation; delivered with the glossary additions |
| Near-synonym trap | A word pair that looks interchangeable and is not; see the [trap list](references/near-synonym-traps.md) |
| Status line | The last line of every delivery, in Spanish: the depth, what was checked and how, what was not, and that the text is AI-assisted |

---

## When to use

- Writing, rewriting, or reviewing any type in the table of [text types](#text-types), in Spanish: a «procedimiento», a «manual», «instrucciones», a «pliego de prescripciones técnicas», a «memoria técnica», a «hoja de ruta», a README, an API reference, a policy
- Restructuring a document whose paragraphs read as collections of sentences
- Preparing Spanish text for readers with Spanish as a second language, for readers in several Spanish-speaking countries, or for translation
- Building or enforcing the glossary of a document set, or rewriting a large set with two or more writers

## When not to use

- Text in a language other than Spanish: for English, use the counterpart skill, Precise Technical English. Translation between languages: this skill writes and reviews Spanish text, and prepares it for a translator; it does not translate. Documentation planning, layout, and citation style.
- A statement of compliance with ASD-STE100, or text under a contract that requires a controlled language. No controlled Spanish of that kind is claimed here.
- Copy whose purpose is to persuade rather than inform (advertising, brand voice). A white paper or the argued part of a «memoria técnica» that makes a case with evidence is in scope.
- Easy-to-read adaptation for readers with reading or cognitive difficulties (Lectura Fácil): different readers, different rules.
- Legal advice: the skill keeps the terms, conditions, and exceptions of a policy, a contract, or a tender document and does not judge their legal effect.
- Checking technical accuracy: the skill changes the wording, never the facts, and does not verify a value.
- Replacing the owner, or the review by a person who knows the subject.

---

## Required inputs

The work needs these inputs; the rule after the list covers a missing one.

- **The text, or the facts for new text,** with the source of each figure. The skill changes the wording, never the facts.
- **The text type** of each part ([text types](references/text-types.md)).
- **The reader and the prerequisites:** field, role, whether Spanish is their second language, the countries where they read, and what they already know.
- **For a rewrite: the depth.** If the owner does not choose, use edit and say so.
- **The glossary,** or the defined terms to build it from, each entry a candidate.
- **The house rules** ([Spanish conventions](references/spanish-conventions.md#1-the-settings-and-their-defaults)). For each setting with no owner's choice, new text uses the default and the conventions line names it; a rewrite keeps the original's choice.
  - The instruction form of procedures: default the infinitive («Reiniciar el servicio.»); the usted imperative or, for consumer interface text, «tú» where the house rules choose them.
  - The variant: default international Spanish.
  - The decimal sign and the digit grouping: default the decimal comma («0,75 kW») and a space for numbers of five or more digits («12 500»).
  - The date format: default day in figures, month in words, year in figures («6 de diciembre de 2026»); ISO 8601 where the set uses it.
  - The safety label scheme: default ADVERTENCIA, PRECAUCIÓN, NOTA ([safety label schemes](references/spanish-conventions.md#8-safety-label-schemes)).
  - The inclusive-language directive: the owner's policy; the default for new text is in [inclusive language](references/spanish-conventions.md#7-inclusive-language).
  - The keyword convention: no default. The document decides: English RFC 2119 and RFC 8174 keywords kept in English uppercase, Spanish keywords that the document declares («DEBE», «NO DEBE», «DEBERÍA», «PUEDE», …), or none ([P4](references/precision-rules.md#p4-exact-force)). This skill imposes no translation of the RFC keywords.
  - The status words, the style guide, and the fixed sentences of record.
- **The owner's recorded facts and answers,** or a channel to the owner, and access to the owner's primary sources where the owner gives it (decision records, cited specifications, code, changelog, version history).
- **For a rewrite: what the text is for.** Normative, contractual, safety, or regulatory text, tender documents, and claims to investors, customers, or a contracting authority, need the independent check (M7) at every depth.

**When a fact is missing.** For new text, if the text cannot be written without the fact and the user can answer, ask before drafting. For a rewrite or a review, do not stop: deliver the complete work, keep the original wording where a fact is missing, and record each missing fact and each ambiguity as an open question. Never invent a value, an actor, a term, or a status.

---

## The rules

There are four groups of rules, each with stable identifiers that findings cite: P (precision), C (coherence), L (legibility), and M (meaning protection). The identifiers and the subjects are those of Precise Technical English, so that findings are comparable between the two skills; the forms that each rule watches are Spanish. The full rules, with reasons and examples, are in [precision rules](references/precision-rules.md), [coherence rules](references/coherence-rules.md), [legibility rules](references/legibility-rules.md), and [meaning protection](references/meaning-protection.md); their checks are in the [review checklist](references/review-checklist.md).

### P: Precision (strict)

| Id | Rule | In one line |
|---|---|---|
| P1 | One name for one thing | One glossary name for each thing, role, state, and action, everywhere; no synonym for style; defined terms, status words, parameter names, and identifiers are never paraphrased; the gender and number forms of a term are the same name. |
| P2 | Name the actor | Name who does each action that matters; a pasiva refleja, an impersonal «se», a passive without an agent, an omitted subject, an infinitive outside a procedure, a nominalization, «hay que», or a «nosotros» with no stated referent hides the actor, and is right when the actor is unknown, irrelevant, or everyone; never invent an actor. |
| P3 | One referent | Each pronoun, possessive («su», «sus»), clitic, demonstrative, «el mismo», «dicho», relative, apposition, and omitted subject has exactly one possible antecedent; agreement that selects one candidate makes it exact; with two candidates, repeat the noun. |
| P4 | Exact force | Each statement shows its kind (obligation, prohibition, permission, recommendation, capability, possibility, fact, plan, schedule, assumption, claim); «puede», «no puede», «deber de», and the future do not leave two readings open; each keyword follows the document's convention and has its subject and scope. |
| P5 | Exact quantity and logic | Units; bounds that say which side is included («hasta», «desde», «entre … y», «antes de»); time limits with their start and their kind of day; one reading for «solo», «todos», «cada», «no», «o»; conditions attached to their statement; one decimal sign in a document. |
| P6 | The exact word | The right meaning and only that meaning; no easier near-synonym, idiom, metaphor, colloquial word, regional word in new text, false friend in its English sense, intensifier, or empty hedge. |
| P7 | Complete statements | No telegraphic prose (a dropped article or verb, a participle without its auxiliary) that leaves force, tense, or actor open; a fragment with one reading is fine; comparisons name both sides; lists are parallel. |
| P8 | State what is known | Fact, requirement, assumption, and opinion kept apart; each figure of performance or cost with its source or status; an unconfirmed claim stated as one, not in the conditional of rumor. |

### C: Coherence (above the sentence)

| Id | Rule | In one line |
|---|---|---|
| C1 | Announce, then explain | Each document, section, and paragraph opens with its subject and its point; tables and long lists have a lead-in when their heading and header row do not already say what the rows are. |
| C2 | Introduce before use | Each term, actor, and abbreviation is introduced at or before its first use, or is a prerequisite; forward references are marked. |
| C3 | One thread, in an order the reader can follow | One topic for each paragraph, one order principle, no interleaved threads, sections in the order a new reader needs. |
| C4 | From the known to the new | Each sentence starts from what is established and puts the new information toward its end; in Spanish, a subject placed after its verb often does this without a passive. |
| C5 | Link each sentence to what came before | A repeated term, a pronoun with one referent, an omitted subject with one candidate, or a true connecting word; an unlinked sentence is linked or moved, never deleted. |
| C6 | Frame lists, sequences, and dense items | Enumerations announced, parallel, and closed, with a count only when the original states it or each item is one thing of the class named; a dense cell or item in a fixed order with separated segments, through cell mode from restructure depth up. |

### L: Legibility (judgment)

| Id | Rule | In one line |
|---|---|---|
| L1 | One main idea in each sentence, with everything that belongs to it | Conditions, exceptions, reasons, and leads stay with their clause; split different keywords, conditions, or actors, and chains of clauses joined by semicolons, «y», or gerunds, also inside cells. |
| L2 | Keep the logic visible | Use the connecting words that carry the reasoning; the list is open, and a subordinate clause, also with the subjunctive, is often the most precise form; a word with two readings («como», «mientras», «cuando», «siempre que») or a gerund is used only where one reading is left. |
| L3 | Economy | The fewest words that keep the meaning and the links; no empty verb with a noun («proceder a», «llevar a cabo»), announcing frame, or long compound preposition; orientation is not waste; a rewrite that grows states why. |
| L4 | Verb forms that tell the truth about time | The tense and mood that state the real time, status, and mood: plans with status words, history in the past, behavior in the present, hypotheses in the conditional or the subjunctive; a subjunctive is never made indicative, a compound tense never flattened, a future never made present. |
| L5 | Structure that fits the content | Steps for sequences, lists or tables for parallel items, the precondition before the command, the stop condition («hasta que») after it. |
| L6 | Register that fits the document | Procedures in one instruction form (infinitive or usted, by house rule), specifications regular, white papers argued, policies, contracts, and tender documents in their terms of law and with their «deberá». |
| L7 | Write for readers with Spanish as a second language and for translation | Standard words before rare ones when both are exact; in new text, international Spanish when the house rules name no variant (in a rewrite, a regional word stays, and a change is a term question); no idioms or opaque set phrases; an established Spanish term before an unadapted anglicism in new text; chains of «de» complements and of adverbs in «-mente» are signals. |

### M: Meaning protection (strict, for every rewrite)

| Id | Rule | In one line |
|---|---|---|
| M1 | Protected content stays identical | No code, identifier, placeholder, number as written (decimal sign and digit grouping included), date, reference, keyword, quotation, defined term, link, or referenced structure is dropped, changed, or invented. |
| M2 | Drop nothing | Every statement, condition, exception, qualifier, and reference of the original is in the rewrite: in the same block at edit depth, in the same section above it. |
| M3 | Add nothing | No actor, cause, time order, restriction, obligation, permission, example, or value beyond the original and the owner's recorded facts of kind reading or term, and no changed article, grammatical number, or place of a negation; the exceptions are orientation that adds no content and a fragment completed within its limits. |
| M4 | Keep the force and the status | Each statement keeps its kind (P4), and the mood and tense that carry it; each keyword and lead keeps its scope, also across a change of punctuation; «deberá» and the future of mandate stay as the document uses them. |
| M5 | Do not resolve an ambiguity by a guess | Keep a wording as open as the original, and record an open question; only a source that states the fact settles it. |
| M6 | Do not rename | Keep the original's name at that place unless the owner-approved glossary maps it; otherwise record a term question. An inclusive-language rewrite of a role name is a rename. |
| M7 | An independent check | A reviewer who did not write the rewrite compares it with the original, where a change of meaning has a cost and from restructure depth up. |

### How the groups rank

- **P and M come first, and are strict.** Each P violation is a finding; what only the owner can fix becomes an open question. Only the owner can change what a text means: when a P fix would need a guess, M wins.
- **C comes before L.** Orientation is not waste, and a correct order matters more than a sentence shape. A C rule applies only as far as the depth permits; beyond that, it is a finding with a proposed order.
- **L rules need judgment.** Between two L rules, choose what a careful reader of this text type finds easier: the logic followed in one reading, each condition and exception with its statement, the fewest words. Never settle a conflict with a word count.

---

## The depth of a rewrite

The depth says what a rewrite can change. Each depth permits everything of the row above it; the full table is in [meaning protection](references/meaning-protection.md#the-m-rules-by-depth).

| Depth | The writer can also change | The writer cannot change |
|---|---|---|
| edit | Words and punctuation inside sentences; splitting and joining sentences; a chain inside a cell or item becomes sentences in the same cell, when each statement already has its subject and verb and no word is added | The order of sentences and paragraphs; no sentence is added |
| restructure | The order of sentences and paragraphs within a section; splitting and merging paragraphs; orientation sentences, frames, labels, and glosses from the document set; cell mode for a cell or item with more than one statement; a running list as a vertical list where the house rules permit | Headings and section numbers; numbered items; table rows and columns; identifiers; content does not move between sections; nothing is removed |
| cold-reader rewrite | An introduction, an overview, a glossary section; content moved between sections; sections reordered | Nothing of this row before the owner approves an outline |

At every depth: an order that carries meaning (steps, precedence, chronology, numbered requirements) is not reordered, also inside a cell, and when in doubt, record a question; each orientation sentence, frame, label, and gloss adds no content and is listed with its source, while a connecting word stays under M3; each reorder is read for an implied time order, cause, or referent of a pronoun, a definite noun phrase, or an omitted subject (M3, P3).

---

## Text types

Precision, register, and the default order of information differ by text type. A document often mixes types (a «pliego de prescripciones técnicas» with a justification section, a «memoria técnica» with a roadmap table): classify each part.

| Type | Precision there | Register |
|---|---|---|
| Procedure, runbook, work instruction («procedimiento», «instrucción técnica», «manual de operación») | One action in each step, precondition first, stop condition after its command, result after, safety message before its step | One instruction form for the set (infinitive by default, or usted), short |
| Specification and requirement («especificación de requisitos», «pliego de prescripciones técnicas») | One requirement in each sentence, with its keyword or force word, its subject, its condition; normative text apart from notes | Exact, regular |
| Reference and architecture description («documento de arquitectura», the descriptive part of a «memoria técnica») | Behavior, the component that acts (not hidden by a «se» form), data and its component, failure behavior, what is not covered | Descriptive, third person, present |
| White paper, concept paper, proposal («libro blanco», «propuesta técnica», the argued part of a «memoria técnica») | Claim, evidence, limit; facts apart from plans and opinion | Argued, connected |
| Policy, terms, and regulatory text («contrato», «pliego de cláusulas administrativas particulares», «política de privacidad») | Terms of law, «deberá», and the future of mandate as used; conditions, exceptions, who decides; time limits with their start event and kind of day | Formal |
| Roadmap, status report, changelog, decision record («hoja de ruta», «informe de estado», «registro de cambios», «acta») | Status words, absolute dates, past and plan apart; agreements in the words agreed | Compact; cells can be fragments |
| README and guide («guía de inicio», «manual de usuario») | What it is, prerequisites, exact commands, expected output, honest status | Direct; one form of address |
| API and interface documentation | Types, defaults, units, ranges, errors with their codes; numbers in code keep the format of the code | Regular reference form, present |
| Test, acceptance, and verification text («plan de pruebas», «protocolo de pruebas») | Environment, steps, expected result, pass and fail criteria, the requirement identifier verified | Steps in the instruction form, exact results |
| User-interface text and messages | One fixed wording for each message, the user's next action, protected placeholders, a full phrase for each grammatical number | Short, consistent, one form of address |
| Incident report and postmortem («informe de incidente») | Absolute times with their time zone, known apart from assumed, causes with evidence, owned and dated actions | Factual, blameless |

Each type has a default order of information for C3 (a white paper section: claim, why it matters, evidence, limit); the [text types](references/text-types.md) file gives the orders, the defects, and examples.

---

## Workflows

Each workflow starts with the [discourse pass](references/coherence-rules.md#the-discourse-pass) and then runs the sentence pass; the [review checklist](references/review-checklist.md) follows the same order.

### 1. Write new text

1. **Collect the facts,** and ask for each fact that the text cannot be written without.
2. **State the reader and the prerequisites,** fix the names from the glossary, and fix the house rules; add each new name with its definition as a candidate, and take the default of [Spanish conventions](references/spanish-conventions.md) for each setting that the owner leaves open.
3. **Run the discourse pass:** the point of each section and paragraph in one line, in an order that introduces each thing before its use (C1 to C6).
4. **Draft** in that order, in the structure and register of the text type (L5, L6), with a form of one reading for each force (P4).
5. **Check P, then L,** with the checklist and `lint.py`.
6. **Deliver** the conventions line, the text, glossary additions and term questions, open questions, and the status line.

### 2. Rewrite existing text

1. **Confirm the depth, the reader, and the prerequisites.** Without an owner's choice, use edit and say so.
2. **Read the whole original** before you change a block, and note the text type of each part.
3. **List the terms and the protected content:** glossary mappings, house rules (keyword convention, instruction form, decimal sign, label scheme), leads and their scope, and each order that carries meaning.
4. **Run the discourse pass:** the point of each section and paragraph in one line; each thing used before its introduction, each dependence on later text, each interleaved thread. At cold-reader depth, get the owner's approval of an outline first.
5. **Act on the C findings as the depth permits.** At edit depth, record them with a proposed order. Above it, reorder, frame, and add orientation within the [limits of the depth](#the-depth-of-a-rewrite), list each addition with its source, and record each order change in the paragraph map.
6. **Run the sentence pass block by block under M1 to M6:** P, then L. A sentence with no finding stays as it is. From restructure depth up, take each cell or item with more than one statement through [cell mode](references/coherence-rules.md#cell-mode). Before an open question goes to the owner, look for its answer in the owner's sources; record each answer as an [owner's fact](references/meaning-protection.md#the-owners-facts), run the affected blocks again with the reading and term facts, and list each correction for the owner.
7. **Compare the rewrite with the original,** by block at edit depth and by section above it: added words ([trap list](references/near-synonym-traps.md#words-that-a-rewrite-adds)), [the changes that a Spanish rewrite makes without noticing](references/meaning-protection.md#what-a-spanish-rewrite-adds-or-changes-without-noticing) (mood, tense, article, number, a named actor for a «se» form, a noun for «su» or an omitted subject), what each reorder implies, and statements outside the scope of their keyword or lead.
8. **Check protected content** with `integrity.py` and the `--expected` file, with `--keywords` when the document declares its own keywords and with `--normalize-numbers` only when the house rules direct a number format change; run `sweep.py` on the document. Without the scripts, check by hand and say so.
9. **Check the length** (L3) with `metrics.py --compare` against the length signal in the diagnostics.
10. **Get the [independent check](references/meaning-protection.md#the-independent-check-block-by-block) (M7)** from restructure depth up, and wherever a change of meaning has a cost; without a second reviewer, the status line says so.
11. **Run the [cold-read check](references/coherence-rules.md#the-cold-read-check)** from restructure depth up, correct each mismatch with the paragraph map, and get each correction read again.
12. **Deliver** (see output formats).

### 3. Review without rewriting

1. **Identify** the text type, the reader, the prerequisites, the glossary, and the house rules.
2. **Run the discourse pass,** and record each C finding with a proposed order.
3. **Check each block against the P rules and then the L rules.**
4. **Record every finding;** where the fix needs a fact that only the owner has, record an open question.
5. **Deliver** (see output formats). Rewrite in full only on request.

### 4. Large document set

Two or more writers rewrite the set under a coordinator, who assigns the chunks. Keep the order: no text changes after its last independent reading. [Meaning protection](references/meaning-protection.md#workflow-for-a-large-document-set) gives the reason and the script for each step.

1. Build the glossary from the documents' own defined terms; the owner approves it and chooses the depth, the reader, and the prerequisites.
2. Find the house rules that the set already has (variant, keyword convention, instruction form, label scheme, decimal sign and digit grouping, inclusive-language directive, status words), and treat them as protected.
3. Run a pilot on two documents of different text types, for example a «pliego de prescripciones técnicas» and a «memoria técnica», after a baseline with `metrics.py`.
4. Split large documents only at structure boundaries (`chunk.py`).
5. Give each writer the context of the neighboring chunks for cross-references, and for a chunk that opens with an omitted subject or a «dicho».
6. Rewrite each chunk: discourse pass, then sentence pass, at the chosen depth.
7. Check each chunk mechanically for protected content (`integrity.py`, with `--keywords` and `--normalize-numbers` as the house rules require).
8. Sweep the whole set for near-synonym traps and added words, and correct the entries (`sweep.py`).
9. Check each chunk side by side, by a reviewer who did not write it (`sidebyside.py`).
10. Run the cold-read check, from restructure depth up.
11. Settle the open questions with the owner's facts, from the owner's sources first; apply the reading and term facts across all chunks, and list the corrections for the owner.
12. Get each change made after the independent check read again by a reviewer.
13. Rebuild the documents (`merge.py`) and run `integrity.py` on each one.
14. Measure before and after, length ratio first (`metrics.py --compare`).
15. Report what was checked and what was not.

---

## Diagnostics, not limits

These signals say where to look; none is an error by itself. Decide under the rules, and record a finding only when a rule is broken. The figures are provisional, not calibrated: the English figures do not carry over, because Spanish needs more words for the same content (articles, and «de» complements where English stacks nouns), and the Spanish ones wait for a pilot on a Spanish corpus.

- A sentence over about 40 words, or with three or more semicolons or four or more clauses joined by «y».
- A paragraph, list item, or table cell much longer than its neighbors; a cell over about 45 words, a chain of semicolons, or nested parentheses in a cell; for text made of cells, read cell lengths and segments, not sentence statistics.
- In cell mode: a sentence over about 35 words inside a cell, read after the groups that M4 keeps together are set aside; a cell more than about 15% longer than its original (repeated leads and subjects, and glosses, are the legitimate causes: state which); a lead repeated three or more times in one cell; a cell that was only re-punctuated (the same order, no lead moved, and sentences that are pieces of the old chain: a group with no finite verb, or an omitted subject with no single candidate).
- A rewrite more than about 10% longer than its original, without the added orientation (state the cause), or more than about 25% shorter (check M2); a section more than about 1.25 times or less than about 0.75 times its original. Do not pad or cut text to move the ratio.
- A mean sentence length under about 18 words in descriptive prose, or a run of five or more sentences under 10 words (over-splitting), or a mean over about 30 (chains).
- A sentence that starts with «Esto», «Ello», «Eso», «Este» or «Esta» + a verb, «Dicho» + a noun, or «El mismo»; a «su», a «dicho», «el mismo», or «el citado» anywhere; a sentence that shares no term, pronoun, or connecting word with the one before it (C5).
- An abbreviation or a term used before its definition; a reference to a later section (C2).
- «puede», «podrá», «podría», «no puede»; «deber de»; lowercase «debe», «deberá», or «debería» beside requirement keywords; «hay que» and «se ha de», and «tiene que» or «ha de» with no stated subject; «varios», «algunos», «pronto», «adecuado», «suficiente», «según sea necesario», «etc.».
- A «se» form or a passive in a requirement; a gerund, also one that opens a sentence (read the relation it states); «y/o».
- Two names with the same head noun («clave de firma», «clave de firmado»); a chain of four or more «de» complements; two or more adverbs in «-mente» close together.
- Two conventions in one document: both decimal signs, a number such as «1.500» whose format has two readings, both forms of a doublet («periodo», «período»), two words of a regional pair; a «?» or «!» without its opening sign; an acronym with a plural «s».
- In a rewrite: more «después», «entonces», «por tanto», «solo», «debe», «puede», or «siempre» than in the original; a present where the original has a future, an indicative where it has a subjunctive, a simple past where it has a compound one; a named actor where it has a «se» form; a changed article, grammatical number, or number format.

A readability score measures length, not clarity; never report it as evidence. `metrics.py` reports the Szigriszt-Pazos index with its INFLESZ band as a measure of word and sentence length only.

`lint.py` lists candidates in these categories, in this order: `long-sentence`, `chain`, `staccato`, `initial-pronoun`, `ambiguous-modal`, `deber-de`, `obligation-without-actor`, `gerund`, `vague`, `intensifier-hedge`, `filler`, `noun-for-verb`, `mismo-dicho`, `y-o`, `de-chain`, `mente-chain`, `opening-mark`, `acronym`, `acronym-plural`, `used-before-defined`, `forward-reference`, `unlinked-sentence`, `mixed-convention`, `term-variant`, `passive`, `se-passive`, `estar-gerund`; the last three are for information only. `metrics.py` counts most of the same signals per 1,000 words. No script detects an omitted subject with two candidates, a change of mood or tense between original and rewrite, a head-noun pair, or a long cell compared with its neighbors: read for them yourself.

---

## Failure patterns

Each failure that the rules prevent, with the rules that prevent it. The method has not yet been tried on a Spanish corpus: the patterns below are those seen in English that hold in any language, and the Spanish forms that the rule files teach.

- **Over-splitting:** a condition, an exception, or a keyword's scope ends up in another sentence (L1, M2, M4).
- **The rewrite that is a third longer** (L3).
- **The controlled-Spanish staccato:** short sentences, a subject repeated in each, no subjunctive, no compound tense, no gerund, connectors from a fixed list; conditions, relations, and statuses are lost on the way (L1, L2, L4, M3, M4).
- **The easier near-synonym:** «cubre» as «incluye», «verificar» as «revisar», «vence» as «debe» (P6, M4).
- **The preferred verb swapped in for an exact one:** a word list for new text applied to a rewrite, or two verbs of different meaning folded into one («verificar» and «revisar» into «comprobar») (P6, M6).
- **Synonyms for elegance:** «el servidor… el equipo… la máquina… dicho sistema» for one machine (P1).
- **The invented actor** for a «se» form, a passive, an infinitive, «hay que», or a «nosotros» (P2, M3).
- **The noun guessed for «su», for a relative, or for an omitted subject** with two candidates (P3, M3, M5).
- **«Puede» resolved by a guess:** written as «podrá», «es capaz de», or «es posible que»; «no puede» written as «no debe»; «deber de» written as «debe» (P4, M4, M5).
- **The force words treated as one:** «debe», «deberá», «tiene que», and «debería» swapped; the «deberá» of a tender document turned into an infinitive step with no actor (P4, M4, L6).
- **The subjunctive turned into an indicative:** a hypothesis, a condition, or an expected event becomes a fact («que tenga» to «que tiene», «si fallara» to «si falla») (L4, M3, M4).
- **The future turned into a present:** a plan becomes a fact; and **the compound past flattened** into a simple past (P4, L4, M4).
- **The conditional of rumor turned into a fact:** «se habría debido» becomes «se debió» (P8, M4).
- **The added «después», «entonces», «por tanto», «solo», «debe», or «puede»** (M3).
- **The changed article or number, the moved «no» or «solo»:** «el disco» becomes «un disco», «los registros» becomes «el registro», «no exige que cifre» becomes «exige que no cifre» (M3, P5).
- **«Hasta» rewritten as «antes de»,** or a bound that loses its included side (P5, M3).
- **The double negation "corrected":** «no se registra ninguna petición» is normal Spanish with one reading (P5).
- **The changed decimal sign or digit grouping:** «1.500» becomes «1500», or «2,5» becomes «2.5», with no house rule and no authorization (M1).
- **The plan written as a fact** (P4, P8, L4).
- **The keyword that lost its scope** in a split (P4, M4).
- **The split that left a statement outside its lead,** or cut a closing reference from a statement it supports (L1, M4).
- **The lead repeated at every sentence** of a cell, where a group or a moved lead reads better (M4, L3).
- **One name for two things, or two names for one thing** (P1, M6).
- **The inclusive-language rename** that no house rule directs: «los usuarios» becomes «las personas usuarias» (M6).
- **The anglicism or the regional word swapped in a rewrite** without a term question, and **the false friend in its English sense** («eventualmente» for "finally", «actualmente» for "actually") (P6, M6).
- **The accent added that picks a reading** between two words that both fit («como» and «cómo») (M5).
- **The resolved ambiguity:** one reading picked, nothing recorded, or taken from a pattern that does not state the fact (M5).
- **The correction applied by the rewrite:** a value, an actor, a status, or a source that an owner's fact supplies, or an out-of-date statement, written into the rewrite instead of listed for the owner (M3).
- **The paragraph that is a collection of sentences** (C1, C3, C5).
- **The term used before it is introduced** (C2).
- **The point at the end** (C1).
- **The orientation sentence that adds a claim** (C1, M3).
- **The reorder that implies a cause** or a time order that the original does not state, or that changes the subject of the next sentence's omitted subject (C3, C4, M3, P3).
- **The chain left unread because "the structure is protected"** (L1, C6).
- **The telegraphic cell turned into six sentences** (P7, L3, L5).
- **The dense cell left unchanged because one boundary of scope is uncertain;** keep that group as worded with an open question, and segment the rest (C6, M4, M5).
- **The cell that was only re-punctuated,** with no order and no subjects (C6, L1).
- **The frame that counts segments, not things** (C6, M3).
- **The completed fragment** that turns a plan into a fact, chooses a tense or a mood that the cell leaves open, or takes a subject that the cell does not make the only candidate (P7, M3).
- **The table lead-in that repeats the header row** (C1, L3).
- **Every document made to sound like a procedure** (L2, L6), and **two instruction forms in one procedure** (L6).
- **The readability score used as proof.**
- **The renamed defined term** (P1, M1, M6).
- **Hedges and intensifiers** without a number: «prácticamente», «notablemente», «muy» (P6).
- **A value invented to fill a gap:** «varios» becomes «tres» (P5, M3).
- **A check by the writer of the rewrite** (M7).
- **The checklist line or the tool that becomes a rule:** a count or a check written as an order drives the wording (the split made because a list said "split", the gerund removed because a tool listed it, the keyword left out because a tool counted it).

---

## Output formats

**Language of a delivery.** Identifiers stay English everywhere: rule identifiers (P4), depth names, severities (critical, major, minor), kinds of open question (ambiguity, missing fact, term question), kinds of owner's fact (reading, term, correction), and question and fact numbers (Q3, F1). The body of each finding, question, and fact is in the language of the user. For a Spanish-speaking user, the section names, the table headers, and the length line are Spanish too, with a decimal comma: «Hallazgos», «Preguntas abiertas para el propietario», «Adiciones al glosario y preguntas de término», «Correcciones para el propietario», «Mapa de párrafos», «Orientación añadida, con su fuente», and «Longitud: original 88 palabras, reescritura 86 palabras, razón 0,98», as in the [worked example](references/example-rewrite.md). In Spanish text, the process term *lead* stays in italics, with the gloss «elemento rector» at its first use, and a sentence is an «oración». The delivered technical text is always Spanish, and so is the status line.

**New text.** Deliver, in this order: the conventions line, which names each convention applied and says which ones are defaults of this skill («Convenciones aplicadas (por defecto, sin indicación del propietario): instrucciones en infinitivo; español internacional; coma decimal; espacio como separador de millares; fechas con el mes en letra; esquema de etiquetas ADVERTENCIA, PRECAUCIÓN y NOTA.»); the text; glossary additions and term questions; open questions; the status line.

**Rewrite.** Deliver, in this order:

1. The rewritten text, complete.
2. The depth, and from restructure depth up, the paragraph map and the list of added orientation sentences, frames, labels, and glosses, each with its source.
3. The findings table (below): every critical and major finding, every change from an owner's fact, every correction, and every finding that became an open question (one row with the question's number; the detail is only in the question). Minor findings are counted by rule, with at most ten representative rows.
4. Glossary additions and term questions.
5. Open questions for the owner (below); the facts file, when facts were recorded; and the corrections for the owner, each with the wording ready to apply.
6. The length line: «Longitud: original N palabras, reescritura M palabras, razón R» for a Spanish-speaking user, with a decimal comma ("Length: original N words, rewrite M words, ratio R" otherwise); from restructure depth up, also the ratio without the added orientation, which the growth signal uses; in cell mode, also the words that repeated leads and subjects add, apart from the orientation words.
7. The status line.

**Review.** Deliver a summary (text type, reader, findings by group and severity), the findings table with every finding and "Proposed text or resolution" («Texto propuesto o resolución») as its last column, the open questions, and the status line.

**Findings table.** The example is for a Spanish-speaking user: the headers are Spanish, and the rule identifier and the severity stay English.

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 1 | P5 | major | «Reintentar la subida varias veces.» | No indica el número de intentos | Se mantiene; Q2 |

**Severity.** These definitions apply to every finding, including the changes of meaning that the independent check reports.

| Severity | Meaning |
|---|---|
| critical | The change or the defect alters whether an action is required, forbidden, or permitted, who acts, a value, a security property, or a right. A dropped or added condition or exception that changes one of these is critical, and so is an added wrong figure that a reader acts on. |
| major | A bound that is not stated; a term or a status that is not defined or is used in two senses; a factual claim without support; a qualifier lost or added that does not change what a reader must do; a wrong count in a frame that no reader acts on. |
| minor | A legibility defect, redundant wording, or a connecting word that does not alter what a careful reader does. |

For a defect of the original, grade an ambiguity by the worst reading that the text permits. A contradiction between two statements about an actor, a value, an obligation, or a status is critical.

An L or C finding is minor unless it gives a sentence two readings; then record it under the P rule it breaks.

**Open questions** («preguntas abiertas»). Number them, critical first, each with its severity and its kind, in the template of its kind:

- Ambiguity: the location; the original, quoted; the readings, each as a full sentence; what depends on the answer; the wording for each reading, ready to apply.
- Missing fact: the location; the original, quoted; the fact that is needed and what depends on it; the wording with a marked placeholder. The answer is a correction (below), and this wording, with the placeholder filled in, is the wording that the owner can apply.
- Term question: the location; the name or names, quoted; the question; the glossary entry for each answer. A term question is numbered with the open questions and delivered with the glossary additions.

**Owner's facts.** Each fact is recorded with its number (F1), the question it answers, its unit, its kind, the fact, and its source ([the owner's facts](references/meaning-protection.md#the-owners-facts)). A rewrite applies a fact of kind reading (which of two readings the original has) or term (the meaning of a term or an abbreviation), and cites it in the finding. A fact that supplies a value, an actor, a status, or the support of a claim that the original does not state, or that says that the original is wrong, out of date, or overstated, is a `correction`: the rewrite keeps the original statement, records a finding, and lists the correction for the owner with the wording ready to apply; the owner changes the source. An answer to a missing-fact question is therefore a correction, and the wording of its template, with the placeholder filled in, is the wording that the owner can apply. In new text, written from the owner's facts, the facts are the content, and this limit does not apply.

**Status line.** Close every delivery with one short line, in Spanish: the depth, what was checked and how, what was not, and that the text is AI-assisted, with no claim of compliance. Example:

> Estado: profundidad `restructure`; comprobado por el autor de la reescritura con las reglas P, C, L y M1 a M6 de Español Técnico Preciso; contenido protegido comparado con `integrity.py` (correcto); comprobación independiente (M7) y lectura en frío aún no hechas. Texto asistido por IA: una persona que conozca el tema debe revisarlo antes de usarlo.

---

## If required data is unavailable

When an input from outside the skill is missing or cannot be checked, apply the rule in [required inputs](#required-inputs) and state the gap: the input, what you could confirm, and the parts of the work it affects. A vague word with no known value stays as an open question, never a plausible number; with no glossary, the names used are candidates; with no house rules, new text uses the defaults of [Spanish conventions](references/spanish-conventions.md) and names them, and a rewrite keeps the original's conventions; without the scripts, say which checks were done by hand. Work that states its gap is a full answer.

---

## Reference files and scripts

The reference files hold the full rules, the examples, and the checks; the scripts support the rewrite workflow and the large document set workflow.

- [`precision-rules.md`](references/precision-rules.md): P1 to P8 in full, with examples, including the table of the Spanish forms of each kind of force. Read it before you write or judge a requirement, a «puede», a «deber de», a future, a bound, or a «su».
- [`coherence-rules.md`](references/coherence-rules.md): C1 to C6, cell mode, the discourse pass, the paragraph map, and the cold-read check. Read it at the start of every workflow and before a cell in cell mode.
- [`legibility-rules.md`](references/legibility-rules.md): L1 to L7, with weak, over-corrected, and balanced examples, the connecting words with two readings, and the table of what each verb form states. Read it before you split, join, or change a verb form.
- [`meaning-protection.md`](references/meaning-protection.md): the M rules by depth, M1 to M7, the changes that a Spanish rewrite makes without noticing, open questions, the owner's facts, the independent check, and the large document set workflow. Read it before every rewrite.
- [`near-synonym-traps.md`](references/near-synonym-traps.md): the Spanish trap list, the false friends of English, and the words that a rewrite adds. Read it when a word replaces another, and before a sweep.
- [`text-types.md`](references/text-types.md): for each text type, the Spanish documents it covers, the order of information, typical defects, and an example. Read it when you classify a document or a part.
- [`spanish-conventions.md`](references/spanish-conventions.md): the house-rule settings and their defaults (instruction form, variant, decimal sign, dates, safety label schemes, inclusive language), numbers and units, orthography, regional neutrality, anglicisms, vocabulary for new text, and the glossary. Read it before new text, and before a rewrite that meets a number, a unit, a date, a safety label, a regional word, an anglicism, or a role name.
- [`sources-guide.md`](references/sources-guide.md): where each position comes from and how it was read. Read it before you tell a user that a position rests on an authority, or call a use incorrect Spanish.
- [`review-checklist.md`](references/review-checklist.md): every check of every rule. Run it before every delivery.
- [`example-rewrite.md`](references/example-rewrite.md): worked Spanish passages, from edit depth to restructure depth, cells in cell mode ([passage E](references/example-rewrite.md#passage-e-cell-mode)), and a second pass with the owner's facts ([passage F](references/example-rewrite.md#passage-f-a-second-pass-with-the-owners-facts)). Read it before your first rewrite with this skill.

[`scripts/README.md`](scripts/README.md) gives the usage of each script and what it proves. The scripts find candidates and prove that protected content is unchanged; they do not judge meaning. They are ported from Precise Technical English, with Spanish patterns.

- `integrity.py`: protected items dropped or invented (failure), fewer (warning), or repeated (information); a number whose unit or comparison sign changed (failure); an item moved to another cell of a table (failure; rows only reordered, warning) or to another section (warning); `--expected` for authorized differences (one line for each occurrence, or ` xN` for N), `--names` for names in prose, `--keywords FILE` for the keywords that a document declares (the English RFC keywords and a Spanish uppercase set are built in), `--normalize-numbers` to compare numbers by value when the house rules direct a format change (each change listed; a form with two readings, such as «1.234», compared as written with a warning); length warnings for a document over 1.10 or under 0.75 times its original, and a section over 1.25 or under 0.75 times.
- `sweep.py`: worklists of traps and added words, read on the changed sentences. Without options it uses `traps.tsv`; `--with-logic` adds `traps-logic.tsv`. `--rules FILE` adds a project rule file, and a list of `--rules` files replaces the default `traps.tsv` unless `--with-logic` is given. To keep the built-in list with a project file, run `python3 scripts/sweep.py --orig ORIGINAL --new REWRITE --to DIR --rules scripts/traps.tsv --rules project-rules.tsv` (the path of `traps.tsv` as seen from where you run the script), or `--with-logic --rules project-rules.tsv`, which also adds `traps-logic.tsv`. The two trap files are a seed list, not yet revised against a Spanish corpus.
- `sidebyside.py`: numbered pairs with a word-level difference, for the independent check.
- `metrics.py`: sentence and cell lengths, a cohesion figure, the Szigriszt-Pazos index with its INFLESZ band, diagnostics; `--compare` starts with the length ratio.
- `lint.py`: candidates in one file, in the categories listed under [diagnostics](#diagnostics-not-limits); `--glossary` (a Markdown table with English or Spanish column names), `--known`, `--long` (default 40 words).
- `chunk.py` and `merge.py`: split at structure boundaries, and rebuild.
