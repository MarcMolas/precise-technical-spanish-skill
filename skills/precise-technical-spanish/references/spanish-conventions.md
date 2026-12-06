# Spanish conventions

The conventions of written technical Spanish that a document set decides once, and the defaults that the skill uses, and states, when the owner gives none. Read this file before you write new text, and before a rewrite that meets a number, a unit, a date, a safety label, a regional word, an anglicism, or a role name.

Where this file attributes a position to the RAE and ASALE, to Fundéu, to a law, to a standard, or to a style guide, the [sources guide](sources-guide.md) says how it was read. A position with no attribution is this skill's own choice, and the file gives its reason. Report a departure from an own choice as a departure from the house rules or from this skill's guidance, never as incorrect Spanish.

Nothing in this file is a numeric limit.

---

## How these conventions bind

The conventions in this file are **house rules**: the set's own conventions, in the sense of SKILL.md. The owner's house rules always win over this file.

- **New text.** Apply the owner's choice for each setting. Where the owner gives none, apply the default of this file and name it in the conventions line at the top of the delivery. Example: «Convenciones aplicadas (por defecto, sin indicación del propietario): instrucciones en infinitivo; español internacional; coma decimal; espacio como separador de millares; fechas con el mes en letra; esquema de etiquetas ADVERTENCIA, PRECAUCIÓN y NOTA.»
- **A rewrite.** A convention changes the original only where the owner's house rules direct it. Otherwise the original stays as it is, and each difference between the original and this file is recorded: as a finding (minor, unless the difference gives a sentence two readings; then it is recorded under the P rule it breaks), or as a term question when it concerns a name.
- **Protected content.** A change to a number, a unit, a date, a defined term, or a name is a change to protected content ([M1](meaning-protection.md#m1-protected-content-stays-identical), [M6](meaning-protection.md#m6-do-not-rename)), also when a house rule directs it. Authorize each change for the script: one line in the `--expected` file (`~ 12.500,5 => 12 500,5`), or, for a number format that the house rules change across a whole document, `integrity.py --normalize-numbers` (see [`scripts/README.md`](../scripts/README.md)). Never change the format of a number silently.
- **Correct Spanish is not a convention.** A missing accent or a missing opening «¿» or «¡» is an error of the language, not a setting. Correct it at every depth, outside protected content, when the sentence has one reading; list the correction as a minor finding. Inside protected content (code, an identifier, an interface label quoted from the product, a quotation, text of record, a defined term) the original stays, and the finding goes to the owner. When an accent selects between two words that both fit the sentence («como» and «cómo», «que» and «qué», «este» and «esté»), the correction picks a reading: keep the original and record an open question ([M5](meaning-protection.md#m5-do-not-resolve-an-ambiguity-by-a-guess)).
- **One choice for each document set.** Never two instruction forms, two decimal signs, two date formats, two label schemes, or two names for one thing. A set that already mixes two choices gets a finding, and in a rewrite the choice goes to the owner as an open question or a term question.

---

## 1. The settings and their defaults

| Setting | Default when the owner gives none | Alternatives | In a rewrite |
|---|---|---|---|
| Instruction form | Infinitive: «Reiniciar el servicio.» | Usted imperative: «Reinicie el servicio.» «Tú», as the owner's choice for consumer interface text: «Reinicia la aplicación.» | The form of the original stays ([L6](legibility-rules.md)) |
| Variant | International Spanish | One named country: its vocabulary, its decimal sign, its spelling variants | Regional words stay; a change is a term question (M6), unless the house rules or the glossary map the word |
| Decimal sign | Comma: «0,75 kW» | Point; with a named country, the sign in common use there | Protected content (M1) |
| Digit grouping | A space, for numbers of five or more digits: «12 500» | No grouping | Protected content (M1) |
| Dates | Day in figures, month in words, year in figures: «6 de diciembre de 2026» | ISO 8601 («2026-12-06»), where the set uses it | Protected content (M1) |
| Glossary | Names used are candidates, delivered as glossary additions | The project glossary, which always wins | [M6](meaning-protection.md#m6-do-not-rename) |
| Safety label scheme | ADVERTENCIA, PRECAUCIÓN, NOTA | See [section 8](#8-safety-label-schemes) | A label keeps its level ([M4](meaning-protection.md#m4-keep-the-force-and-the-status)) |
| Inclusive language | See [section 7](#7-inclusive-language) | The owner's policy | A role name is a name (M6) |
| Requirement keywords | No default: the document's own convention decides ([P4](precision-rules.md#p4-exact-force)) | | Keywords are protected (M1, M4) |

**Instruction form.** The infinitive is the default for new text because it is the same in every Spanish-speaking country and it avoids the choice between «tú» and «usted». Both academic prototypes of a controlled Spanish, ETS and STS, write instructions in the infinitive. Search summaries of RAE pages, not read at the source, say that the academies accept the infinitive addressed to a generic reader in instructions for use, labels, and signs; check the RAE's own pages before you quote that. Spanish style guides of software projects choose differently: the LibreOffice guide addresses the reader as «usted»; the GNOME guide asks for the third-person imperative in instructions and keeps the infinitive for menus, dialog boxes, and buttons; the ArchWiki Spanish style page asks for the imperative and never the infinitive for commands; the Mozilla guides for Firefox and its support site use «tú». That disagreement is why the form is a house rule. «Tú» is a legitimate choice for consumer interface text, not an error. «Vos» and «vosotros» belong to one region each; use them only where the house rules name that region. Whatever the form, the infinitive outside a procedure can hide who acts: see [P2](precision-rules.md#p2-name-the-actor).

**Variant.** International Spanish means the words, spellings, and forms that readers in every Spanish-speaking country understand. It is a choice among existing words, never an invented dialect. When the house rules name one country, use that country's words and record each one in the glossary. Spelling variants in regional use (for example «vídeo» and «video») are a house rule like any other: one form for the set.

**Dates and times.** The default is this skill's own choice. A date in figures with slashes («06/12/2026») has two readings for a mixed readership, because readers used to the United States convention read the month first (P5). The month in words has one reading; ISO 8601 has one reading where the set uses it. Write times on the 24-hour clock («14:30»), with the time zone when the events of the text cross time zones.

---

## 2. Numbers and units

These conventions follow the annex of Real Decreto 2032/2009 on legal units of measurement (chapter III, rules 1.1 to 1.7 and 2.6 to 2.10, and the note on the litre in chapter IV) and the Spanish edition of the SI Brochure of the Centro Español de Metrología (sections 5.2, 5.4.3, 5.4.4, and 5.4.7). Where the two works and a Fundéu note add something, the line says so.

**The decimal sign.**

- The comma and the point are both valid decimal signs. The Real Decreto prefers the comma where the technology allows it. The SI Brochure asks for the sign in common use for the language and the context. The Ortografía (2010), as Fundéu reports it in a 2025 note, recommends the point in order to move toward one sign, and keeps the comma valid; the same note reports that the comma is usual in Argentina, Chile, Colombia, Peru, and Spain, the point in Mexico, Central America, the Dominican Republic, and Venezuela, and both in Bolivia and Cuba. The apostrophe («20'3») is not valid (Fundéu, 2025).
- Default for new text: the comma, after the preference of the Real Decreto. When the house rules name a country, the sign in common use there.
- A number between −1 and 1 takes a zero before the decimal sign: «0,75 kW», never «,75 kW» (Real Decreto 2.8; SI Brochure 5.4.4).

**Grouping digits.**

- Groups of three digits are separated by a space, which can be a thin space, never by a point or a comma: «12 500 000» (Real Decreto 2.9; SI Brochure 5.4.4; Fundéu, 2025). Grouping is optional. With four digits before or after the decimal sign, the usual form has no space: «2458».
- Inside one column of a table, the number format does not vary (Real Decreto 2.9; SI Brochure 5.4.4).
- The SI Brochure notes that some fields do not group digits, among them technical drawing, financial documents, and codes that a computer reads (5.4.4). Identifiers, version numbers, port numbers, and years are not quantities: they take no grouping.
- In text written in Spain, a point that groups thousands («1.500 conexiones») is frequent. For a reader from a country with a decimal point, «1.500» reads as one and a half. In new text, write «1500». In a rewrite, the number stays as it is: record a finding (P5); if the document does not show which reading holds (it uses no decimal comma elsewhere, or it mixes both signs), record an open question.

**Values and unit symbols.**

- The value comes before the unit, with a space between them: «25 °C», «400 V», «2 GiB». The only exceptions are the degree, minute, and second of a plane angle, which attach to the number: «90°» (Real Decreto 2.6; SI Brochure 5.4.3). The symbol °C takes the space.
- The percent sign takes a space: «80 %» (Real Decreto 2.10 says that a space is advisable; the SI Brochure, 5.4.7, separates them with a space; Fundéu, 2025). The same Fundéu note, citing the Ortografía, extends the space to currency symbols: «25 €», «40 $».
- Unit symbols are mathematical entities, not abbreviations: no period after a symbol except at the end of a sentence, no plural, and no mix of a symbol with the name of a unit in one expression (Real Decreto 1.3; SI Brochure 5.2). No abbreviation replaces a symbol: «s», never «seg»; «cm³», never «cc» (Real Decreto 1.5).
- In a compound unit, a space or a raised dot between the symbols: «N·m» or «N m» (Real Decreto 1.4). Keep one form in the set. No more than one slash in an expression without parentheses (Real Decreto 1.4).
- The litre takes «L» or «l»; the Real Decreto recommends «L», which a reader cannot confuse with the digit 1 (chapter IV, note d). Default: «L».
- The names of units are common nouns and take lowercase, also when they come from the name of a person («newton», «kelvin»); in «grado Celsius», «Celsius» keeps its capital (Real Decreto 1.6). One expression uses one unit, except for time and plane angle (Real Decreto 2.7).
- Default for new text, an own choice: digits for every value with a unit; for counts of things, words or digits, one choice for the set.

**Large numbers.** «Billón» is 10¹²; the English "billion" is «mil millones» (10⁹), or the rare «millardo». Fundéu (2022), reporting the DPD, adds that in the Spanish of the United States the academic dictionary records «billón» as 10⁹. A «billón» in a text translated from English or written in the United States therefore has two readings: in a rewrite, keep it and record an open question, graded critical where a reader acts on the figure. The SI Brochure notes that the meaning of "billion" and "trillion" depends on the language, and advises against the abbreviations «ppb» and «ppt» (5.4.7).

**Numbers in code.** A value inside code, a command, a configuration file, a data format, or an interface string is code, and keeps its form whatever the house rules say about prose: «timeout: 0.75» in a YAML file keeps its point in a document that writes «0,75 s» in its sentences (M1).

> Before (a draft of new text): La bomba impulsa 12.500,5 l/h. con una carga del 80%.

> After: La bomba impulsa 12 500,5 L/h con una carga del 80 %.

In a rewrite, the same sentence keeps its numbers and units unless the house rules direct the format; each change then goes into the `--expected` file, or the whole document is compared with `integrity.py --normalize-numbers`.

---

## 3. Orthography and punctuation that technical text gets wrong

- **Opening «¿» and «¡».** Spanish opens every question and every exclamation (Guía panhispánica de lenguaje claro y accesible, 2024, p. 158). «¿Está activo el nodo secundario?», never «Está activo el nodo secundario?».
- **Accents on capitals.** Capital letters take the accent that the general rules give them (Guía 2024, p. 155): «LOCALIZACIÓN DE AVERÍAS», «ATENCIÓN». The Spanish style guides of LibreOffice, Mozilla (es-ES), and the ArchWiki say the same. An acronym written in capitals takes no accent (ArchWiki Spanish style page).
- **Acronyms.** Expand a project or field acronym at its first use ([P6](precision-rules.md#p6-the-exact-word), [C2](coherence-rules.md)). The plural of an acronym stays invariable in writing, with a determiner: «las API», «varios SDK», not «las APIs» (ArchWiki Spanish style page, which cites the Ortografía of 2010 for it).
- **No ad hoc abbreviations.** No «p/», «c/», «q», or «x» for «por». Unit symbols are not abbreviations (section 2). In a rewrite, an ad hoc abbreviation with one possible expansion is expanded at edit depth; one with two («p/»: «para» or «por») is a term question.
- **Sentence case in headings.** A heading capitalizes its first word and its proper names only: «Configuración de la réplica de lectura», not «Configuración De La Réplica De Lectura». The Spanish style guides of LibreOffice, GNOME, Mozilla, and the ArchWiki reject English title case; no academy text read for this skill governs document headings. Days, months, and adjectives of nationality take lowercase (LibreOffice guide; GNOME guide). In a rewrite, a heading is protected content when other text refers to it: a heading in title case stays unless the house rules direct a change, and the change is listed for `integrity.py`.
- **Headings from English "-ing" forms.** A heading takes an infinitive or a noun, not a gerund: «Instalar el agente» or «Instalación del agente», not «Instalando el agente» (Mozilla es-ES, GNOME, LibreOffice, and ArchWiki guides).
- **«y/o».** Search summaries of the DPD, not read at the source, call it a calque of English that «o» usually makes unnecessary. The precision view is different: «y/o» has one reading (inclusive), and «o» alone can be read as inclusive or exclusive (P5). In new text, write «A, B o ambos», or «A o B, pero no ambos». In a rewrite, «y/o» stays: it is exact, and replacing it with «o» opens a second reading.
- **No structure copied from English.** «Es requerido» for «es obligatorio» or «es necesario»; a pasiva perifrástica carried over from an English source (the Guía 2024, pp. 99 to 100, calls the «ser» passive correct but rigid and far from everyday use); «noun + a + infinitive» («tareas a realizar», which the GNOME guide calls a construction to avoid in documentation; write a relative clause, with the actor where the text states it: «las tareas que el operador debe realizar»); an explicit «usted» in every sentence, which the LibreOffice guide notes Spanish does not need. In new text, write the Spanish structure. In a rewrite, change a structure only when the meaning, the force (P4), and the actor (P2) stay the same.
- **Foreign words.** An unadapted foreign word that is not code, a product name, or an interface label goes in a marked type, usually italics (Guía 2024, p. 164); the house rules decide the type. Code, commands, and identifiers keep their code format (M1).
- **The semicolon** is not banned. It separates items that contain commas, and it joins two clauses that belong together. A chain of three or more clauses joined by semicolons is a signal to look at the sentence under [L1](legibility-rules.md); a semicolon after a lead that becomes a period is a split (M4).
- **Parentheses** are not limited. A reference, an identifier, an acronym, or a short gloss in parentheses is normal. A condition, an exception, or an instruction in parentheses is a signal: check that the condition stays attached to its statement (P5) and that the instruction keeps its force (P4).

---

## 4. Regional neutrality

When the house rules name no variant, new text uses international Spanish. The table below is guidance for new text when the glossary is silent; it is this skill's own choice. In a rewrite, a regional or variant word stays as it is: a change is a term question for the owner (M6), unless the house rules or the glossary map the word; and a set that uses two words for one thing has a term question (P1).

| Concept | Regional variants | International choice |
|---|---|---|
| Computer | ordenador, computadora, computador | Decide in the glossary |
| Power outlet | enchufe, tomacorriente | toma de corriente |
| Turn on equipment | prender | encender |
| Tire | llanta, goma, cubierta | neumático |
| Drive a vehicle | manejar | conducir |
| Park a vehicle | aparcar, parquear | estacionar |
| Computer file | fichero | archivo |
| Mobile phone | móvil, celular, teléfono móvil, teléfono celular | Decide in the glossary |
| Push a button | pulsar, presionar, oprimir, apretar | Decide in the glossary («pulsar» is usual in Spain; «presionar» is understood in every country) |
| Gasoline | nafta, bencina | gasolina |
| Water tap | grifo, llave, canilla | Decide in the glossary |

- Never use «equipo» as the international word for a computer. In technical text «equipo» already names equipment («apagar el equipo», «equipo de protección»), and it also means a team: one name for two things (P1).
- «Apretar» also means to tighten a fastener; for a button, «pulsar» or «presionar» keeps the two actions apart.
- The ETS prototype leaves the spelling variation between Iberian and American Spanish unregulated and asks only for consistency in the text (Gobbi 2014, p. 103). This skill asks the same: one variant for the set.

---

## 5. Anglicisms, false friends, and words the authorities advise against

The lists below keep three levels of authority apart. Only the first level can support a statement that the academies censure or advise against a use, and only as the row says. Fundéu interprets and restates the works of the academies; cite it by name and by the year of its note. The third level is this skill's own preference: report it as guidance of this skill, never as an error.

**What the lists license.**

- **New text, glossary silent:** use the word in the last column (L7).
- **A rewrite:** the lists license no swap. The word of the original stays, and the delivery records a minor finding (P6), or a term question when the word names a thing, a role, a state, or an action of the subject field (M6). When the word has two readings in its context (column "Two readings to watch"), record an open question (M5); the reading that the calque suggests is not a fact.
- **A glossary term** is used as the glossary writes it, anglicism or not.

### Level 1: positions of the academies (RAE and ASALE)

| Word | Position | How it was read | Two readings to watch | New text |
|---|---|---|---|---|
| a nivel de | Admissible for a height or a rank; not advisable in cultivated use where it stands for «en», «con respecto a», and similar phrases (DPD) | DPD as Fundéu (2021) reports it, read on fundeu.es | «a nivel de red»: the network layer of a protocol stack (a real level), or «en cuanto a la red» | Keep it for a real level; otherwise «en», «en cuanto a». Never call it incorrect. |
| billón | 10¹²; English "billion" is «mil millones» or «millardo»; in the Spanish of the United States the academic dictionary records «billón» as 10⁹ (DPD and DLE) | As Fundéu (2022) reports them, read on fundeu.es | 10¹² or 10⁹, in a text translated from English or written in the United States | «mil millones» for 10⁹; «billón» only for 10¹² |
| deber de + infinitive | Used mostly for supposition; for obligation «deber» is preferred, and «deber de» is no longer censured (DPD, 2nd edition) | As Fundéu (2025) reports it, read on fundeu.es | Obligation or supposition ([P4](precision-rules.md#p4-exact-force)) | «deber» for an obligation; never «deber de» for an obligation |
| el mismo, la misma (as a pronoun) | Often unnecessary and inadvisable in style (DPD, 2nd edition; the NGLE recommends avoiding it). The Guía 2024, p. 121, advises reducing «el mismo» and similar references to distant expressions, because they create indeterminacy. | DPD and NGLE as Fundéu (2026) reports them; Guía 2024 read directly | Two candidate antecedents ([P3](precision-rules.md#p3-one-referent)) | A pronoun, a possessive, or a demonstrative with one referent, or the noun again |
| en base a | Admissible, with other phrases preferred in cultivated use, among them «sobre la base de» and «según»; «con base en» is adequate; the cross «con base a» is not (DPD, 2nd edition). The Guía 2024, p. 40, lists «en base a» among the old-fashioned prepositional phrases to avoid. | DPD as Fundéu (2025) reports it; Guía 2024 read directly | | «según», «a partir de», «sobre la base de». Never call «en base a» incorrect. |
| eventualmente | Means «incierta o casualmente», not «finalmente» (DLE). Search summaries of the DPD, not read at the source, call the sense «finalmente» a censurable calque. | DLE as Fundéu (2024) reports it; DPD from a search summary | 'possibly' or 'finally' | «finalmente», «con el tiempo», or a date; «eventualmente» only for 'possibly' |
| aplicar (intransitive) | The DLE added in December 2019 the senses 'present an official application' and 'be valid or relevant for'; both are valid | As Fundéu (2020) reports it, read on fundeu.es | «El parche aplica a la versión 2»: it is relevant to version 2, or it is installed on it | «ser aplicable a», «afectar a», «solicitar»; «aplicar» for applying a coat, a patch, or a setting (own preference) |
| chequear | The DLE and the Diccionario de americanismos record «chequear» and «checar». Search summaries of the DPD, not read at the source, call it an anglicism with several Spanish equivalents, which differ in meaning. | DLE as Fundéu (2011) reports it; DPD from a search summary | The equivalents differ in meaning: «chequear» can stand for any of them | The verb of the exact action; see [near-synonym traps](near-synonym-traps.md) |
| remover | The senses 'move a thing from one place to another' and 'remove a person from a post' are standard (DPD, from a search summary; Fundéu, 2023, read) | DPD from a search summary; Fundéu read on fundeu.es | 'take away' or 'stir' | «retirar» for taking a part out of its place (own preference) |
| severo, for «grave» | «Severo» means hard in treatment or rigid in applying a rule; used for «grave» or «importante» it is an inappropriate calque of English "severe" (DPD) | DPD as Fundéu (2021) reports it, read on fundeu.es | «un error severo»: serious, or strict | «grave»: «un fallo grave» |
| realizar, for «darse cuenta» | A censurable calque of English "realize" (DPD) | Search summary only, not read at the source | | «darse cuenta de» |
| sensitivo, for "sensitive" | Avoid the senses copied from English; «sensible» is the Spanish word (DPD) | Search summary only, not read at the source | | «sensible»: «un sensor sensible a la luz», «datos sensibles» |
| y/o | A calque of "and/or", usually unnecessary (DPD) | Search summary only, not read at the source | | See [section 3](#3-orthography-and-punctuation-that-technical-text-gets-wrong): «A, B o ambos» |

Positions marked "search summary only" were known in 0.1.0 from search summaries of the RAE pages, which could not be opened, and could not be opened in this session either. Check the entry at the source before you quote it or call a use an error.

**Foreign words with a Spanish equivalent.** The Guía 2024 (pp. 162 to 163) recommends promoting the Spanish word when Spanish has one with the same meaning, and records that some pairs coexist. The test is the same meaning: «cortafuegos» and «firewall» name the same thing; «soporte» and «support» do not (level 2). In new text, use the established Spanish term when the glossary is silent and the meaning is the same; never translate a product name, a command, an API name, or an interface label (M1).

### Level 2: recommendations of Fundéu

Read on fundeu.es in this session. Cite each one by name and by the year of its note.

| Word | Fundéu recommendation (year) | Two readings to watch | New text |
|---|---|---|---|
| soportar, soporte (computing) | A false friend of English "support"; use «admitir», «ser compatible con», and, for the service, «asistencia técnica» or «servicio al cliente» (2011) | «El soporte admite 200 kg» is the Spanish sense, a load; «El sistema soporta dos formatos» is the calque | «admitir», «ser compatible con»; «soportar» for a load or a stress |
| resetear | A verb that computing used first, close in meaning to «reiniciar» (2024) | 'restart' or 'restore the factory settings' | «reiniciar» for a restart; «restablecer la configuración de fábrica» for a reset to the defaults |
| testar, testear | Adequate for 'submit to a test'; «testear» is used mostly in Argentina, Bolivia, Chile, Paraguay, and Uruguay; «testar» also means 'make a will' (2015) | | «probar», «someter a prueba» (own preference, for regional neutrality and one sense). The other alternatives that the note names are not variants of each other: choose the verb of the exact action. |

### Level 3: preferences of this skill

No authority statement against these uses was found, or the authority accepts the word. The preference serves one meaning for each word (P1, P6) or regional neutrality (L7).

| Seen in drafts | Meaning intended | New text | The difference |
|---|---|---|---|
| setear | set a value | «ajustar», «configurar», «establecer» | No entry found in the works read; «ajustar» and «configurar» are the Spanish verbs |
| asumir (que) | assume | «suponer»: «se supone que», «partimos del supuesto de que» | «Asumir» also means to take on a task or a responsibility; «suponer» states only an assumption (P4, P8). In a rewrite, an original «se asume que» stays (M6), and a rewrite never introduces it. |
| actual, actualmente | actual, actually | «real», «en realidad» | In Spanish they mean 'current' and 'currently'. In a rewrite, «el valor actual» has two readings when the original may be a translation: open question. |
| consistente | consistent | «coherente», «uniforme» | «Consistente» also means 'solid' and 'consisting of' |
| librería (software) | library | «biblioteca» | «Librería» also names a bookshop; the glossary decides where the field uses «librería» |
| salvar (un archivo) | save | «guardar» | «Salvar» also means to rescue or to overcome; an interface label keeps its wording (M1) |
| resumir (un proceso) | resume | «reanudar» | «Resumir» means to summarize: «resumir la sincronización» has two readings in a rewrite |
| ítem | item | «elemento» | «Ítem» is Spanish; «elemento» is the common word. Where «ítem» is a defined term (a questionnaire, a test), it stays. |
| en orden a | in order to | «para» | The plain word |
| es requerido | is required | «es obligatorio», «es necesario», or «debe» with its subject | The English passive leaves the force between obligation and necessity; choose the force ([P4](precision-rules.md#p4-exact-force)) |

---

## 6. Vocabulary for new text

The tables in this section are guidance for **new text when the glossary is silent**. They never license a swap in a rewrite: there, a change of word is a term question for the owner (M6), and a word that is wrong for the meaning is a finding under [P6](precision-rules.md#p6-the-exact-word). Every row states the difference between its words: a pair that maps two words with different meanings to one is the defect that the method exists to prevent.

### Verbs for an action

The verb in the first column keeps the meaning in the second column. The words in the third column are true variants of that action, or variants with the difference stated in the last column. A glossary can replace any row.

| Verb for new text | The meaning it keeps | Variants set aside in new text | The difference |
|---|---|---|---|
| retirar | Take a part out of its place | quitar, sacar | «Quitar» and «sacar» are variants. «Extraer» adds force or a tool (a puller), or, in software, extracting data: not a variant. «Remover» also means to stir (section 5). |
| instalar | Put a part in its working position, fixed or connected | poner, meter | «Poner» and «meter» are informal variants. «Colocar» states only a position: use it when the part is only placed. In software, «instalar» a program is its own sense. |
| desmontar | Separate an assembly into its parts | desarmar, desensamblar | Variants. In software, «desmontar» a file system is its own sense. |
| montar | Join parts into an assembly | armar, ensamblar | Variants. In software, «montar» a file system is its own sense. |
| sustituir | Take out a part and install another in its place | reemplazar | «Reemplazar» is a variant. «Cambiar» also means to modify a setting: set it aside here. «Reponer» means to put back or to replenish a consumable: not a variant. |
| comprobar | Confirm that a condition is true | chequear, checar | «Chequear» and «checar» are regional variants (section 5). «Verificar», «revisar», and «asegurarse de» are not variants: see the note below the table. |
| inspeccionar | Look at a part to find damage | mirar, examinar | «Mirar» is informal. «Examinar» can include tests and measurements; use it when they are part of the action. |
| medir | Get a value with an instrument | tomar la medida de | The longer form says the same (L3). |
| ajustar | Set a parameter to a stated value | setear | «Setear» is level 3 in section 5. «Configurar» sets the parameters of a resource as a whole, «ajustar» one value: not a variant. «Ajustar» also means to fit or tighten a part: in a procedure on fasteners, use «apretar». |
| apretar | Increase the torque on a fastener | ajustar | «Ajustar» also means to set a value. «Atornillar» drives a screw into its thread, not to a torque: not a variant. |
| aflojar | Decrease the torque on a fastener | desapretar | «Soltar» releases the part completely, or lets go of a handle: not a variant. |
| conectar | Make an electrical or a data connection | enchufar | «Enchufar» is the plug connection only. «Acoplar» joins two mechanical parts with a coupling: not a variant. |
| desconectar | Break an electrical or a data connection | desenchufar | «Desenchufar» is the plug connection only. |
| encender | Give power to equipment with its switch | prender | «Prender» is a regional variant (section 4). «Activar» enables a function or a mode: not a variant. |
| arrancar | Make a motor or a machine start to run | poner en marcha | Variant. «Iniciar» starts a process, a session, or a sequence: not a variant. |
| detener | Make a motor, a machine, or a process stop | parar | Variant. «Frenar» slows down, and does not say that the motion ends. |
| pulsar, presionar | Push a button or a key | oprimir | Regional variants: the glossary chooses one form for the set (section 4). «Apretar» also tightens a fastener. «Mantener pulsado» and «hacer clic» are other actions. |
| girar | Move a part around its axis | dar vueltas a | «Dar vueltas a» says that the part makes full turns. In computing, «rotar» names replacing keys, credentials, or logs on a schedule: never «girar» there. |
| usar | Do a task with a tool or a material | utilizar, emplear, hacer uso de | Variants; «hacer uso de» is longer (L3). |
| limpiar | Remove dirt | asear | «Lavar» says that water or another liquid is used: use it when that is the fact. |
| desechar | Discard as waste | tirar, botar | Informal and regional variants. «Eliminar» also means to delete data or to remove a cause: not a variant. |
| mostrar | Make a value visible on a screen | visualizar | Variant. «Desplegar» means to deploy in computing, and to display only in some regions. «Indicar» is what a gauge or a lamp does: use it there. |
| seleccionar | Choose an option in an interface | elegir, escoger | «Seleccionar» is the act in the interface; «elegir» and «escoger» name the decision. |
| guardar | Store data | salvar | «Salvar» is level 3 in section 5. «Grabar» records sound or video, or writes to a medium: not a variant. |

«Ejecutar» is kept for software: a program, a command, or a job runs.

**Verbs that look interchangeable and are not.** These verbs differ in meaning, and no row above folds them into one: «comprobar», «verificar», «revisar», «asegurarse de» (to make a condition true, not only to check it); «apagar», «desactivar», «cortar la alimentación»; «lubricar», «engrasar», «aceitar» (the specific verb names the lubricant); «llenar», «rellenar»; «vaciar», «drenar»; «fijar», «sujetar», «asegurar»; «hacer», «realizar», «efectuar», «llevar a cabo», «ejecutar». [Near-synonym traps](near-synonym-traps.md) is the place for pairs of this kind.

### Shorter words for wordy phrases (L3)

| Wordy | Shorter | The difference |
|---|---|---|
| con anterioridad a, previamente a | antes de | None |
| con posterioridad a, posteriormente | después de, después | None |
| a fin de, con el objeto de, al objeto de, con la finalidad de | para | None. The Guía 2024 (p. 40) lists «al objeto de» among the old-fashioned phrases to avoid. |
| en caso de que, en el supuesto de que | si | The mood changes from subjunctive to indicative; the condition stays (P5) |
| mediante, por medio de | con | «Con» also means 'together with': «Retirar la tapa con la junta» has two readings. Keep «mediante» where «con» would have two readings. |
| dado que, debido a que | porque | «Dado que» presents the cause as known to the reader |
| no obstante, sin embargo | pero | «Pero» joins the two clauses in one sentence |
| asimismo, igualmente | también | «Igualmente» also means 'in the same way' |
| la totalidad de | todos, todas | None |
| en la actualidad | actualmente, hoy | None |
| se encuentra situado en | está en | None |
| dicho, el citado, el mismo | a pronoun, a possessive, or a demonstrative with one referent; the noun again when there are two candidates | See «el mismo» in section 5 and [P3](precision-rules.md#p3-one-referent) |
| a la mayor brevedad, de forma periódica | A stated time or interval: «en 24 horas», «cada 50 horas» | Not a swap: the value is a fact. Without it, new text asks the owner, and a rewrite keeps the phrase with an open question (P5) |

### Nominalizations and empty verbs

The pattern is an empty verb («proceder a», «efectuar», «realizar», «llevar a cabo», «dar», «hacer») with a noun that holds the action. In new text, write the action as a verb.

| Before | After |
|---|---|
| Proceder a la realización de la limpieza del filtro. | Limpiar el filtro. |
| Efectuar una comprobación del nivel de aceite. | Comprobar el nivel de aceite. |
| Llevar a cabo la medición de la tensión. | Medir la tensión. |
| Dar un apriete de 10 N·m al tornillo. | Apretar el tornillo a 10 N·m. |
| Hacer la desconexión del cable de tierra. | Desconectar el cable de tierra. |
| Realizar la rotación de las claves de acceso. | Rotar las claves de acceso. |
| La apertura de la válvula produce la bajada de la presión. | Al abrirse, la válvula hace bajar la presión. |

The Guía 2024 advises avoiding verb-and-noun periphrases where one verb says the same (p. 79), and nominalizations that are ambiguous (p. 35). The European Commission booklet «Cómo escribir con claridad» gives the same advice.

**What a nominalization hides.** A noun made from a verb carries no actor (P2), and its «de» complement can name the one who acts or the one acted on (Guía 2024, pp. 35 and 101). «La autorización del administrador es obligatoria» can mean that the administrator authorizes, or that the administrator's account must be authorized. New text writes the verb with its actor: «El administrador debe autorizar la operación», when that is the fact. In a rewrite, turning a nominalization into a verb is permitted only when the original states the actor, or the actor is unknown, irrelevant, or everyone; otherwise keep the noun and record an open question (M3, M5). A nominalization that names a thing stays: a heading («Sustitución del filtro»), a document title, or a glossary term («par de apriete»).

---

## 7. Inclusive language

Inclusive language is a house rule. The owner's policy decides; this section states the options and the default for new text.

**The options, as the Guía 2024 (pp. 89 to 93) describes them.**

- The generic masculine. It is a grammatical value of the language that includes male and female referents, and it does not exclude (pp. 91, 93).
- Collective and epicene nouns («el personal técnico»). Useful where the meaning is the same, which it often is not; a collective does not take a numeral («tres operadores», never «tres personales de operación») (pp. 90 to 91).
- «Persona» with an adjective («las personas usuarias»). Artificial outside a few contexts, and not always equivalent (p. 92).
- Double mention («los operadores y las operadoras»). Not ungrammatical; uneconomical, unnecessary, and sometimes inexact (pp. 89 to 90).
- «@», «x», and the ending «-e». The «@» is not a linguistic sign, the «x» represents no vowel, and the ending «-e» breaks the grammatical system and has not become general (pp. 92 to 93).
- Dropping the article to avoid a masculine form changes the content (p. 93): «El aviso se envía a técnicos de guardia» does not say that every technician on call gets it; «El aviso se envía a los técnicos de guardia» does.

**Default for new text.** Use a role noun or a collective when it means the same and is not much longer; otherwise the generic masculine stays. Never «@», «x», or «-e» endings: they cannot be read aloud and they break search. No slashed doublets («los/as operadores/as»): this is this skill's own choice, because a reader cannot read them aloud and a translator has to rebuild them.

**What a collective can change.** A plural of persons is distributive: «Los operadores deben firmar el registro» means that each operator signs. A collective can be read as the group acting once: «El personal de operación debe firmar el registro» can mean one signature for the team (P5). In new text, where each person must act, write «cada operador» or keep the plural.

| Role plural | Collective or role noun | What changes |
|---|---|---|
| los técnicos | el personal técnico | Distributive to collective: check P5 |
| los operadores | el personal de operación | Distributive to collective: check P5 |
| los supervisores | el personal de supervisión | Distributive to collective: check P5 |
| los trabajadores | el personal | Distributive to collective: check P5 |

**In a rewrite.** Changing a role name is a rename ([M6](meaning-protection.md#m6-do-not-rename)): it happens only where the owner's house rules direct it, each change goes into the `--expected` file (`~ los técnicos => el personal técnico`), and each sentence is read again for the distributive reading (P5) and for an added or dropped article (M3).

---

## 8. Safety label schemes

The safety label scheme is a house rule: one scheme for each document set, decided by the owner from the standard that applies to the product. This section covers only the choice of the scheme and the label; how to write a safety message (what comes first, the risk and its consequence, where the message goes) is in [text types](text-types.md).

| Scheme | Labels and levels | Origin |
|---|---|---|
| Default of this skill | ADVERTENCIA: a risk of injury or death. PRECAUCIÓN: a risk of damage to equipment or loss of data. NOTA: information that is not a safety message. | This skill's own choice. No standard read for this skill defines ADVERTENCIA and PRECAUCIÓN as this pair. The split by what is at risk (people, or equipment) is also the split of the ETS prototype. |
| ISO 3864-2 | Three levels of risk to people (DANGER, WARNING, CAUTION); the Spanish words are a house rule (often PELIGRO, ADVERTENCIA, and PRECAUCIÓN or ATENCIÓN) | Only a sample of the 2004 edition with its 2011 amendment was seen, in the research for 0.1.0. The current edition was not read. |
| ISO 3864-2 with a level for property damage | The three ISO levels, and a fourth word for damage to property, as ANSI Z535 adds one in English | ANSI Z535 was not read; it is known from secondary descriptions. The Spanish word for the fourth level is a house rule. |
| ETS | PELIGRO: risk to people. PRECAUCIÓN: risk to equipment. | Gobbi 2014, rule 7.4, p. 141 |
| The project's own scheme | As the project defines it | The owner |

- ADVERTENCIA is the top level of the default scheme and, where a set renders the ISO levels as PELIGRO, ADVERTENCIA, and PRECAUCIÓN, the middle level; PRECAUCIÓN then names a risk to people in one scheme and a risk to equipment in the other. Never mix the two in one set: a reader of the ISO scheme reads a default ADVERTENCIA as a lower risk than it is.
- In the default scheme, when a risk to people and a risk to equipment both apply, use ADVERTENCIA.
- NOTA is not a signal word in any source read for this skill; it is a label for information.
- Check the standard that the product follows before you set the scheme. A qualified person validates every safety message before use.

**In a rewrite.** A label states a level of risk, which is part of the force and the status of the message (M4). Changing «ATENCIÓN» to «ADVERTENCIA» changes the level, also when the new label belongs to the set's scheme and the old one does not. Change a label only where the house rules map the old label to the new one; otherwise keep it, record a finding, and record an open question with the level that each label would state.

---

## 9. The glossary

**Precedence.** The project glossary, then the house rules, then the vocabulary guidance of this file (new text only), then common Spanish in its first meaning. A glossary term is used exactly as the glossary writes it, including its capitals, its accents, and its number (M1). Where the glossary is silent, the names used are candidates, delivered as glossary additions.

**Columns.** One row for each thing, role, state, and action. The columns follow [P1](precision-rules.md#p1-one-name-for-one-thing). `lint.py` reads the term column and the not-to-use column under English or Spanish names (for example "Term" or «Término», "Do not use" or «No usar»; the full list is in [`scripts/README.md`](../scripts/README.md#lintpy)). For a Spanish-speaking user, a delivered glossary uses the Spanish names: «Término», «Definición», «No usar», «Contexto», «Estado».

| Column | Content |
|---|---|
| Term | The glossary name, in the singular, as the set writes it |
| Definition | One sentence, one meaning |
| Do not use | The names that this term replaces, each with the condition under which the mapping applies, if any |
| Context | Where the term applies: a component, a product, a document, a text type |
| Status | candidate or approved («candidato», «aprobado» in a Spanish delivery) |

Optional columns: type (technical noun, technical verb, interface label, status word), short form (an acronym or a short name for a long term), and source (a parts catalog, a product label, a standard, the owner).

**What a glossary row does in a rewrite.** A row maps an old name to a new one only when it gives both names and its context applies to the sentence ([P1](precision-rules.md#p1-one-name-for-one-thing)). Each approved mapping becomes a line in the `--expected` file (`~ cartucho => cartucho filtrante`). A candidate maps nothing: the original name stays, and the delivery records a term question.

**When a glossary term breaks guidance of this file.** A glossary term can be an anglicism, a long chain of «de» complements, or a regional word. Use it as written. Record a term question if a short form would help the reader, and never rename the term on your own (M6).

**Example of delivered glossary additions.**

| Término | Definición | No usar | Contexto | Estado |
|---|---|---|---|---|
| réplica de lectura | Nodo que recibe una copia de los datos del nodo principal y atiende solo consultas de lectura | réplica secundaria, nodo esclavo | Clúster de base de datos | candidato |
| cartucho filtrante | Pieza sustituible del filtro | cartucho, elemento filtrante | Bomba de refrigerante | candidato |
| retirar | Separar una pieza del lugar donde está instalada | quitar, sacar | Procedimientos de mantenimiento | candidato |
| reiniciar | Detener un servicio y volver a iniciarlo, sin cambiar su configuración | resetear | Operaciones | candidato |
