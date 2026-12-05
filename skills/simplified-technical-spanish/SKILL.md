---
name: simplified-technical-spanish
description: "Write and review Spanish technical documentation in a controlled, simplified technical Spanish modeled on ASD-STE100: one term per thing, a closed set of verb forms, short active sentences, one instruction per step, and structured safety messages, delivered as rule-checked text plus a findings table. Use this skill whenever the user wants to write, rewrite, simplify, or check procedures, maintenance or user manuals, work instructions, warnings, or product descriptions in Spanish, or wants Spanish text that is easy to translate and hard to misread. Triggers on español técnico simplificado, simplified technical Spanish, lenguaje controlado, español controlado, STE en español, manual técnico en español, instrucciones de uso, redacta el procedimiento, revisa este manual, simplifica estas instrucciones, Spanish technical writing. Also triggers when the user pastes Spanish instructions or a Spanish manual and asks to make it clearer, shorter, or safer to follow, even if they never say controlled language."
license: MIT
---

# Simplified Technical Spanish

Write and review Spanish technical text in a controlled language: a fixed rule set, one term per thing, and sentences a technician reads once and acts on. The model is ASD-STE100 Simplified Technical English. The rules are adapted to Spanish grammar.

**What this is, and what it is not.** No official controlled-Spanish standard equivalent to ASD-STE100 exists. The rule set here is this skill's own adaptation, in the nine rule families of STE. It draws on two academic prototypes: Español Técnico Simplificado (ETS, Gobbi, PhD thesis, Università di Bologna, 2014: 59 rules in 8 sections) and Simplified Technical Spanish (STS, Ruiz Cascales and Sutcliffe, University of Limerick, EAMT 2003: 36 rules and 875 words, derived from the 1998 issue of AECMA Simplified English and built and evaluated on extracts of an aircraft maintenance manual). It uses the governing principles of ISO 24495-1:2023 (plain language) as the reader-centered frame. For correctness it defers to the RAE and ASALE, and for numbers and units to Real Decreto 2032/2009 and the Spanish SI Brochure. It is not a standard, and none of those bodies or authors endorse it. It assists a human author. It does not replace review by a qualified person. Never label output as certified, official, or compliant with any of them. [`references/sources-guide.md`](references/sources-guide.md) gives the origin of every rule.

---

## When to use

- Writing a procedure, work instruction, maintenance task, or installation guide in Spanish
- Writing descriptive technical text in Spanish: how a system works, what a part does
- Writing warnings, cautions, and notes in Spanish
- Reviewing or rewriting existing Spanish technical text against the rule set
- Preparing Spanish source text for translation or machine translation
- Starting an approved-term list for a Spanish document set

## When NOT to use

- English technical text. This skill covers Spanish only. A separate English counterpart skill exists for ASD-STE100 Simplified Technical English.
- Marketing copy, web copy, or blog content in Spanish. Controlled language removes persuasion on purpose.
- Defining how a brand sounds. That is brand voice work, not controlled language.
- Deciding what to document, where it lives, and who maintains it. That is documentation planning, not writing.
- Locale strategy, translation workflow, or hreflang. This skill writes the Spanish text. It does not plan the rollout.
- Pre-publish QA of editorial content: facts, voice, search compliance. That is a general editorial review.
- Easy-to-read adaptation for readers with reading or cognitive difficulties (UNE 153101, Lectura Fácil), or plain language for legal and administrative text. Different readers, different rules.
- Checking technical accuracy. This skill fixes the language. It does not verify a torque value.
- Approving a text for use. The output is a draft for a qualified person to review, never a sign-off.

---

## Required inputs

- The text to review, or the technical facts for new text: steps, values, tools, risks
- The text type: procedure, descriptive text, safety message, or a mix
- The reader: role and training level
- The instruction form the project uses: infinitive or usted imperative
- The project glossary or terminology list, if one exists
- The locale: neutral international Spanish, or one named country
- The decimal sign and the safety label scheme the document set already uses

Ask once for the instruction form and the glossary. If the user has no answer, use the defaults in the settings table and state them at the top of the output.

Technical facts are never invented. A missing value, tool, or consequence becomes a question for the author, not a plausible guess.

---

## The framework: 9 rule families

49 rules in 9 families. Cite a rule by its number (3.5, 8.1). The full text of every rule, with a Spanish before and after, is in [`references/writing-rules-guide.md`](references/writing-rules-guide.md).

| Family | What it controls | Rules |
|---|---|---|
| 1. Words | One term per thing, one meaning per term, glossary first, one preferred verb per action, neutral Spanish, anglicisms, inclusive role nouns | 8 |
| 2. Noun groups | At most 3 lexical nouns per group, long names and acronyms | 2 |
| 3. Verbs | Allowed forms, periphrases, subjunctive, gerund, voice, verb instead of noun, person | 8 |
| 4. Sentences | Direct order, no dropped words, vertical lists, connectors, clear referents | 5 |
| 5. Procedures | 25 words, one instruction per sentence, one instruction form, condition first, results in the step, notes | 6 |
| 6. Descriptive text | 30 words, one topic per paragraph, 8 sentences, known before new, no instructions | 5 |
| 7. Safety messages | Label scheme by risk, command first, risk and consequence, placed before the step | 4 |
| 8. Punctuation, numbers, word count | No semicolon, Spanish signs and accents, parentheses, numbers and units, how to count | 7 |
| 9. Writing practices | Rebuild the sentence, same wording for the same step, no English structure, record exceptions | 4 |

### Settings to fix before the first sentence

| Setting | Default | Alternative |
|---|---|---|
| Instruction form | Infinitive: "Retirar el tornillo." | Usted imperative: "Retire el tornillo." |
| Locale | Neutral international Spanish | One named country |
| Decimal sign | Comma: "0,75 kW" | Point, if the project uses it |
| Vocabulary | The starter list in the word guide, plus a term list built as you write | The project glossary, which always wins |
| Safety labels | ADVERTENCIA, PRECAUCIÓN, NOTA | PELIGRO, ADVERTENCIA, ATENCIÓN (ISO 3864-2), with a fourth word for property damage if the project follows ANSI Z535; PELIGRO, PRECAUCIÓN (ETS); or the project's own scheme |

One setting per document set. Never two instruction forms, two decimal signs, two label schemes, or two names for one part.

ETS and STS both write instructions in the infinitive. Search summaries of RAE pages, not read at the source, say that the academies accept the infinitive addressed to a generic reader in instructions for use, labels, and signs. Check the RAE's own pages, starting with the DPD, before you quote that. For the alternative, the Spanish style guides of GNOME, LibreOffice, and the ArchWiki use the usted imperative in instructions. Both decimal signs are valid: Real Decreto 2032/2009 prefers the comma, and the Ortografía recommends the point.

### Limits

| Limit | Value |
|---|---|
| Words per sentence in procedures and safety messages | 25 |
| Words per sentence in descriptive text and notes | 30 |
| Sentences per paragraph | 8 |
| Lexical nouns in one noun group | 3 |
| Instructions per sentence | 1 (2 only when the actions are simultaneous) |

The sentence and paragraph figures are those of ETS (rules 5.1, 6.1, 6.7). STS uses the same sentence limits. ASD-STE100 Issue 9 sets lower figures for English: 20 words in procedures and safety instructions, 25 in descriptive text, and 6 sentences per paragraph. The three-noun limit is this skill's adaptation of the STE limit of three words in a multi-word noun. ETS instead allows at most three prepositional phrases per sentence, and STS at most three in a row. This skill does not adopt the ETS cap, because one instruction often needs a part, a tool, and a value.

### The verb system (family 3)

| Allowed | Example |
|---|---|
| Infinitive, also as the instruction form | "Cerrar la válvula." |
| Usted imperative, only when the project declares it | "Cierre la válvula." "No abra la tapa." |
| Present indicative | "La bomba impulsa el refrigerante." |
| Simple future, third person | "La alarma sonará." |
| Pretérito perfecto simple, for past events in descriptive text | "El sensor registró 95 °C." |
| Participle as an adjective | "La válvula está cerrada." |
| Five periphrases: poder, deber, and dejar with an infinitive, "empezar a" and "dejar de" with an infinitive | "El personal debe llevar guantes." |

Not allowed: compound tenses ("ha detectado"), the progressive ("está girando"), every other periphrasis ("ir a", "tener que", "haber que", "proceder a", "deber de"), tú, vos, vosotros, and the first person. ETS and STS both leave out the pretérito perfecto simple, and ETS admits only three periphrases. Rules 3.1 and 3.3 give the reasons for each addition.

### Five decisions Spanish forces

1. **Instruction form (5.3).** The infinitive is the default. It is register-neutral and avoids the tú and usted split. A project may declare the usted imperative. Never mix them.
2. **Subjunctive (3.4).** Avoid it. Rewrite with "si" and the indicative ("Si hay fugas, apretar la conexión"), with a verb that takes the indicative ("Comprobar que la válvula está cerrada"), with a preposition and an infinitive ("antes de abrir"), or with two sequenced sentences ("Dejar secar la superficie. Después, aplicar la imprimación."). Tolerated exception: the present subjunctive after "cuando", "hasta que", "antes de que", or "para que", when Spanish grammar requires it and a rewrite changes the meaning. Record each one. Never the imperfect or future subjunctive. ETS and STS both ban the subjunctive outright, so this exception is this skill's own.
3. **Gerund (3.5).** Not used. Rewrite as a prepositional phrase ("con la llave", not "usando la llave"), a relative clause ("la etiqueta que muestra"), or a second sentence. The total ban is this skill's choice, after ETS. STS allows a gerund of manner. The academies' Guía panhispánica (2024) censures the gerund of posteriority (unless immediate), says that Spanish does not use a gerund to specify a noun, and advises against the linking gerund. Report any other gerund as a breach of rule 3.5, never as incorrect Spanish.
4. **Voice and "se" (3.6).** Active voice. No "ser" plus participle in procedures. The pasiva refleja and the impersonal "se" are for descriptive text only, never with an agent, and never as a disguised instruction ("Se retirará el tornillo" becomes "Retirar el tornillo").
5. **Verb instead of noun (3.7).** "Proceder a la realización de la limpieza del filtro" becomes "Limpiar el filtro". "Efectuar una comprobación" becomes "Comprobar".

### Words (family 1)

There is no maintained approved dictionary for Spanish, and this skill does not invent one. The vocabulary has three sources, in this order: the project glossary, the starter list of preferred verbs, and common Spanish words in their first meaning. Call a word incorrect only where the academies censure it. Every other swap is a preference of this rule set. The word guide keeps three groups apart: positions attributed to the DPD or the DLE, positions of Fundéu, and this skill's own preferences. See [`references/word-choice-guide.md`](references/word-choice-guide.md).

### Safety messages (family 7)

- **ADVERTENCIA:** risk of injury or death. **PRECAUCIÓN:** risk of damage to equipment. **NOTA:** information only, never an instruction. This default carries the two levels of STE (warning, caution) into Spanish. No Spanish or international standard defines it.
- The project's scheme always wins: for example PELIGRO, ADVERTENCIA, and ATENCIÓN (ISO 3864-2), with a fourth word for property damage under ANSI Z535, or PELIGRO and PRECAUCIÓN (ETS). The current edition of ISO 3864-2 and the Spanish wording of ANSI Z535 were not read for this skill. Check the standard your product follows.
- In every scheme: first the command or the condition, then the risk and its consequence, and the message before the step it protects.

"ADVERTENCIA: Desconectar la alimentación antes de abrir el armario. La tensión de 400 V puede causar lesiones graves o la muerte."

### Counting words (family 8)

Each of these counts as one word: a proper name, a quoted label, a hyphenated compound, an acronym or abbreviation, an identifier such as "V-101", and a value with its unit symbol. A parenthesis counts as one word in the host sentence and is counted separately as its own sentence. The counts for a value with its unit, a hyphenated compound, and a parenthesis match ASD-STE100 Issue 9. In a vertical list, the colon ends the sentence and each item is a new sentence.

---

## Workflow

**Both modes**

1. **Fix the settings.** Instruction form, locale, decimal sign, glossary, safety label scheme. State the defaults you applied.
2. **Name the reader and the task.** Who reads this, and what must they do after reading? This applies the four governing principles of ISO 24495-1 (relevant, findable, understandable, usable): the text holds what this reader needs, and the reader can locate it, follow it, and act on it.
3. **Classify each block.** Procedure, descriptive text, or safety message. The limits and verb forms differ.

**Mode 1: write new text**

4. **List the facts.** Steps in order of execution, values with units, tools, risks. Mark every gap as a question.
5. **Choose the terms.** One term per part and one verb per action, from the glossary or the starter list.
6. **Write.** One instruction per sentence. Condition first. Safety message before the step. Notes only for information.
7. **Check.** Run [`references/compliance-checklist.md`](references/compliance-checklist.md). Count the words of every sentence near a limit.
8. **Deliver** the text, the term list, the recorded exceptions, the questions for the author, and the status line.

**Mode 2: review existing text**

4. **Read the whole text first.** Extract the term variants: every name used for each part and each action.
5. **Record findings.** One row per problem: rule number, original, problem, rewrite. Use [`references/compliance-checklist.md`](references/compliance-checklist.md) so no family is skipped.
6. **Rewrite the full text.** Do not patch word by word. When a swap fails, rebuild the sentence (9.1).
7. **Recheck the rewrite** against the checklist. A rewrite that fixes the gerund and breaks the word limit is a new finding.
8. **Deliver** the findings table, the rewritten text, the term list, the exceptions, the questions for the author, and the status line.

[`references/example-procedure-rewrite.md`](references/example-procedure-rewrite.md) shows mode 2 from start to finish.

---

## Failure patterns

- **Calling the output a standard.** "Conforme a ETS" or "certificado STE" on the output. There is no such standard for Spanish. Say "rule set modeled on STE".
- **Mixed instruction forms.** "Retire la tapa. Limpiar la junta. Instala la tapa." Pick one form for the document set.
- **Two label schemes.** ADVERTENCIA as the top level in one chapter and as the middle level in another. Fix one scheme.
- **A disguised instruction.** "Se apretarán los tornillos" or "Los tornillos deberán ser apretados" in a procedure. Write "Apretar los tornillos".
- **The surviving gerund.** "Apretar los tornillos siguiendo el orden indicado." It reads as natural Spanish, so it slips through. Search for words that end in "ando" and "iendo".
- **Synonym drift.** "Tapa", "cubierta", and "tapadera" for one part. The reader looks for three parts.
- **Telegraphic style.** "Retirar tornillo. Comprobar nivel aceite." Dropped articles are not brevity. They are ambiguity.
- **A subjunctive kept without need.** "Asegurarse de que esté cerrada" when "Comprobar que está cerrada" says the same.
- **A note that instructs.** "NOTA: Apretar en cruz." If the procedure fails without the note, the note is a step.
- **A safety message with no consequence.** "ADVERTENCIA: Alta tensión." Say what to do and what happens if the reader does not.
- **Calling a preference an error.** "Remover", "deber de" for obligation, "aplicar" for applying for a post, and a gerund of manner are not reported as errors by the sources in the word choice guide and the sources guide. Report them as rules of this rule set.
- **Invented facts.** A plausible torque, tool, or risk added to complete a sentence. Ask the author.
- **Word-for-word translation from English.** Title case, "y/o", "es requerido", and the passive carried into Spanish.
- **Simplified to the point of childish.** The reader is a trained technician. Keep the technical terms. Simplify the grammar.

---

## Output format

Write the report in the language the user writes in. The technical text itself is always Spanish.

**Mode 1 (new text)**

1. Settings line: instruction form, locale, decimal sign, glossary used, safety label scheme
2. The text
3. Term list: each term chosen, its meaning, and the variants it replaces
4. Exceptions recorded under rule 9.4, and questions for the author
5. Status line, last, in Spanish

**Mode 2 (review)**

1. Settings line
2. Summary: number of findings per family
3. Findings table with the columns: number, rule, original, problem, rewrite
4. The rewritten text in full
5. Term list, exceptions, and questions for the author
6. Status line, last, in Spanish

The status line, word for word: "Texto asistido por IA según un conjunto de reglas propio, inspirado en ASD-STE100. No es una norma oficial ni una verificación de conformidad. Una persona cualificada debe revisarlo antes de su uso."

Deliver in the conversation unless the user asks for files. For files, keep the source name and add a suffix: `[source-name]-review.md` and `[source-name]-rewritten.md`. The status line goes at the end of each file.

---

## If required data is unavailable

Some of what this skill needs comes from outside it: the facts of the task, the project glossary, and the conventions of the document set. If one of these is missing, or cannot be checked, still deliver the work, and say what is missing. Name the input that was needed, what you could get or confirm, and the parts of the work it affects. Never invent or estimate a required value so that the work looks finished. Work that states its gap is a full answer.

For this skill, a missing technical fact (a value, a tool, the consequence of a risk) stays a question for the author and is never invented. With no project glossary, the terms are delivered as a proposed term list. A convention not confirmed with the project (instruction form, decimal sign, safety label scheme) is stated at the top of the output as an assumed default.

---

## Reference files

- [`references/writing-rules-guide.md`](references/writing-rules-guide.md) - The 49 rules by family, each with a Spanish before and after, and where each rule differs from ETS. Read before writing or reviewing anything.
- [`references/word-choice-guide.md`](references/word-choice-guide.md) - The starter list of preferred verbs, plain-word swaps, nominalization rewrites, anglicisms and false friends in three groups (DPD or DLE, Fundéu, this skill's own), regional neutrality, and how a project glossary plugs in. Read when choosing or checking terms.
- [`references/compliance-checklist.md`](references/compliance-checklist.md) - The runnable check by family, with search patterns for the frequent errors. Run before every delivery.
- [`references/example-procedure-rewrite.md`](references/example-procedure-rewrite.md) - A worked review: a procedure with a warning and a note, plus a descriptive paragraph, with the findings table and the rewritten text. Read to calibrate.
- [`references/sources-guide.md`](references/sources-guide.md) - The origin of every rule, by family, the list of sources, and what was not used as a basis. Read before you tell a user that a rule comes from an authority.
