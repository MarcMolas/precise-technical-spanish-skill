# Compliance checklist

Run this check before every delivery, in both modes. Each item names its rule in the writing rules guide. In review mode, each failed item becomes a row in the findings table.

The check has three passes: settings, a search pass for the frequent errors, and a read by family.

---

## Pass 1: settings

- [ ] Instruction form stated: infinitive or usted imperative
- [ ] Locale stated: neutral international Spanish or one country
- [ ] Decimal sign stated: comma or point
- [ ] Glossary identified, or a term list started
- [ ] Safety label scheme stated: the default (ADVERTENCIA, PRECAUCIÓN, NOTA), ISO 3864-2 (plus an ANSI Z535 property level, if used), ETS, or the project's own
- [ ] Each block classified: procedure, descriptive text, or safety message
- [ ] Reader named: role and training level

---

## Pass 2: search patterns

Search the text for each pattern. Every hit needs a decision: rewrite, or record as an exception.

| Search for | Finds | Rule |
|---|---|---|
| Words that end in "ando", "iendo", "yendo", and those endings before "se", "lo", "la" | Gerunds | 3.5 |
| "ha ", "han ", "había", "habrá", "haya", "hubiera", "haber" | Compound tenses and subjunctives | 3.2, 3.4 |
| "está" or "están" followed by a gerund | Progressive | 3.2 |
| "sea", "esté", "tenga", "pueda", "exista", "fuese", "fuera" | Subjunctives | 3.4 |
| "que" after "asegurarse de", "en caso de", "para", "antes de", "hasta", "cuando" | Clauses that take the subjunctive | 3.4 |
| "se " followed by a verb in a numbered step | Disguised instructions | 3.6 |
| "es", "son", "fue", "será", "serán", "ser" followed by a participle | Periphrastic passive | 3.6 |
| " por el ", " por la ", " por los ", " por las " after a "se" verb | Passive with an agent | 3.6 |
| "proceder a", "llevar a cabo", "efectuar", "realizar", "dar lugar" | Empty verbs | 3.7 |
| "va a", "van a", "hay que", "tiene que", "tienen que", "debe de" | Periphrases outside the list | 3.3 |
| "mismo", "misma", "dicho", "dicha", "citado" | Unclear referents | 4.5 |
| ";" | Semicolons | 8.1 |
| "y/o", "@" | English structure, symbol endings | 9.3, 1.8 |
| "?" and "!" with no opening sign | Missing "¿" or "¡" | 8.2 |
| A digit joined to a unit or to "%" | Missing space | 8.4 |
| A point or a comma between groups of three digits, " l" or "l/" after a digit, "mts", "hrs" | Wrong digit grouping, lowercase litre, unit abbreviations | 8.4 |
| Capital words with no accent: "PRECAUCION", "ATENCION" | Missing accents | 8.2 |

A search finds candidates. It does not replace the read. "Cuando" and "mando" end in "ando" and are not gerunds.

---

## Pass 3: read by family

### 1. Words

- [ ] Each part, tool, and material has one term in the whole text (1.1)
- [ ] No term has two meanings (1.2)
- [ ] Technical terms match the glossary, the parts catalog, and the product labels (1.3)
- [ ] No formal word where a common one exists. No adverb where a value exists (1.4)
- [ ] Each action uses its one preferred verb (1.5)
- [ ] No regional word, slang, or workshop jargon outside the glossary (1.6)
- [ ] Anglicisms and false friends checked. A word is called incorrect only where an academy position censures it. Every other swap is reported as a rule of this rule set (1.7)
- [ ] Role nouns and collectives where they mean the same. No "@", "x", or "e" endings (1.8)

### 2. Noun groups

- [ ] No noun group with more than three lexical nouns. A glossary term counts as one (2.1)
- [ ] Long names written in full at first use. Each acronym expanded at first use (2.2)

### 3. Verbs

- [ ] Only allowed forms: infinitive, declared imperative, present, simple future, pretérito perfecto simple, participle as adjective (3.1)
- [ ] No compound tense. No progressive (3.2)
- [ ] No periphrasis outside the five allowed (3.3)
- [ ] No subjunctive, except recorded cases of the tolerated exception. No imperfect or future subjunctive at all (3.4)
- [ ] No gerund. Reported as a rule of this rule set, not as incorrect Spanish, unless it is a gerund of posteriority or a specifying gerund (3.5)
- [ ] No passive instruction. No "se" with an agent. "Se" only in descriptive text (3.6)
- [ ] No nominalization or empty verb where the verb of the action exists (3.7)
- [ ] No tú, vos, vosotros, or first person (3.8)

### 4. Sentences

- [ ] Subject, verb, complements. No long clause between the subject and its verb (4.1)
- [ ] No dropped article, preposition, or verb (4.2)
- [ ] Complex series set as a vertical list with a lead-in and parallel items (4.3)
- [ ] Related sentences linked with a connector from the fixed set (4.4)
- [ ] Every pronoun, "su", and omitted subject points to one thing only (4.5)

### 5. Procedures

- [ ] No sentence with more than 25 words (5.1)
- [ ] One instruction per sentence, or two simultaneous actions (5.2)
- [ ] One instruction form in the whole text (5.3)
- [ ] Every condition comes before its action (5.4)
- [ ] Steps numbered in order of execution. Results and values inside the step (5.5)
- [ ] No note contains an instruction. The procedure works with the notes removed (5.6)

### 6. Descriptive text

- [ ] No sentence with more than 30 words (6.1)
- [ ] Each paragraph covers one topic and opens with it (6.2)
- [ ] No paragraph with more than 8 sentences (6.3)
- [ ] Known information before new. Key terms repeated, not replaced (6.4)
- [ ] No instruction in descriptive text (6.5)

### 7. Safety messages

- [ ] Label matches the risk under the scheme in use. One scheme in the whole document set (7.1)
- [ ] Command or condition first (7.2)
- [ ] Risk and consequence stated in specific terms (7.3)
- [ ] Message placed before the step. One message per risk. No sentence with more than 25 words (7.4)

### 8. Punctuation, numbers, and word count

- [ ] No semicolon (8.1)
- [ ] Opening "¿" and "¡". Accents on capitals. No shorthand (8.2)
- [ ] Parentheses hold only references, identifiers, acronyms, and short explanations (8.3)
- [ ] One decimal sign, and a zero before it below 1. A space before the unit symbol, "%", and "°C". Digit groups, if used, separated by a space, none for four digits. No period after a symbol. "L" for the litre (8.4)
- [ ] Words counted by the counting rules, for every sentence near a limit (8.5, 8.6, 8.7)

### 9. Writing practices

- [ ] Sentences rebuilt where a word swap failed. No patchwork (9.1)
- [ ] Repeated steps use the same sentence pattern (9.2)
- [ ] No title case, "y/o", or passive copied from English (9.3)
- [ ] Every exception recorded with place, text, and reason (9.4)

---

## Before you deliver

- [ ] The rewrite was checked again from pass 2. A fix can break a different rule.
- [ ] No technical fact was added, removed, or changed. Each doubt is a question for the author.
- [ ] The term list is attached.
- [ ] The settings line is at the top.
- [ ] The output does not claim to be certified, official, or compliant with a standard.
- [ ] The delivery ends with the status line: "Texto asistido por IA según un conjunto de reglas propio, inspirado en ASD-STE100. No es una norma oficial ni una verificación de conformidad. Una persona cualificada debe revisarlo antes de su uso."
- [ ] The report is in the user's language. The technical text is in Spanish.
