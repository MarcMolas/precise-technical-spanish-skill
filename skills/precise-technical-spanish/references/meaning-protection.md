# Meaning protection: M1 to M7

The M rules apply to every rewrite: any change to existing text, from one word to a full document set. They are strict. A rewrite changes how the text says something, never what it says. Only the owner can change what a text means. A rewrite applies the owner's recorded facts of kind reading or term and cites each one in its finding; a fact that would change what the original states is a correction, which goes to the owner and not into the text ([the owner's facts](#the-owners-facts)). A fact or a direction of the owner counts only when it is recorded: in the facts file, in the approved glossary, or in the house rules.

When an M rule conflicts with a [precision rule](precision-rules.md) (the original is ambiguous, and P3 asks for one referent), the M rule wins: keep the ambiguity and record an open question. When an M rule conflicts with a [coherence rule](coherence-rules.md) or a [legibility rule](legibility-rules.md), the M rule wins.

This file has the M rules by depth of a rewrite, the seven rules, how to handle ambiguity and open questions, how to record and apply the owner's facts, the protocol of the independent check, and the large document set workflow in detail. The checks for each rule are in the [review checklist](review-checklist.md). The examples are invented Spanish text; "weak" is a rewrite that breaks the rule, "precise" is one that keeps it.

---

## The M rules by depth

The owner chooses the depth of a rewrite: how far the writer can go beyond the words of each sentence. There are three depths: **edit** («edición»), **restructure** («reestructuración»), and **cold-reader rewrite** («reescritura para un lector nuevo»). If the owner does not choose, use edit and say so. Each depth permits what the depth above it in the table permits, and more.

| Depth | The writer can change | The writer cannot change |
|---|---|---|
| edit | Words inside sentences; punctuation; splitting and joining sentences; inside a table cell or list item, a chain of independent statements becomes sentences in the same cell, when each already has its subject and verb and no word is added | The order of sentences and paragraphs; no sentence is added |
| restructure | Everything of edit, and: the order of sentences in a paragraph and of paragraphs in a section; splitting and merging paragraphs; an orientation sentence at the start of a section, a paragraph, a table, or a list; a frame for an enumeration; a definition or gloss moved to the first use, or added from the glossary, from the same document set, or from a term fact; inside a cell or item, the order of its segments, sentences or labeled segments, and a label that names what the text already makes explicit («Estado:», «Desde:», «Condición:»); [cell mode](coherence-rules.md#cell-mode) for a cell or item with more than one statement, with a subject repeated from the same cell and a fragment completed within the limits of [M3](#completing-a-fragment); a list written in running text becomes a vertical list where the house rules permit new lists | Headings, their order, and section numbers; numbered items and their numbers; table rows and columns; identifiers; content does not move to another section; nothing is removed |
| cold-reader rewrite | Everything of restructure, and: an introduction or an overview, a glossary section, content moved between sections, sections reordered | Nothing of this row before the owner approves an outline: the sections in their new order, one line each, and what moves where |

These rules hold at every depth:

- **An order that carries meaning is protected:** the steps of a procedure, an order of precedence, a chronological record, a numbered list of requirements, also inside a cell. Reorder only what has no such meaning. If you cannot tell, do not reorder, and record a question.
- **An orientation sentence, a frame, a label, and a gloss add no content.** They announce, name, or repeat what the block or the document set already states: no new fact, claim, value, condition, actor, or cause. Each one is listed in the delivery with its source (the statements that it announces, or the glossary entry or section that it comes from), so that the reviewer can check it. With the [completion of a fragment](#completing-a-fragment), these are the defined exceptions to M3. Connecting words stay under M3: add one only for a relation that the original states.
- **After a reorder, check what the new order implies.** Moving a sentence can suggest a time order or a cause that the original does not state, and can change what a pronoun, a definite noun phrase («el traslado», «la versión»), or an omitted subject points to. Read the reordered block against M3 and P3.
- **M2 is checked by section from restructure depth up:** each statement of the original is found somewhere in the same section of the rewrite.
- **The independent check (M7) is required from restructure depth up,** for every kind of text.
- **Length.** The length line reports the ratio twice: with everything, and without the added orientation sentences, frames, labels, and glosses. The growth signal (more than about 10%) applies to the second figure. In cell mode, the line also reports the words that repeated leads and subjects add, apart from the orientation words. The length figures in this file are the English ones, kept for Spanish as provisional signals, not calibrated.

---

## M1 Protected content stays identical

**Rule.** These keep their form in a rewrite: code blocks; inline code and identifiers; placeholders in commands and examples (`<token>`, `<USUARIO>`); numbers and units, as written; dates; versions; references and requirement identifiers; requirement keywords; quoted text and text of record; defined terms and fixed names; links; and the headings, tables, and lists to which other text refers. No protected item is dropped, changed, or invented.

M1 protects each item's form and presence, not its count. When a split needs it, the new sentence repeats the requirement keyword, the lead, the defined term, the identifier, or the inline code span, so that the new sentence keeps its force (M4) and its referent (P3).

**Why it matters.** Other text, other documents, tests, and contracts point to these items. A changed number is a changed fact, and a changed heading breaks every link to it. A model fills in a placeholder as readily as it invents a number, and a filled placeholder turns a template into a wrong instruction.

> Original: El sistema emisor DEBE incluir el campo `idExpediente` en cada notificación (véase §3.4).

> Weak rewrite: El sistema emisor tiene que incluir el campo idExpediente en cada notificación (véase el apartado 3.4).

> Precise rewrite: The original stays as it is. It has one idea, one actor, and one keyword with a clear scope.

The weak rewrite lowered the keyword to a word of force that the document's convention does not define, removed the code formatting of an identifier, and changed the form of a reference that a script or a reader can search for.

**A split that repeats a protected item.**

> Original: El nodo DEBE verificar la firma de cada bloque y, cuando la firma no sea válida, descartar el bloque y registrar el evento `firma-invalida`.

> Precise rewrite: El nodo DEBE verificar la firma de cada bloque. Cuando la firma no sea válida, el nodo DEBE descartar el bloque y registrar el evento `firma-invalida`.

The verbs have different conditions (the check always, the discard only for an invalid signature), so the split is right (L1). The second sentence repeats the subject and the keyword, so that the second obligation keeps its force; without the repeated «DEBE», «el nodo descarta el bloque» would read as a description. The subjunctive «no sea» stays as the original has it. `integrity.py` reports the repeated keyword as information, not as a failure.

**Numbers.** A number is protected as written, not only by value. «1.500», «1500», and «1 500» are three forms; in a document whose decimal sign is the point, «1.500» can also be read as one and a half. «2,5» and «2.5» differ in the decimal sign. A change of decimal sign or of digit grouping is a change of protected content, never a silent correction: when the house rules direct a format conversion, authorize each change in the `--expected` file (`~ 1.500 => 1500`), or run `integrity.py` with the option `--normalize-numbers`, which compares numbers by value and lists each format change. That option never converts a form whose reading it cannot decide, such as «1.500» or «12,500»: it reports the form as ambiguous, and its change goes into the `--expected` file. Code keeps its own number format whatever the house rules say for prose.

**Requirement keywords.** The document's convention decides which words are keywords: English RFC 2119 and RFC 8174 keywords kept in English uppercase, Spanish forms that the document declares («DEBE», «NO DEBE», «DEBERÍA», «PUEDE», …), or none. `integrity.py` checks the English set and the usual Spanish uppercase forms, each with the negation that belongs to it («NO DEBE», «NUNCA PODRÁ»); a keyword set that the document declares goes to `integrity.py --keywords FILE`, one keyword per line, so that each declared keyword is checked as written. A rewrite never translates a keyword from one convention to the other.

**What the script does.** `integrity.py` reports an item of the original that the rewrite does not have at all as a failure, an item that only the rewrite has as a failure, fewer occurrences as a warning, and more occurrences as information. It also fails a number whose unit or comparison sign changed («5 kg» to «5 g», «≤ 10» to «≥ 10») and an item that moved to another cell of a table, and warns when the rows of a table were only reordered or an item moved to another section. A difference that the owner authorized (a rename under the approved glossary, a format change that the house rules direct, an item that the gloss of a term fact brings) goes into a file for `--expected` (`+ TOKEN`, `- TOKEN`, `~ OLD => NEW`; each line authorizes one occurrence, and a line that ends with ` xN` authorizes N), and the script reports it as authorized. The script finds project reference tokens only with their pattern (`--ref-pattern`) and does not check placeholders outside code spans; compare those by hand. A number written as a word («tres») is not compared with a figure.

The checks for M1 are in the [review checklist](review-checklist.md#m1-protected-content-stays-identical).

---

## M2 Drop nothing

**Rule.** Every statement, condition, exception, qualifier, and reference of the original is in the rewrite. At edit depth, each one is in the same block. From restructure depth up, each one is in the same section, because sentences and paragraphs can move within it.

**Why it matters.** A dropped exception turns a rule into a broader rule. A dropped qualifier («como mínimo», «cuando la ley lo permita», «en su caso») changes what passes a test. A rewrite that is more than about 25% shorter than its original needs this rule checked block by block.

> Original: A menos que el cambio afecte a la base de datos de pagos, el operador de guardia aplica cada parche de seguridad en un plazo de 2 días hábiles desde la publicación del parche.

> Weak rewrite: El operador de guardia aplica cada parche de seguridad. El plazo es de 2 días hábiles desde la publicación del parche.

> Precise rewrite: El operador de guardia aplica cada parche de seguridad en un plazo de 2 días hábiles desde la publicación del parche, a menos que el cambio afecte a la base de datos de pagos.

The weak rewrite dropped the exception. A patch that affects the payments database now has the same 2-day limit. The precise rewrite keeps «a menos que» with its subjunctive. («En un plazo de 2 días hábiles» stays as worded: whether the day of publication counts is a question for the owner, not for the writer.)

The checks for M2 are in the [review checklist](review-checklist.md#m2-drop-nothing).

---

## M3 Add nothing

**Rule.** Add no actor, cause, time order, restriction, obligation, permission, example, or value beyond the original and the owner's recorded facts of kind reading or term. Typical added words: «después», «entonces», «por tanto», «porque», «solo», «debe», «puede», «siempre». Three small changes add meaning in the same way: a changed article («un» for «el», or the reverse), a changed grammatical number (singular for plural, or the reverse), and a moved negation («exige que el cliente no cifre la carga» for «no exige que el cliente cifre la carga»). The defined exceptions are an orientation sentence, a frame, a label, or a gloss at restructure depth or above, which announces or repeats what the document set already states and is listed with its source ([the M rules by depth](#the-m-rules-by-depth)), and the [completion of a fragment](#completing-a-fragment) within its limits. A fact that supplies a value, an actor, a status, or the support of a claim that the original does not state, or that says that the original is wrong, out of date, or overstated, is a `correction`: the rewrite keeps the original statement, records a finding, and lists the correction for the owner with the wording ready to apply; the owner changes the source ([the owner's facts](#the-owners-facts)). In new text, written from the owner's facts, the facts are the content, and this limit does not apply.

A relation that a chain of clauses leaves unstated stays unstated: a split adds no «porque», «por tanto», «después», or «para que» unless the original states the relation. A count in a frame («tres condiciones», «Cambios (cuatro):») is a value: a wrong count is an added wrong figure, and a frame gives a count only under the test of [C6](coherence-rules.md#c6-frame-lists-sequences-and-dense-items).

**Why it matters.** Short sentences invite connecting words, and each connecting word states a relation. When the original does not state that relation, the rewrite has added a fact.

> Original: Cuando el enlace principal cae, el encaminador activa el enlace de reserva y envía una alerta al centro de operaciones.

> Weak rewrite: Cuando el enlace principal cae, el encaminador activa el enlace de reserva. Después, el encaminador envía una alerta al centro de operaciones.

> Precise rewrite: The original stays as it is.

«Después» adds a time order. The original does not say whether the alert goes before, after, or at the same moment as the switch to the backup link, and a test written from the weak rewrite checks an order that the router does not promise.

The table of words that a rewrite adds, with what each one adds and when it is correct, is in the [trap list](near-synonym-traps.md#words-that-a-rewrite-adds). The checks for M3 are in the [review checklist](review-checklist.md#m3-add-nothing).

### What a Spanish rewrite adds or changes without noticing

These changes look like style, and each one changes what the text states. The writer checks each one under M3 and M4, and the independent check reads for each one. A change of this kind is correct only when the original states the new reading, or a reading fact or a house rule directs it.

| Change | Original | Rewrite | What changed |
|---|---|---|---|
| Mood | El administrador elige un nodo que tenga la réplica completa. | El administrador elige un nodo que tiene la réplica completa. | The subjunctive leaves open whether such a node exists; the indicative states that one exists. |
| Mood | Si el pago se rechazara, el sistema avisaría al cliente. | Si el pago se rechaza, el sistema avisa al cliente. | A remote hypothesis became specified behavior. |
| Tense | La versión 3 firmará los lotes. | La versión 3 firma los lotes. | A plan became a fact, or specified behavior. |
| Tense | La auditoría ha detectado dos accesos indebidos. | La auditoría detectó dos accesos indebidos. | In the Spanish of Spain, a result placed in a period that reaches the present became a closed past event. Where the variety uses the simple past for both, the rewrite still keeps the original's tense. |
| An actor for a «se» form | Se revisan los permisos cada trimestre. | El administrador revisa los permisos cada trimestre. | An actor that the original does not name (P2). |
| A noun for an omitted subject | El monitor envía cada lectura a la central. Si detecta una arritmia, activa la alarma. | … Si el monitor detecta una arritmia, activa la alarma. | One of two candidates picked by a guess: a reader takes «el monitor» by default, and the content leaves «la central» a candidate too (P3, M5). |
| A noun for «su» | El técnico informa al cliente de su incidencia. | El técnico informa al cliente de la incidencia del cliente. | «Su» can point to the technician or to the client; the rewrite picked one (P3, M5). |
| Article | El operador sustituye el disco averiado. | El operador sustituye un disco averiado. | One known disk became any failed disk. |
| Number | Los registros se conservan 5 años. | El registro se conserva 5 años. | The records became the log that holds them. |
| Force words | El ciudadano puede descargar el justificante. | El ciudadano podrá descargar el justificante. | A present availability became a future one, and, in normative text, a permission: one of the three readings of «puede» picked (P4). «Es capaz de» would pick the capability. «Debe», «deberá», «tiene que», and «debería» are not interchangeable either. |
| «hasta» | Las solicitudes se admiten hasta el 2026-03-31. | Las solicitudes se admiten antes del 2026-03-31. | Whether the 31st is included was open (P5); «antes del» excludes it. |
| A moved «no» | El protocolo no exige que el cliente cifre la carga. | El protocolo exige que el cliente no cifre la carga. | The absence of an obligation became a prohibition. |
| A moved «solo» | Solo el operador puede reiniciar el nodo. | El operador solo puede reiniciar el nodo. | Who may act became what the operator may do. |
| An inclusive-language rewrite | Los usuarios firman con su certificado. | Las personas usuarias firman con su certificado. | A rename of a role name: only where the house rules direct it ([M6](#m6-do-not-rename)). |
| Number format | La carga máxima es de 1.500 kg. | La carga máxima es de 1500 kg. | Protected content changed (M1): authorized only through the `--expected` file, because «1.500» is a form that `--normalize-numbers` does not convert. |

The article and the number deserve the same attention as the verb. «El» points to a thing that the reader can identify, «un» to any thing of its class, and a plural to more than one; each swap changes what a test checks.

### Completing a fragment

A fragment with one reading stays a fragment ([P7](precision-rules.md#p7-complete-statements)), unless a split leaves it without its subject. In Spanish, a sentence with an omitted subject is complete; a fragment is a group with no finite verb («Exportación en Parquet prevista para 2027-01», «Exportación en CSV sin cambios»). A sentence whose subject is omitted needs that subject written only when a split leaves it with no candidate or with two candidates in the sentence before ([C5](coherence-rules.md#c5-link-each-sentence-to-what-came-before)). Then, at restructure depth and above, the writer completes it within these limits:

- The completion uses only words of the same cell or item, or words of a reading fact that names that point ([the owner's facts](#the-owners-facts)). The subject is the antecedent's own noun. In a table, it can be the row name when the column header or the cell makes the row's subject the only candidate. A verb is added only when the cell's lead, its column header, or the same sentence fixes the tense, the mood, and the status.
- It chooses no tense, no mood, and no actor that the original leaves open: a participle such as «prevista», or a phrase such as «sin cambios», states no tense, and a «se» form names no actor.
- It never turns a decision, a plan, or a target into a fact, and never adds a place, a time, a cause, or a scope.
- When the verb cannot be fixed, the fragment keeps a lead instead of a verb («Estado: en pausa.»).

The independent check reads each completion under M3.

> Original (a roadmap cell): Exportación en Parquet prevista para 2027-01, depende de la ampliación del almacenamiento (RM-41); exportación en CSV sin cambios.

> Weak rewrite: La exportación en Parquet sale en 2027-01. Depende de la ampliación del almacenamiento (RM-41). La exportación en CSV no cambiará hasta entonces.

> Precise rewrite: Exportación en Parquet prevista para 2027-01. La exportación en Parquet depende de la ampliación del almacenamiento (RM-41). Exportación en CSV sin cambios.

In the original, «depende» has an omitted subject, and the comma ties it to «exportación en Parquet». After the split, the sentence before «depende» is a fragment with no finite verb, and the cell names two exports, so the subject comes back from the same cell, in its own words. «Exportación en Parquet prevista para 2027-01» and «Exportación en CSV sin cambios» keep their subjects and have one reading, so they stay fragments. The weak rewrite turned a plan into a fact («sale»), chose a future that «sin cambios» does not state («no cambiará»), and added a time that the cell does not state («hasta entonces»).

---

## M4 Keep the force and the status

**Rule.** Every statement keeps its force and its status ([P4](precision-rules.md#p4-exact-force)), and every lead keeps its scope. A lead is the words at the start of a group that govern the statements after them: a status lead («Especificado; en producción desde el 2026-03-17:»), a dated lead («Decidido el 2026-05-04:»), a topic lead with a colon («Exportaciones:»), a scope phrase («Solo para la región UE:»), or a requirement keyword. A lead governs up to the next lead of the same level or the end of its sentence, cell, or item, as the original's punctuation shows. An element that governs its group from the end is treated as a lead ([below](#an-element-that-governs-from-the-end)). Mood and tense are part of force and status: a subjunctive that states a hypothesis, a future that states a plan, and a conditional that states a remote case keep their form ([L4](legibility-rules.md#l4-verb-forms-that-tell-the-truth-about-time)). In a contract, a tender document, a standard, or a binding policy, «debe», «deberá», «tiene que», and the future of mandate («El adjudicatario entregará …») stay exactly as the document uses them, unless the house rules direct a change.

**Why it matters.** A recommendation that becomes an obligation adds work and cost; a requirement that becomes a fact is never tested; a status that changes misleads every reader who plans with it.

> Original: El administrador debería revisar los permisos de cada cuenta de servicio cada trimestre.

> Weak rewrite: El administrador debe revisar los permisos de cada cuenta de servicio cada trimestre.

> Original: La firma de los lotes está prevista para la versión 3.

> Weak rewrite: La versión 3 firma los lotes.

> Original: El ciudadano puede descargar el justificante en PDF.

> Weak rewrite: El ciudadano podrá descargar el justificante en PDF.

The first rewrite turned a recommendation into an obligation. The second turned a planned feature into a fact about the product. The third moved the statement to the future (the citizen will be able to, and possibly cannot yet) and, in normative text, picked the permission reading of «puede» (permission, capability, possibility), because there «podrá» grants a permission. When the reading of «puede» is open, the original stays and the delivery records an open question (P4, M5).

**A keyword that loses its scope in a split.**

> Original: El servicio de pagos DEBE comprobar el importe y la divisa antes de autorizar la operación.

> Weak rewrite: El servicio de pagos DEBE comprobar el importe. El servicio de pagos comprueba la divisa antes de autorizar la operación.

> Precise rewrite: The original stays as it is.

In the weak rewrite, the check of the currency is no longer an obligation, and the order «antes de autorizar la operación» now governs only the second check.

**A colon that explains is not a lead.** Read the words before the colon as a sentence on their own. If they are a complete sentence, and the words after the colon explain, name, or list what that sentence already says («La versión tiene un problema bloqueante: la revisión de seguridad sigue abierta.»), the colon explains: it governs the rest of its own sentence and nothing after it. If the words before the colon are a label, a status, a date, a topic, or a scope phrase, which the words after it need in order to be complete statements, the colon closes a lead.

**A split inside the scope of a lead.** No statement ends up outside the lead that governed it, and none ends up inside a lead that did not govern it. When a split divides the statements that one lead governs, use one of three forms:

1. Each new sentence repeats the lead.
2. The governed group stays in one sentence.
3. The lead becomes a sentence of its own that names what follows; the governed statements follow it, and the group is closed before the next lead starts. Use this form only where the block makes the end of the group visible, by the next lead or by the end of the cell or item, and say in the delivery which one closes it.

**Choosing a form.** For a group of three or more statements, prefer form 3, or a lead moved to the front ([an element that governs from the end](#an-element-that-governs-from-the-end)). For a short group, prefer form 2. Use form 1 only for two statements, or where the other forms fail: form 3 needs a visible end of the group, and form 2 a group that reads as one sentence. A lead repeated three or more times in one cell is a signal to regroup.

A change of punctuation after a lead is a change of scope. A semicolon that becomes a full stop, or a comma that becomes a semicolon, is checked as a split: the word-level difference shows one changed character and hides a moved boundary.

> Original: Decidido el 2026-09-15: la sede electrónica deja de aceptar certificados con firma SHA-1; los certificados afectados se renuevan antes del 2026-12-31; los avisos a los usuarios los envía el servicio de atención; pendiente: el texto del aviso.

> Precise rewrite (form 3): Decidido el 2026-09-15, sobre los certificados y los avisos a los usuarios. La sede electrónica deja de aceptar certificados con firma SHA-1. Los certificados afectados se renuevan antes del 2026-12-31. Los avisos a los usuarios los envía el servicio de atención. Pendiente: el texto del aviso.

The lead names what it governs, and the next lead («Pendiente:») closes the group, so the text of the notice does not read as decided. The words «sobre los certificados y los avisos a los usuarios» are orientation, listed with their source: the three statements that follow.

**Nested leads.** In «Especificado; en producción desde el 2026-03-17: a; construido y desactivado: b», the outer lead («Especificado») governs both groups, and each inner lead governs only its own group and refines the outer status. Write each inner group as a sentence that starts with the outer lead and its own inner lead (form 1: «Especificado; en producción desde el 2026-03-17: a. Especificado; construido y desactivado: b.»), or keep the whole nesting in one sentence (form 2). Form 3 fits the outer lead only when its sentence names every inner group. Where an inner lead replaces the outer status instead of refining it («Previsto; en beta desde el 2026-10-06: la API de exportación»), do not put the two statuses side by side in a new sentence: the inner group gets its own lead alone, if the original's structure permits that reading, or the nesting stays in one sentence as worded. The [status cell of cell mode](coherence-rules.md#two-cells-in-cell-mode) shows a nesting under a scope phrase.

**A boundary with two readings.** When the original's punctuation permits two readings of where a lead's scope ends, do not split across that boundary: keep the group that holds it in one sentence, exactly as worded, and record an open question with the two readings (M5). Segment the rest of the cell or item as usual; one uncertain boundary does not hold back the rest.

The checks for M4 are in the [review checklist](review-checklist.md#m4-keep-the-force-and-the-status).

### An element that governs from the end

A closing reference that supports several statements, a trailing status («…; todo desactivado»), and a trailing scope phrase («en el núcleo», «según la decisión 12», «todo ello, solo para la región UE») govern their group backward. Treat such an element as a lead that governs backward. A split keeps it with every statement that it supports, in one of these ways:

- The group stays in one sentence (form 2).
- The element moves to the front as the lead of the group, in the same words and with no new claim, when the cell shows which statements it supports; then form 2 or form 3 applies.
- The element is repeated with each statement, only when the original shows that it supports each one.

If it is uncertain which statements the element supports, that is a boundary with two readings.

> Original (a decision cell): El cálculo de intereses pasa a base 365 y los recibos devueltos se presentan de nuevo a los 5 días hábiles (DR-22).

> Weak rewrite: El cálculo de intereses pasa a base 365. Los recibos devueltos se presentan de nuevo a los 5 días hábiles (DR-22).

> Precise rewrite: The original stays as it is, with an open question: «¿DR-22 respalda las dos afirmaciones o solo la segunda?»

The weak rewrite cut DR-22 from the first statement. Nothing in the cell shows whether the reference supports one statement or both, so the group stays in one sentence. A reading fact that settles it permits the split.

---

## M5 Do not resolve an ambiguity by a guess

**Rule.** If the original has two readings, keep a wording that is as open as the original, and record an open question for the owner. The list of open questions is a deliverable; it often has more value than the rewrite.

A source that states the fact settles a reading, and applying it is not a guess: the owner's answer, one of the owner's primary sources, or another place in the same document set. Record it as an owner's fact ([the owner's facts](#the-owners-facts)). A source that only makes one reading more likely, a pattern, or a convention settles nothing. Two sources that state different facts are a contradiction ([below](#ambiguity-and-open-questions)).

**Why it matters.** A writer who picks a reading turns a question that the owner could answer into a decision that nobody made. The open question can show a real contradiction or a gap in the design.

> Original: El supervisor aprueba la solicitud de acceso y la envía al responsable del sistema, que debe validarla en 24 horas.

> Weak rewrite: El supervisor aprueba la solicitud de acceso y la envía al responsable del sistema. El responsable del sistema debe validar la solicitud en 24 horas.

> Precise rewrite: The original stays as it is, with an open question: «“Que” puede referirse al responsable del sistema o al sistema. ¿Valida la solicitud el responsable del sistema, o la valida el sistema de forma automática?»

The checks for M5 are in the [review checklist](review-checklist.md#m5-do-not-resolve-an-ambiguity-by-a-guess).

---

## M6 Do not rename

**Rule.** Do not rename without the owner's authority. Keep the name that the original uses at that place, unless the owner-approved glossary maps that name to its glossary name. A mapping that is only a candidate, or that is not in the glossary, changes nothing: keep the name and record a term question. List each rename under the glossary for `integrity.py` as an authorized difference (`~ OLD => NEW` in the `--expected` file). What counts as a mapping, and why a dated record keeps the name of its date, is in [P1](precision-rules.md#p1-one-name-for-one-thing).

**Why it matters.** Two names that look like synonyms can name two things that the owner keeps apart on purpose. Merging them is a decision about the design, and only the owner can make it. Once the owner has made it in the approved glossary, keeping the old name breaks P1.

> Original: El apartado 2 dice «cuenta contable»; el apartado 5 dice «cuenta de mayor».

> Weak rewrite (no approved mapping): «Cuenta contable» in both sections.

> Precise rewrite (no approved mapping): Each section keeps its name. Term question: «¿Son “cuenta contable” (apartado 2) y “cuenta de mayor” (apartado 5) la misma cosa? Si lo son, ¿qué nombre entra en el glosario?»

> Precise rewrite (the approved glossary maps «cuenta de mayor» to «cuenta contable»): «Cuenta contable» in both sections, and `~ cuenta de mayor => cuenta contable` in the `--expected` file.

**A rename for inclusive language.** A rewrite that changes a role name for inclusive language («los usuarios» to «las personas usuarias», «el solicitante» to «la persona solicitante») renames a term. It is done only where the house rules direct it, with the mapping in the glossary, and each rename is a line of the `--expected` file. In a policy or a contract, a role name is often a defined term or a term of law, and the owner decides whether it changes at all.

**Word guidance for new text is not a license.** The plain words, the preferred verbs, and the established Spanish terms for anglicisms that the skill suggests for new text when the glossary is silent ([L7](legibility-rules.md#l7-write-for-readers-with-spanish-as-a-second-language-and-for-translation)) never license a swap in a rewrite. A term change in a rewrite is a term question for the owner.

The checks for M6 are in the [review checklist](review-checklist.md#m6-do-not-rename).

---

## M7 An independent check

**Rule.** Text where a change of meaning has a cost (normative, contractual, safety, or regulatory text, and claims made to investors, customers, or a contracting authority), and every text rewritten at restructure depth or above, is compared with its original, block by block, by a reviewer who did not write the rewrite. The reviewer corrects each change of meaning that the writer introduced and reports it with its rule, its kind (dropped, added, actor, force, logic, term, protected, Spanish), and its severity from the severity table of SKILL.md.

**Why it matters.** The writer of a rewrite reads what was meant, not what was written, and does not see a change of meaning that a second reader sees at once.

The procedure is the [protocol of the independent check](#the-independent-check-block-by-block). The checks for M7 are in the [review checklist](review-checklist.md#m7-an-independent-check).

---

## Ambiguity and open questions

**How to recognize an ambiguity.** Write the two readings as two separate sentences. If a reader would act differently on each, the original is ambiguous. The usual sources in Spanish are a pronoun, «su», a demonstrative, or a relative with two antecedents, and an omitted subject with two candidates (P3); a «puede», a «no puede», a «deber de», or a future with two forces (P4); the scope of «solo», «no», «y», «o», or «hasta» (P5); a condition between two statements (P5); and a word with two senses (P6).

**How to keep it open.** Keep the original wording at the point of ambiguity. You can still split the sentence elsewhere, as long as the split does not cut the ambiguous link. Do not add a word that picks a reading: no noun for an omitted subject, no change of mood or tense, no article that selects.

**How to write an open question.** An open question (in Spanish deliverables, «pregunta abierta») is of one of three kinds: an ambiguity (the original has two readings), a missing fact (the original, or the facts for new text, leave out a value, an actor, a status, or a definition), or a term question (see «Term questions» below). Number each question, give its severity and its kind, and fill in the template of its kind. These templates are the same in SKILL.md and in the worked example. The number, the severity, and the kind are the identifiers of the findings table; the rest of the question is written in the language of the user, and in Spanish for a Spanish-speaking user.

Ambiguity:

1. The location: document, section, and block.
2. The original, quoted.
3. The readings, each as a full sentence.
4. What depends on the answer.
5. The wording for each reading, ready to apply.

Missing fact:

1. The location: document, section, and block.
2. The original, quoted.
3. The fact that is needed, and what depends on it.
4. The wording with a marked placeholder for the answer. An answer to a missing-fact question is a correction ([the owner's facts](#the-owners-facts)): this wording, with the placeholder filled in, is the wording that the owner can apply.

Term question:

1. The location: document, section, and block.
2. The name or names, quoted.
3. The question.
4. The glossary entry for each answer.

> Q3 (major, ambiguity). Apartado 4.3, párrafo 1: «Si el lector no reconoce la tarjeta, se bloquea tras tres intentos». Lectura A: el lector se bloquea tras tres intentos. Lectura B: la tarjeta se bloquea tras tres intentos. Depende de la respuesta: qué hay que desbloquear después de tres intentos, el lector (A) o la tarjeta (B), y quién lo hace. Redacción para A: «Si el lector no reconoce la tarjeta, el lector se bloquea tras tres intentos». Redacción para B: «Si el lector no reconoce la tarjeta, la tarjeta se bloquea tras tres intentos».

> Q4 (major, missing fact). Apartado 5.2, párrafo 3: «el sistema conserva las grabaciones durante un tiempo razonable». Hecho necesario: el plazo de conservación con su unidad, o el parámetro que lo fija y su valor por defecto; sin él, nadie puede comprobar cuándo hay que borrar una grabación. Redacción: «El sistema conserva las grabaciones durante [plazo, con su unidad]».

**Contradictions between documents.** When two documents of a set say different things, record both locations and both statements in one open question. Do not choose; the more recent or the more detailed document is not always the correct one.

**Term questions.** A term question is a question about a name: two names for one thing, one name for two things, or an abbreviation without an expansion (P1, P6, M6). Term questions are delivered with the glossary additions, because their answers change the glossary.

**One place for each question.** A finding that became an open question is one row of the findings table, with the number of the question; its readings, its detail, and its wording are only in the question.

**Order and delivery.** Order the open questions by severity, critical first. Deliver them with every rewrite and every review, even when the text itself is not yet accepted. An answer to a question becomes an owner's fact (next section); an answer to a missing-fact question is a fact of kind correction.

---

## The owner's facts

An owner's fact (in Spanish deliverables, «hecho del propietario») is an answer to an open question or a term question, recorded with its number, its kind, and its source. Only the owner can change what a text means; the facts file is how the owner's answers reach the text in a form that a reviewer can check.

**Where the answers come from.** Before a question goes to the owner, look for its answer in the owner's primary sources, when the owner gives access to them: the decision records, the specification that the text cites, the code, the changelog, and the version history. A source must state the fact; a pattern or a convention is not a source ([M5](#m5-do-not-resolve-an-ambiguity-by-a-guess)). Record the path of the source and the quote that states the fact. A question that no source settles goes to the owner. The facts file goes to the owner with the delivery, and the owner can correct any fact in it.

**Three kinds of fact.**

| Kind | What it states | What a rewrite does with it |
|---|---|---|
| reading | Which of two readings the original has: the scope of a lead or a reference, a referent, the subject of an omitted subject, a boundary | Applies it: the statement goes under the lead that governs it, the group can be split, the noun can be repeated or written for an omitted subject, and a word of the fact itself can complete a fragment ([completing a fragment](#completing-a-fragment)). A reading adds no statement that the original does not make. |
| term | The meaning of a term, the expansion of an abbreviation, or the plain wording of an idiom or a metaphor | Can add it as a gloss, in the words of the fact ([a gloss inside a cell](coherence-rules.md#cell-mode)); for an idiom or a metaphor, can replace the expression with the plain wording of the fact, when that wording claims no more and no less than the expression |
| correction | A value, an actor, a status, or the support of a claim that the original does not state; or that the original is wrong, out of date, or overstated. An answer to a missing-fact question is a correction | Does not apply it: keeps the original statement, records a finding, and lists the correction for the owner with the wording ready to apply; the owner changes the source |

A fact that supplies a value, an actor, a status, or the support of a claim that the original does not state, or that says that the original is wrong, out of date, or overstated, is a `correction`: the rewrite keeps the original statement, records a finding, and lists the correction for the owner with the wording ready to apply; the owner changes the source. An answer to a missing-fact question is therefore a correction, and the wording of its template, with the placeholder filled in, is the wording that the owner can apply. A rewrite changes how the text says something, never what it says. In new text, written from the owner's facts, the facts are the content, and this limit does not apply.

**The facts file.** One entry for each fact: its number (F1, F2, …), the open question that it answers, the unit (document, section, and block; in a table, the row and the column), its kind, the fact in the fewest words that state it, and its source (the path and the quote, or «respuesta del propietario» with its date). [Passage F of the worked example](example-rewrite.md#passage-f-a-second-pass-with-the-owners-facts) has a facts file. This one answers questions on the [history cell of cell mode](coherence-rules.md#two-cells-in-cell-mode):

| # | Responde a | Unidad | Tipo | Hecho | Fuente |
|---|---|---|---|---|---|
| F1 | Q2 | `decisiones.md`, tabla 2, fila «Exportación de auditoría», columna «Historial» | reading | DR-14 respalda el aplazamiento del traslado y la ampliación del registro. | `decisiones/DR-14.md`: «Se aplaza el traslado al tercer trimestre de 2026 y se amplía el registro a 2 TB.» |
| F2 | Q6 | La misma tabla, fila «Exportación de auditoría», columna «Estado» | term | Lote: conjunto de registros de auditoría que se exportan en una sola operación. | Respuesta del propietario, 2026-11-30 |
| F3 | Q5 | La misma celda que F1 | correction | Los lotes anteriores al traslado se conservan 365 días, no 400. | Respuesta del propietario, 2026-11-30 |

With F1, the closing reference moves to the front of its group as part of the lead, in the same words: «Revisado el 2026-06-22 (DR-14): el traslado se aplaza al tercer trimestre de 2026 y el registro se amplía a 2 TB.» With F2, the status cell can gloss «lote» at its first use: «firma de cada lote (conjunto de registros de auditoría que se exportan en una sola operación)». F3 is not applied: the cell still says «400 días», the findings table has a row for it, and the delivery lists the correction for the owner with the wording ready to apply («Los lotes anteriores al traslado se conservan 365 días.»).

**A fact settles the one point it names.** It licenses no other change in the same block. Where the same question arises at another place in the set, the same fact applies there, and each finding cites it.

**Applying the facts.**

1. Run the rewrite of each affected block again with the facts. A second pass with facts is normal, not a failure.
2. Cite the fact's number in each finding that applies it («F3»).
3. If the gloss of a term fact brings a protected item into the text (a number, a reference), add it to the `--expected` file under a comment line with the fact's number (`# F2`, then `+ 4180`).
4. Update the glossary when a fact changes or defines a name.
5. List each correction in the delivery, with the wording ready to apply, apart from the open questions, and give it a row in the findings table.
6. Get each changed block read under [the independent check](#the-independent-check-block-by-block).

---

## The independent check, block by block

**Who.** A reviewer who did not write the rewrite. The reviewer corrects the rewrite and reports. The reviewer does not rewrite text that has no defect.

**Inputs.** The pairs of original and rewritten blocks (`sidebyside.py` writes them), the glossary, the house rules, the facts file, the `--expected` file of authorized differences, and the writer's findings and open questions.

**What a pair is.** `sidebyside.py` pairs sections at their headings, and inside a section pairs code blocks, table rows, and list items in order; the paragraphs between them form a prose group. Inside a prose group or a list item, it aligns the sentences: a run of unchanged sentences is one pair marked "unchanged", and each changed stretch is its own pair, with a word-level difference under it. When the rewrite splits or joins sentences, the changed stretch holds all the resulting sentences. A sentence that occurs unchanged at another place in the same section is marked "moved out" and "moved in", and the moves of a section are listed at its top.

**A restructured text.** From restructure depth up, the pairs of one section are read together, starting from the list of moves at its top, because statements can move between blocks of a section. The reviewer also checks what an edit does not produce:

- M2 by section: each statement of the original section is somewhere in the rewritten section.
- Each orientation sentence, frame, label, and gloss against the source that the writer listed: it announces, names, or repeats that source, and adds no fact, claim, value, condition, actor, or cause.
- Each count in a frame against what it counts: the original states the count, or each counted item is one thing of the class that the frame names (C6, M3).
- What each reorder implies: no new time order or cause, and each pronoun, definite noun phrase, and omitted subject still points to its noun (M3, P3).
- In each cell or item in cell mode, each change of punctuation after a lead, read as a split: each statement is still under the lead that governed it, and under no other (M4).
- Each completed fragment under M3: its words come from the same cell or from a reading fact, and it turns no decision or plan into a fact, and chooses no tense, mood, or actor ([completing a fragment](#completing-a-fragment)).
- Each element that governs from the end of its group: it is still with every statement that it supports, and with no other.

**Changes from an owner's fact.** At every depth, the reviewer reads each change that cites a fact against the facts file: the change does what the fact says and no more, and no correction was applied ([the owner's facts](#the-owners-facts)).

**For each pair, ask eight questions.** Each question is one kind of change of meaning.

| Kind | Question | Rules |
|---|---|---|
| dropped | Is every statement, condition, exception, qualifier, example, and reference of the original in the rewrite? | M2 |
| added | Does the rewrite state an actor, a cause, a time order, a restriction, an obligation, a permission, an example, or a value beyond the original and the owner's recorded facts of kind reading or term? | M3 |
| actor | Does each action have the same actor? Does a «se» form still name no actor? After a split, does each pronoun, each «su», and each omitted subject point to the same thing as in the original? If the original is ambiguous, is the rewrite as open? | P2, P3, M5 |
| force | Does each statement keep its kind and its status, each keyword its subject and its scope, and each lead its scope? Does each verb keep the mood and the tense that carry its force or its status? | P4, L4, M4 |
| logic | Are «y», «o», «no», «solo», «todos», «cada», the bounds («hasta», «desde», «entre … y», «como máximo»), the comparisons, and the order of conditions the same? Are the articles, the grammatical number, and the place of each negation the same? | P5, M2, M3 |
| term | Is each defined term, fixed name, status word, and parameter name the same as in the original at that place, apart from renames that the approved glossary maps? Did a near-synonym replace a precise word? | P1, P6, M6 |
| protected | Does the rewrite drop, change, or invent an item that M1 protects, including the written form of a number, without an authorization in the `--expected` file from the approved glossary, a house rule, or a term fact? | M1 |
| Spanish | Is the rewrite correct Spanish, with complete orthography, that a reader can follow? Did the rewrite introduce an error of Spanish? | P7, L rules |

**Severity.** This table and the notes under it are the ones in SKILL.md, word for word.

| Severity | Meaning |
|---|---|
| critical | The change or the defect alters whether an action is required, forbidden, or permitted, who acts, a value, a security property, or a right. A dropped or added condition or exception that changes one of these is critical, and so is an added wrong figure that a reader acts on. |
| major | A bound that is not stated; a term or a status that is not defined or is used in two senses; a factual claim without support; a qualifier lost or added that does not change what a reader must do; a wrong count in a frame that no reader acts on. |
| minor | A legibility defect, redundant wording, or a connecting word that does not alter what a careful reader does. |

For a defect of the original, grade an ambiguity by the worst reading that the text permits. A contradiction between two statements about an actor, a value, an obligation, or a status is critical.

An L or C finding is minor unless it gives a sentence two readings; then record it under the P rule it breaks.

**How to correct.**

- Correct every change of meaning that the writer introduced. If you cannot tell which wording is right, restore the original wording.
- Make the smallest change that restores the meaning, usually one word or one clause.
- If the original is ambiguous and the rewrite resolved it, restore a wording that keeps both readings, even if the sentence becomes longer. Add the open question.
- When a split needs it, repeat the keyword or the lead, the defined term, the identifier, or the inline code span in the new sentence (M1).
- Do not change the headings or the structure of tables and lists.
- After the corrections, run `integrity.py` again, with the `--expected` file. It must pass.

**Report format.** For a Spanish-speaking user, the report's headings and table headers are Spanish; the kinds and the severities stay English.

```
# Independent check: <document> <chunk>

## Result
- Pairs read: N of N.
- Changes of meaning that the writer introduced: N (critical N, major N, minor N), all corrected.
- New open questions for the owner (in the original): N.
- integrity.py after corrections: pass, or fail with the reason.

## Changes of meaning
| # | Pair | Severity | Rule (kind) | Original | Rewrite before | Correction |
(for example: 3 | 41 | critical | M3 (added) | ... | ... | ...)

## New open questions for the owner (in the original)
(ambiguities and defects of the original that the reviewer found,
 in the templates of "Ambiguity and open questions")

## Patterns
(at most five lines: changes that repeat, for the sweep and for the writers)
```

Quote at most 30 words in a cell. List every change of meaning, including the ones that you corrected at once. If you did not read every pair, say how many you read. Do not claim a check that you did not run.

---

## Workflow for a large document set

This workflow is for a document set that two or more writers rewrite under a coordinator: the person or agent who plans the work, assigns the chunks, and integrates the results. The steps are in order: each one prevents a failure that the later steps cannot repair, and no text changes after the last reviewer has read it. The scripts are aids: they find candidates and prove that protected content is unchanged; they do not judge meaning. Their usage and what each one proves are in [`scripts/README.md`](../scripts/README.md).

### 1. Build the glossary first, and get it approved

- **What to do.** Collect the documents' own defined terms (definition sections, terms in bold at first use, tables of terms), product names, interface labels, parameter names, abbreviations, and status words. Write one row for each thing, in the columns Term, Definition, Do not use, and Context, with a status (candidate or approved); `lint.py` reads the term column and the not-to-use column under English or Spanish names ("Term" or «Término», "Do not use" or «No usar», and the others that [`scripts/README.md`](../scripts/README.md#lintpy) lists). With the glossary, the owner chooses the depth of the rewrite ([the M rules by depth](#the-m-rules-by-depth)) and states the reader and the prerequisites. Get the owner's approval of the glossary and the depth before any rewrite starts. Each approved mapping from a name not to use to its glossary name becomes a line in the `--expected` file.
- **Why.** One name for one thing is the most useful vocabulary rule of a set. Writers who start without the glossary create variants, and each variant must later be found and corrected in every chunk.
- **Script.** None finds the candidates; read for pairs of names with the same head noun («clave de firma», «clave de firmado»). Once the glossary exists, `lint.py --glossary` reports each name that the glossary says not to use, and `lint.py --known` takes the list of abbreviations that need no expansion.

### 2. Find the house rules, and treat them as protected

- **What to do.** Find the style guide, the status words, the variant of Spanish, the requirement keyword convention (English RFC keywords, Spanish keywords that the document declares, or none), the instruction form of procedures, the label scheme of safety messages, the decimal sign and the digit grouping, the directive on inclusive language, the fixed sentences of record, and the names not to use. Give them to every writer as protected content.
- **Why.** The controlled vocabulary that a set already has fits its subject better than any external list. A rewrite that "corrects" a house rule breaks every document that relies on it.
- **Script.** `integrity.py` protects what it can match (keywords, code, numbers, references, headings, quoted strings); give it the pattern of the set's reference tokens with `--ref-pattern`, and the keyword set that the documents declare with `--keywords FILE`. Write the status words and the fixed names as a project rule file in the format of `traps.tsv`. Pass it to `sweep.py` with `--rules`, together with `--rules traps.tsv` (a list of `--rules` files replaces the default), or together with `--with-logic`, which adds `traps.tsv` and `traps-logic.tsv`.

### 3. Run a pilot on two documents of different types

- **What to do.** Run `metrics.py` on the originals for the baseline. Then take two documents of different text types, for example a «pliego de prescripciones técnicas» and a «memoria técnica», through every step below. The coordinator and the owner read the result. Add each new failure to the instructions for the writers before the rest starts.
- **Why.** The first rewrites show the failures that the instructions did not foresee. A correction after the pilot changes one set of instructions; a correction after the whole set changes every chunk.
- **Script.** `metrics.py` for the baseline; the scripts of each later step on the two pilot documents.

### 4. Split large documents only at structure boundaries

- **What to do.** Split at headings. Where a section is still too large for one writer, split at a blank line between blocks, and inside a long table only between rows. Never split inside a paragraph, a list item, a code block, or a table row. Read the first lines of each chunk. Record the order of the chunks.
- **Why.** A split inside a structure breaks the structure that M1 protects and the references that point into it. A table split between rows leaves rows without their header; give the writer the header with the chunk.
- **Script.** `chunk.py` splits in that order (headings, then blank lines, then table rows), proves that the chunks rebuild the original byte for byte, and writes a manifest for `merge.py`.

### 5. Give each writer the context of the neighbors

- **What to do.** Give each writer the heading outline of the whole document, the glossary, and the chunks before and after the assigned chunk, to read only. A writer checks each cross-reference against the outline and records a question instead of a guess.
- **Why.** A writer who sees one chunk cannot tell a correct reference to another chunk from a wrong one, and either reports false errors or "corrects" correct references. A chunk that opens with an omitted subject or a «dicho» takes its referent from the chunk before.
- **Script.** None. Take the outline from the headings of the original; the manifest of `chunk.py` gives the order of the chunks.

### 6. Rewrite each chunk

- **What to do.** Each writer runs the discourse pass on the assigned chunk ([coherence rules](coherence-rules.md#the-discourse-pass)), rewrites it at the chosen depth under M1 to M6, and records the findings, the open questions, the added orientation sentences with their sources, and, from restructure depth up, the paragraph map.
- **Why.** The findings and the open questions are the input of every later step.
- **Script.** `lint.py` on the rewrite, for diagnostics.

### 7. Check every chunk mechanically for protected content

- **What to do.** Run `integrity.py` on each chunk, original against rewrite, with the `--expected` file, with `--names` for the project's names in prose, with `--keywords` when the set declares Spanish keywords, and with `--normalize-numbers` only when the house rules direct a number format change. Fix every failure. A failure stays only with a recorded reason. A warning (fewer occurrences of an item, a number whose format the script cannot decide, a section more than 1.25 times or less than 0.75 times its original) is a signal to read that place, not a failure.
- **Why.** A script checks the protected content that it can match, so no reviewer needs to spend attention on it. `integrity.py` catches structural slips: a dropped or invented number, a changed decimal sign, unit, or comparison sign, a lost reference, a changed keyword or its negation, a broken table, an item moved to another cell.
- **Script.** `integrity.py`.

### 8. Sweep the whole set for near-synonym traps and added words

- **What to do.** Run `sweep.py` with `traps.tsv` and the project rule files over the whole set, and add `--with-logic` (the broad rules of `traps-logic.tsv` on words of logic, bounds, and exceptions) where a change of meaning has a cost. The writers check every entry of the worklists for their chunks, make the smallest correction, and record it. When a decision about a word changes, apply it to every chunk already done.
- **Why.** Word-level shifts repeat across a set, because each writer meets the same tempting replacement («puede» written as «podrá», «hasta» as «antes de»). The sweep comes before the independent check, so that the reviewer reads the corrected text.
- **Script.** `sweep.py`, `traps.tsv`, and the project rule files. How to read the entries is in the [trap list](near-synonym-traps.md#how-to-use-the-list-in-a-sweep).

### 9. Check each chunk side by side, by a reviewer who did not write it

- **What to do.** Write the pairs of each chunk with `sidebyside.py`. A reviewer who did not write the chunk reads every pair under the [protocol of the independent check](#the-independent-check-block-by-block), corrects the rewrite, and reports.
- **Why.** Writers miss their own changes of meaning. The independent check is the step that finds changes of force, mood, actor, and logic, which no script detects.
- **Script.** `sidebyside.py`, then `integrity.py` after the corrections. The pair numbers of `sidebyside.py` and `sweep.py` are the same.

### 10. Run the cold-read check

- **What to do.** From restructure depth up, give each rewritten section, with only the stated prerequisites, to a reviewer who has not seen the document, its subject, or the paragraph map, and compare the answers with the paragraph map ([the cold-read check](coherence-rules.md#the-cold-read-check)). Correct the text for each mismatch.
- **Why.** The independent check proves that the meaning is the same; only a reader who knows nothing but the text can show whether it is understood at the first reading.
- **Script.** None. `lint.py` lists candidates for terms used before they are defined, forward references, and sentences with no link to the one before.

### 11. Settle the open questions with the owner's facts

- **What to do.** Look for the answers in the owner's primary sources first, where the owner gives access. Send the remaining open questions of all chunks to the owner, grouped so that one question that arises in two or more chunks is asked once. Record each answer as an owner's fact; apply the reading and term facts in every chunk where the question arises, and list the corrections for the owner, as [the owner's facts](#the-owners-facts) describes.
- **Why.** An answer applied in one chunk and not in another makes two names or two rules for one thing.
- **Script.** `integrity.py` on the changed chunks.

### 12. Get each later change read again

- **What to do.** Give each pair that changed after the independent check (a correction after the cold read, a change from an owner's fact, a late sweep decision) to a reviewer who did not make the change.
- **Why.** A correction is a rewrite too, and the M rules apply to it. Text that no reviewer read after its last change has had no independent check.
- **Script.** `sidebyside.py` for the changed pairs.

### 13. Rebuild the documents and check them again

- **What to do.** Rebuild each document with `merge.py`, and run `integrity.py` on each rebuilt document, original against rewrite, with the `--expected` file and the same options as in step 7.
- **Why.** A missing chunk or a wrong join shows only in the whole document.
- **Script.** `merge.py`, then `integrity.py`.

### 14. Measure before and after, length ratio first

- **What to do.** Run `metrics.py --compare` for each document and for the set: the length ratio first, then the distribution of sentence lengths, the cohesion figure, the cell lengths, and the diagnostics. Report the ratio with everything and without the added orientation sentences, frames, labels, and glosses. When a document is more than about 10% longer than its original by the second figure, find the cause and state it. When it is more than about 25% shorter, check block by block that nothing was dropped (M2). Do not pad or cut text to move the ratio. `integrity.py` uses the same signals by default: a warning when a document is more than 1.10 times or less than 0.75 times its original. Report readability scores as measures of word and sentence length only.
- **Why.** Growth is the fastest signal of over-splitting, repeated nouns, and chains of «de» complements. A readability score that rises says that sentences got shorter, not that the text got clearer.
- **Script.** `metrics.py --compare`.

### 15. Report what was checked and what was not

- **What to do.** Report, for each document: the checks that ran and their results (the depth, integrity passes, pairs read of the total, sweep entries checked and changed, sections that had the cold read, changes read again after the independent check), the checks that did not run, the open questions and where they are, and the glossary candidates that wait for approval.
- **Why.** The owner decides on the basis of the report. A check that is reported but did not run is worse than a check that is reported as missing.
- **Script.** None. The numbers come from the outputs of the scripts and the reports of the independent check.
