# Simplified Technical Spanish

A Claude skill that makes Spanish technical documentation read like a flight manual.

The aerospace industry writes its maintenance manuals in **ASD-STE100 Simplified Technical English**: one meaning per word, 20 words per instruction, one command per sentence. A technician reads the step once and does the right thing. Spanish never got an equivalent.

Spanish technical text fails in its own way. "Se procederá a la realización de la limpieza del filtro", where "Limpiar el filtro" does the work. A gerund at the end of each sentence. Fifty words before the first full stop. This skill applies the STE principles to Spanish grammar, in 49 rules:

- **One term per thing** - "tapa" every time, never "tapa", "cubierta", and "tapadera" for one part
- **Hard sentence limits** - 25 words per instruction, 30 per description, counted
- **One instruction per sentence** - sequences become numbered steps
- **Infinitive commands, active voice** - "Retirar el tornillo", never "se retirará el tornillo"
- **No gerund, no compound tenses** - "con la llave", never "usando la llave"
- **Verbs, not nouns** - "Comprobar el nivel", never "efectuar una comprobación del nivel"
- **Numbers and units by the regulation** - "12 500,5 L/h", "80 %", "25 N·m"
- **A rule number on every finding** - and a source for every rule

## Install

```bash
git clone https://github.com/MarcMolas/simplified-technical-spanish-skill.git
cp -r simplified-technical-spanish-skill/skills/simplified-technical-spanish ~/.claude/skills/
```

Or as a Claude Code plugin:

```
/plugin marketplace add MarcMolas/simplified-technical-spanish-skill
/plugin install simplified-technical-spanish@simplified-technical-spanish
```

## Use

Ask in Spanish or in English. The skill triggers on its own:

```
Revisa este procedimiento y pásalo a español técnico simplificado.
```

```
Redacta las instrucciones de montaje de la bomba con usted, para México.
```

```
Check the safety messages in docs/manual-es/ against the rules.
```

Two modes:
- **Write** - from your facts (steps, values, tools, risks) to finished Spanish text
- **Review** - a findings table with the rule each sentence breaks, then the full rewrite

Four settings, fixed once for the document set: the instruction form (infinitive by default, or usted), the locale (neutral Spanish by default), the decimal sign, and the safety labels. Your project glossary always wins.

## Example

**Before** (one 48-word sentence):

> Una vez que se haya detenido la bomba, cerrar la válvula de entrada (V1) y esperar a que la presión haya bajado a cero; a continuación se retirarán los cuatro tornillos de la tapa del alojamiento del filtro de la bomba de refrigerante usando la llave de 10 mm.

**After** (longest sentence: 14 words):

> 1. Comprobar que la bomba de refrigerante está detenida.
> 2. Cerrar la válvula de entrada (V1).
> 3. Esperar hasta que la presión baje a cero.
> 4. Retirar los cuatro tornillos de la tapa del filtro con la llave de 10 mm.

Same facts. Four steps. Each one a command.

The review names the rule behind each change: 5.2 (three instructions in one sentence), 3.6 (an instruction disguised with "se"), 3.5 (a gerund), 2.1 (six nouns in one noun group), 8.1 (a semicolon).

## What it will not do

It does not invent a torque value to complete a sentence, it asks. It does not call correct Spanish an error: "remover" is fine Spanish, and the finding says that "retirar" is the choice of this rule set. It does not assess risk: the facts of a hazard come from you. It does not touch marketing copy, which needs the persuasion that a controlled language removes.

## Where the rules come from

No official controlled Spanish exists, so every rule states its origin: the structure of ASD-STE100, the limits and the verb system of Español Técnico Simplificado (Gobbi, Università di Bologna, 2014), the RAE, ASALE, and Fundéu for correctness, and Real Decreto 2032/2009 for numbers and units. The list is in [`sources-guide.md`](skills/simplified-technical-spanish/references/sources-guide.md).

## En español

Español técnico controlado para manuales, procedimientos e instrucciones. Un término para cada cosa, una instrucción por oración, verbos en infinitivo y 25 palabras como máximo por instrucción. Claude redacta o revisa el texto y cita la regla que incumple cada oración.

## Attribution

Modeled on ASD-STE100 Simplified Technical English, a standard and registered trademark of ASD. This is an independent skill with its own rule set, not an official standard. The rules are in the skill's own words, with its own examples. The sources and what each one supplies are in [NOTICE.md](NOTICE.md). The structure of the skill follows the authoring conventions of the rampstackco/claude-skills catalogue (MIT).

## License

MIT © Marc Molas, [marc@mintid.net](mailto:marc@mintid.net)
