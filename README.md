# Simplified Technical Spanish skill

## En español

Este repositorio contiene una skill no oficial para Claude que redacta y revisa textos técnicos en un español controlado: un término para cada cosa, pocas formas verbales, oraciones cortas y una instrucción por paso. No es una norma. Sus 49 reglas son una adaptación propia que sigue la estructura de ASD-STE100, y ninguna academia ni organismo de normalización las ha revisado ni respaldado. Para trabajar necesita los datos técnicos del texto y, si existe, el glosario del proyecto, y conviene fijar antes la forma de instrucción, la variedad de español, el signo decimal y el esquema de etiquetas de seguridad. El aviso legal completo, en inglés, está en [NOTICE.md](NOTICE.md).

## What this is

One unofficial skill for Claude. It helps write and review Spanish technical text in a controlled language: one term per thing, a closed set of verb forms, short active sentences, one instruction per step, and structured safety messages. The rule set has 49 rules in 9 families. The skill is in [`skills/simplified-technical-spanish/SKILL.md`](skills/simplified-technical-spanish/SKILL.md), with its reference files in [`skills/simplified-technical-spanish/references/`](skills/simplified-technical-spanish/references/).

It works in two modes:

- **Write.** From the facts you give (steps, values, tools, risks), it writes a procedure, a description, or a safety message in Spanish. It delivers the text, a term list, any recorded exceptions, and the questions it could not answer.
- **Review.** It checks existing Spanish text and returns a findings table. Each finding cites a rule number, the original text, the problem, and a rewrite. Then it gives the full rewritten text.

## What it is not

- It is not a standard. No official controlled-Spanish standard equivalent to ASD-STE100 exists. This rule set is the skill's own adaptation.
- It is not endorsed by, affiliated with, or reviewed by any language academy, standards body, or the authors whose work it draws on.
- It is not a certified checker, and it does not produce a statement of compliance with any standard.
- It does not replace a qualified reviewer. Its output is AI-assisted and can contain errors. The skill assists the person who writes, and a qualified person must review every text before use.
- It does not check technical accuracy, and it does not assess risk. It fixes the language.
- It is not for easy-to-read adaptation (Lectura Fácil) or for plain language in legal and administrative text. Those serve different readers with different rules.

## Settings a project must fix

Fix these once per document set, before the first sentence. If you give no answer, the skill uses the default and states it at the top of the output.

| Setting | Default | Alternative |
|---|---|---|
| Instruction form | Infinitive: "Retirar el tornillo." | Usted imperative: "Retire el tornillo." |
| Locale | Neutral international Spanish | One named country |
| Decimal sign | Comma: "0,75 kW" | Point |
| Safety-label scheme | ADVERTENCIA, PRECAUCIÓN, NOTA | PELIGRO, ADVERTENCIA, ATENCIÓN (ISO 3864-2), with a fourth word for property damage under ANSI Z535; PELIGRO, PRECAUCIÓN; or the project's own scheme |
| Glossary | A term list built as the skill writes | The project glossary, which always wins |

Never two instruction forms, two decimal signs, or two label schemes in one document set.

## Install

### As a Claude Code plugin

```
/plugin marketplace add MarcMolas/simplified-technical-spanish-skill
/plugin install simplified-technical-spanish@simplified-technical-spanish
```

### Manual copy

From a local copy of this repository, copy the skill folder into your user-level skills directory:

```bash
mkdir -p ~/.claude/skills
cp -r skills/simplified-technical-spanish ~/.claude/skills/
```

## How to use it

Ask in plain words, in English or in Spanish. The report comes in the language you write in. The technical text is always Spanish. Examples:

- "Revisa este procedimiento de mantenimiento y pásalo a español técnico simplificado. Usamos el infinitivo y no tenemos glosario."
- "Redacta las instrucciones de montaje de la bomba con usted, para México y con punto decimal. El glosario está en docs/glosario.md."
- "Rewrite this Spanish work instruction in controlled Spanish and give me the findings table in English."
- "Check the safety messages in docs/manual-es/. Our label scheme is PELIGRO, ADVERTENCIA and ATENCIÓN."

Every delivery starts with a settings line and ends with a status line in Spanish. The status line says that the text is AI-assisted, that it follows the skill's own rule set inspired by ASD-STE100, that it is not an official standard or a compliance check, and that a qualified person must review it before use.

## How the vocabulary works

There is no closed dictionary for controlled Spanish, and this skill does not invent one. Words come from three sources, in this order:

1. **The project glossary.** It always wins, with its terms used exactly as written.
2. **The starter list of preferred verbs.** One verb per action, for example "retirar" to take a part out and "comprobar" to confirm a condition.
3. **Common Spanish words in their first meaning.**

Without a glossary, the skill builds a term list as it writes and delivers it with the text, as the first version of your glossary. A word is called incorrect only where the academies censure it. Every other swap is reported as a rule of this rule set.

## Where the rules come from

The rule set keeps the rule families of ASD-STE100 Issue 9 (January 2025), its two safety levels, and its word-count conventions. It draws on two academic proposals for a controlled Spanish, and it defers to the Spanish language academies on correctness and to the Spanish units regulation on numbers and units. [`references/sources-guide.md`](skills/simplified-technical-spanish/references/sources-guide.md) gives the origin of every rule, marks which rules are the skill's own choices, and lists the sources and what was not used.

## Limits

- The rule set has not been validated on a corpus of documents or tested with readers.
- Neutral international Spanish is a choice among existing words. It is not an invented variety, and a project for one country should name it.
- Some positions attributed to the RAE and ASALE come from secondary reports, because the pages could not be read at the source. The skill marks them. Check them in the academies' own works before you quote them.
- The worked example comes from one hardware domain: a coolant pump on a machine tool.
- The output is AI-assisted and needs review by a qualified person. Safety messages in particular must be validated before use.

## Legal notice

This repository is not affiliated with or endorsed by ASD, the STE Maintenance Group, the RAE, ASALE, Fundéu, ISO, or any author it cites. "ASD-STE100" is a registered EU trademark of ASD. The skill contains no sentence, clause, example, or word list from any source. The short wording from sources that remains, such as titles and signal words, is listed in the notice. The full notice, with each source, its rights status, and what this repository takes from it, is in [NOTICE.md](NOTICE.md).

## Contributing

Contributions are welcome within strict rules: never add text, examples, rule wording, or dictionary entries from the sources, and write original Spanish examples that obey the skill's own rules. The full rules are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT, see [LICENSE](LICENSE). The licence covers only the original text of this repository. It grants no rights in any of the works it cites or in the ASD-STE100 trademark.

The structure of the skill follows the skill authoring conventions of the rampstackco/claude-skills catalogue (MIT).
