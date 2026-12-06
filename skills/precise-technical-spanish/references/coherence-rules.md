# Coherence rules: C1 to C6

This file covers the level above the sentence: how a document, a section, and a paragraph tell the reader what they are about, introduce each thing before they use it, and follow one thread. The goal is that a reader who knows only the stated prerequisites and the text read so far understands each paragraph at the first reading, without going back and without reading ahead.

The file has the six C rules, cell mode, how they apply at each depth of a rewrite, the discourse pass that applies them, the paragraph map, and the cold-read check that tests the result. The checks for each rule are in the [review checklist](review-checklist.md#2-coherence). The examples are invented Spanish text; "weak" is text that breaks the rule, "coherent" is text that keeps it.

**How the C rules rank.** P and M rules come before C rules: an orientation sentence never buys precision with a guess, and a reorder never changes meaning. C rules come before L rules: words that orient the reader are not waste (L3 does not count against them), and a correct order matters more than a sentence shape. A C rule is applied only as far as the depth of the rewrite permits; beyond that depth, it becomes a finding with a proposed order.

**Words used in this file.** An *orientation sentence* says what a section, a paragraph, a table, or a list is about. A *frame* announces an enumeration with its count or its organizing idea. A *label* names a segment of a cell or an item («Estado:», «Desde:»). A *lead* is the words at the start of a group that govern the statements after them, or an element at the end of a group that governs it backward ([M4](meaning-protection.md#m4-keep-the-force-and-the-status)). A *gloss* is a short definition at the first use of a term. The *prerequisites* are what the reader is assumed to know before reading; the owner states them, or the writer assumes them and says so. In a rewrite, none of these four additions may add content: see [the depth of a rewrite](#coherence-and-the-depth-of-a-rewrite).

---

## C1 Announce, then explain

**Rule.** Each document, section, and paragraph opens by saying what it is about: its subject and its point (what the reader takes from it). In a white paper the opening states the claim. In a specification section it says what the section specifies, and for whom when the document states its audience. In a procedure it gives the goal and when to use it. A table or a long list has a lead-in that says what its rows or items are, when its heading and its header row do not already say it; a lead-in that repeats the column headers is padding (L3). An opening promises only what the block delivers.

**Why it matters.** A reader who knows the point reads each sentence as a step toward it. A reader who does not must hold every sentence in memory until the point arrives, and often reads the block twice.

> Weak: **4. Archivo de expedientes.** Los expedientes cerrados hace más de cinco años pasan al archivo histórico. El archivo histórico solo admite consultas. La destrucción de un expediente requiere la autorización de la comisión de valoración documental. El paso al archivo se ejecuta el primer domingo de cada mes.

> Coherent: **4. Archivo de expedientes.** Esta sección especifica cuándo pasa un expediente al archivo histórico, qué operaciones admite el archivo histórico y quién autoriza la destrucción de un expediente. Los expedientes cerrados hace más de cinco años pasan al archivo histórico el primer domingo de cada mes. El archivo histórico solo admite consultas. La destrucción de un expediente requiere la autorización de la comisión de valoración documental.

The orientation sentence announces the three statements that follow and adds no fact; its source is those statements. The day of the move now stands next to the move (C3), and «el paso al archivo» joins the sentence that states the move. Both changes need restructure depth.

The checks for C1 are in the [review checklist](review-checklist.md#c1-announce-then-explain).

---

## C2 Introduce before use

**Rule.** Each term, actor, abbreviation, component, and concept is introduced (named, and said what it is) at or before its first use, or is a stated prerequisite. A reference forward is marked as one («la sección 6 describe …»), and the reader can go on without following it. No sentence depends on something that the text says only later.

**Why it matters.** A term used before its introduction makes the reader guess, and the guess shapes how the reader reads the introduction when it comes.

> Weak: Si el importe del apunte difiere en más de 0,50 EUR del importe de la línea del extracto, el conciliador marca el apunte como «pendiente». El conciliador es el proceso nocturno que compara cada apunte contable con la línea correspondiente del extracto bancario.

> Coherent: El conciliador es el proceso nocturno que compara cada apunte contable con la línea correspondiente del extracto bancario. Si el importe del apunte difiere en más de 0,50 EUR del importe de la línea del extracto, el conciliador marca el apunte como «pendiente».

> Weak: Se aplica el plazo de subsanación de la sección 6.

> Coherent: Se aplica el plazo de subsanación: el solicitante dispone de diez días hábiles desde la notificación del requerimiento para corregir la solicitud (la sección 6 describe el procedimiento de subsanación).

In the second pair, the reader gets the fact that the sentence depends on, and the forward reference is marked as one. In a rewrite, «diez días hábiles desde la notificación del requerimiento» must be stated in the document set; otherwise the forward reference stays and becomes an open question.

The checks for C2 are in the [review checklist](review-checklist.md#c2-introduce-before-use).

---

## C3 One thread, in an order the reader can follow

**Rule.** A paragraph has one topic, and its sentences follow one order principle that fits the content: time (events, steps); problem, cause, solution, limit (argument); general to specific, or whole to parts (description); condition, action, result (rules). Two threads are not interleaved: one is finished before the next starts. The sections of a document follow the order that a new reader needs.

**Why it matters.** Interleaved threads make each one look incomplete, and the reader must sort the sentences before understanding them.

> Weak: El asistente de migración exporta el esquema de la base de datos de origen. Las tablas con más de 10 millones de filas necesitan una ventana de mantenimiento. Después, el asistente crea el esquema en el servidor de destino. La ventana de mantenimiento la aprueba el comité de cambios. Por último, el asistente copia los datos.

> Coherent: El asistente de migración exporta el esquema de la base de datos de origen, después crea el esquema en el servidor de destino y, por último, copia los datos. Las tablas con más de 10 millones de filas necesitan una ventana de mantenimiento; la ventana de mantenimiento la aprueba el comité de cambios.

Two threads, the migration and the maintenance window, now come one after the other. The migration steps keep their order and their «después» and «por último», because the order of steps carries meaning (see [the depth of a rewrite](#coherence-and-the-depth-of-a-rewrite)). The joined sentence keeps one subject, «el asistente de migración», for its three verbs. At restructure depth, the sentences about the window can become their own paragraph.

The checks for C3 are in the [review checklist](review-checklist.md#c3-one-thread-in-an-order-the-reader-can-follow).

---

## C4 From the known to the new

**Rule.** Each sentence starts from something already established (the topic, a term just introduced) and puts the new information toward its end. A sentence that opens with something unknown makes the reader hold it without context.

**Why it matters.** The start of a sentence tells the reader what it is about; the end is where the reader expects the news. A sentence in the reverse order makes the reader hold the news until the topic arrives.

**Word order in Spanish.** Spanish word order is freer than English. A subject can follow its verb, and a subject placed after the verb puts the new information at the end of the sentence without a passive. The usual Spanish form of the C4 defect is a long subject full of new information at the start of the sentence; the usual fix is to open with the known element and move the subject after the verb.

> Weak: El módulo de facturación genera cada día un archivo de remesas. El identificador del mandato, el IBAN del deudor y el importe de cada adeudo figuran en ese archivo.

> Coherent: El módulo de facturación genera cada día un archivo de remesas. En ese archivo figuran el identificador del mandato, el IBAN del deudor y el importe de cada adeudo.

The second sentence now opens with «ese archivo», which the first sentence established, and the subject, placed after the verb, carries the three new data items at the end. A known element can also open the sentence as a direct object, taken up again by a clitic pronoun, with the subject at the end: «Ese archivo lo recibe el banco antes de las 06:00.» Both orders are normal Spanish. A reorder of this kind changes no word, but it can change which noun the reader takes as the subject of the next sentence when that sentence omits its subject (C5, P3): read the next sentence again after the reorder.

The checks for C4 are in the [review checklist](review-checklist.md#c4-from-the-known-to-the-new).

---

## C5 Link each sentence to what came before

**Rule.** The link between a sentence and the one before it is visible: a repeated key term, a pronoun with one referent (P3), an omitted subject with one candidate, or a connecting word that states a true relation (L2). A sentence with no link to its paragraph is linked, moved to where it belongs, or given its own paragraph. It is never deleted (M2).

**Why it matters.** A paragraph without links reads as a collection of sentences: the reader cannot tell which sentence explains which.

> Weak: La bomba de infusión guarda un registro de alarmas. Cada alarma queda registrada con la fecha y la hora en que se produce. La planta 3 dispone de cobertura wifi. Cuando el registro se llena, la bomba sobrescribe la alarma más antigua.

> Coherent: La bomba de infusión guarda un registro de alarmas. Cada alarma queda registrada con la fecha y la hora en que se produce. Cuando el registro se llena, la bomba sobrescribe la alarma más antigua.
>
> La planta 3 dispone de cobertura wifi.

The second and the third sentence link to the first through «alarma» and «registro». The sentence about the wifi coverage shares nothing with the paragraph; at restructure depth it becomes its own paragraph in the same section, and only a cold-reader rewrite can move it to the section where it belongs. At edit depth, it stays in place and becomes a C5 finding with a proposed order.

**An omitted subject is a link.** In Spanish, a sentence with an omitted subject is complete, and the reader takes the subject of the sentence before by default. The link is exact when no other noun of that sentence is a plausible subject. Agreement in number can rule out the other nouns:

> Exact: Los monitores envían cada lectura a la central de enfermería. Repiten el envío si la central no confirma la recepción en un plazo de 5 s.

Only «los monitores» agrees with «repiten». When the content makes another noun a plausible subject, the omitted subject gives two readings:

> Two readings: El monitor envía cada lectura a la central de enfermería. Cuando detecta una arritmia, activa la alarma sonora.

A reader takes «el monitor», the subject of the sentence before, as the subject of «detecta» and «activa». A nurses' station also analyzes the readings it receives, so the content makes «la central de enfermería» a candidate too, and a reader acts differently on each reading: the alarm sounds at the bedside or at the nurses' station. In new text, the writer, who has the facts, writes the noun: «El monitor activa la alarma sonora cuando detecta una arritmia.» In a rewrite, the wording stays and becomes an open question ([M5](meaning-protection.md#m5-do-not-resolve-an-ambiguity-by-a-guess)): inserting the noun by a guess is a change of meaning ([M3](meaning-protection.md#what-a-spanish-rewrite-adds-or-changes-without-noticing)).

The checks for C5 are in the [review checklist](review-checklist.md#c5-link-each-sentence-to-what-came-before).

---

## C6 Frame lists, sequences, and dense items

**Rule.** An enumeration is announced with its count or its organizing idea («tres condiciones», «en este orden»), its items are parallel (P7), and it is closed before a new thread starts. A frame gives a count only when the original states that count, or when each counted item is one thing of the class that the frame names and the grouping is not an open question; otherwise the frame names the organizing idea without a count. A count is a value (M1, M3): a wrong count is an added wrong figure. A long table cell or list item gives its information in the fixed order of its kind ([text types](text-types.md#roadmap-status-report-changelog-decision-record)) and separates its segments; in a rewrite at restructure depth and above, a cell or item with more than one statement goes through [cell mode](#cell-mode).

**Why it matters.** A frame tells the reader how many items to expect and how they relate. A dense cell without order makes every reader search the whole cell for the one segment they need.

> Weak: Una solicitud pasa a tramitación si lleva la firma electrónica del solicitante, adjunta el certificado de estar al corriente de pago y el importe solicitado no supera 6000 EUR, y después el sistema envía un acuse de recibo al solicitante.

> Coherent: Una solicitud pasa a tramitación si se cumplen tres condiciones:
>
> - La solicitud lleva la firma electrónica del solicitante.
> - La solicitud adjunta el certificado de estar al corriente de pago.
> - El importe solicitado no supera 6000 EUR.
>
> Después de que la solicitud pase a tramitación, el sistema envía un acuse de recibo al solicitante.

The frame «si se cumplen tres condiciones» announces the count, and each item is one condition. The first two conditions had an omitted subject; in a list, each item needs its own, so «la solicitud» comes back from the same sentence. The list is closed before the next statement. «Después de que la solicitud pase a tramitación» renders the original's «y después».

> Original (a changelog cell): se subió el tiempo de espera a 30 s; se retiró el parámetro `auth_legacy`; ningún cliente usaba ese parámetro; se renombró la cola de reintentos.

> Weak frame: Cambios (cuatro): se subió el tiempo de espera a 30 s; se retiró el parámetro `auth_legacy`; ningún cliente usaba ese parámetro; se renombró la cola de reintentos.

> Coherent frame: Cambios: se subió el tiempo de espera a 30 s; se retiró el parámetro `auth_legacy`; ningún cliente usaba ese parámetro; se renombró la cola de reintentos.

The weak frame counts segments, not changes: «ningún cliente usaba ese parámetro» is a statement about the parameter, not a change, so «cuatro» is an added wrong figure. The frame without a count names the idea and leaves the grouping as the original gives it.

The checks for C6 are in the [review checklist](review-checklist.md#c6-frame-lists-sequences-and-dense-items).

---

## Cell mode

Cell mode (in Spanish deliverables, «modo celda») is the procedure for a dense table cell or list item in a rewrite. It applies C6, L1, and M4 together. It takes the one thing that a full sentence-by-sentence rewrite does well, one statement in each sentence with its subject, in an order the reader can follow, and keeps what the M rules protect: the terms, the tenses and moods, the status words, the force, the references, and the content.

**When it applies.** In a rewrite at restructure depth or above, to a table cell or a list item that holds more than one statement. Signals of such a cell: more than about 45 words (a provisional figure, not calibrated for Spanish), a chain of semicolons, nested parentheses. Cell mode does not apply to a data cell (a value, a number, an identifier, a name, a short phrase), to a cell with one statement, or to a cell whose exact text other documents cite, such as a row name in the first column. At edit depth, the rule of the [depth table](meaning-protection.md#the-m-rules-by-depth) holds: a chain becomes sentences in the same cell when no word is added.

**The procedure.**

1. **Mark each lead and the end of its scope:** the next lead of the same level, or the end of its sentence or of the cell, as the original's punctuation shows. Mark each element that governs its group from the end, and each colon that only explains. Mark each boundary where the original's punctuation permits two readings ([M4](meaning-protection.md#m4-keep-the-force-and-the-status)).
2. **Write one statement in each sentence, inside the cell.** The cell stays one cell on one line. Each independent statement becomes its own sentence, with its subject in that sentence. When a split separates a statement from its subject, the new sentence repeats the subject from the same cell, in the original's own noun, never a synonym. An omitted subject is enough only when it takes the subject of the sentence before and no other noun of that sentence is a plausible subject ([C5](#c5-link-each-sentence-to-what-came-before)). A repeated subject or lead is not added content; the length line counts it as repetition. A list of parallel noun phrases under one lead is one statement with an enumeration, and stays a list.
3. **Keep each statement under its lead,** with the form of M4 that fits the group ([choosing a form](meaning-protection.md#m4-keep-the-force-and-the-status)). Read each change of punctuation after a lead as a split. Do not split across a boundary with two readings: keep that group in one sentence as worded, record the open question, and segment the rest of the cell.
4. **Put the sentences in the fixed order of the cell's kind** ([text types](text-types.md#roadmap-status-report-changelog-decision-record)). An order that carries meaning (a chronology, a sequence of steps, a priority) is kept. A sentence moves together with its lead, and never into the scope of a lead that did not govern it.
5. **Keep each fragment that has one reading** (P7). A fragment that a split leaves without its subject is completed only within the limits of [completing a fragment](meaning-protection.md#completing-a-fragment), or keeps its lead.
6. **Add no connecting word.** A relation that the chain left unstated stays unstated ([M3](meaning-protection.md#m3-add-nothing)).
7. **Read the cell signals** of the [diagnostics](../SKILL.md#diagnostics-not-limits), and state the cause of each signal that stays.

A cell left unchanged because one boundary is uncertain is a failure: the uncertainty covers one group, not the cell. An open question of the cell can often be settled from the owner's sources; then the cell gets a second pass with the facts ([the owner's facts](meaning-protection.md#the-owners-facts)). [Passage E of the worked example](example-rewrite.md#passage-e-cell-mode) shows more cells in cell mode, and [passage F](example-rewrite.md#passage-f-a-second-pass-with-the-owners-facts) a second pass.

**Labels in a cell.** A label names what the cell already makes explicit («Estado:», «Desde:», «Qué:», «Condición:», «Motivo:», «No incluye:», «Decisión:»). A statement's own verb can become its label («está especificado» becomes «Especificado:») when the label governs exactly what the verb governed, and no more. A label keeps the original's word: «Motivo:» does not become «Causa:», and «Pendiente:» does not become «Abierto:».

**A gloss inside a cell.** A gloss goes at the term's first use in the cell. It is short, it uses the words of its source (the glossary, the same document set, or a term fact), and it brings in no term that is not defined. A gloss that needs more than a short phrase belongs in a glossary: the writer proposes the entry, and the cell keeps the term.

### Two cells in cell mode

Both cells are in the row «Exportación de auditoría» of a decision table. Each is shown as the original, at edit depth, and at restructure depth.

**A status cell, with nested leads and an element that governs from the end** (column «Estado», 52 words):

> Original: Especificado; en producción desde el 2026-03-17: exportación en CSV y firma de cada lote; construido y desactivado: exportación en Parquet, que depende de la ampliación del almacenamiento (RM-41); todo ello, solo para la región UE. La exportación en CSV requiere el rol de auditor y cada lote caduca a los 30 días.

The marks of step 1:

- «Especificado» is the outer lead. It governs up to the end of the first sentence, and each inner lead refines it.
- «en producción desde el 2026-03-17:» governs «exportación en CSV y firma de cada lote» up to the next inner lead. «construido y desactivado:» governs «exportación en Parquet, que depende de la ampliación del almacenamiento (RM-41)» up to the closing element.
- «todo ello, solo para la región UE» governs from the end. «Todo ello» shows that it governs the whole first sentence: both inner groups and their statuses.
- The second sentence has no lead. It holds two independent statements, each with its subject and its verb.

> Edit: Especificado; en producción desde el 2026-03-17: exportación en CSV y firma de cada lote; construido y desactivado: exportación en Parquet, que depende de la ampliación del almacenamiento (RM-41); todo ello, solo para la región UE. La exportación en CSV requiere el rol de auditor. Cada lote caduca a los 30 días.

At edit depth, only the second sentence changes: its two statements become two sentences, and no word is added. Each semicolon of the first sentence closes a scope, so a split there moves a boundary after a lead, and the edit records a C6 finding with a proposed order instead.

> Restructure: Solo para la región UE: especificado; en producción desde el 2026-03-17: exportación en CSV y firma de cada lote; construido y desactivado: exportación en Parquet, que depende de la ampliación del almacenamiento (RM-41). La exportación en CSV requiere el rol de auditor. Cada lote caduca a los 30 días.

The closing element moves to the front as the lead of the group, in its own words, because «todo ello» shows which statements it supports; «todo ello» only pointed back, and the front position does that work. The group is two inner groups, a short group, so it stays in one sentence (form 2). Form 1 is also correct here, at the cost of repeating two leads: «Solo para la región UE: especificado; en producción desde el 2026-03-17: exportación en CSV y firma de cada lote. Solo para la región UE: especificado; construido y desactivado: exportación en Parquet, …». Form 3 does not fit: the sentence after the group has no lead, so the end of the group would not be visible. The order already fits a status cell: the statuses and what they cover, then a condition and a behavior. The cell goes from 52 words to 49: «todo ello» and the «y» of the split chain are gone; no signal remains.

**A history cell, with dated leads and a boundary with two readings** (column «Historial», 66 words):

> Original: Decidido el 2026-05-04: la exportación pasa al nuevo clúster; el registro queda en solo lectura hasta que termine el traslado; los lotes anteriores al traslado se conservan 400 días. Aprobado el 2026-02-10: el presupuesto de la ampliación del almacenamiento (RM-41). Revisado el 2026-06-22: el traslado se aplaza al tercer trimestre de 2026 y el registro se amplía a 2 TB (DR-14). Pendiente: la fecha del traslado.

The marks of step 1:

- «Decidido el 2026-05-04:» governs three statements, up to the end of its sentence.
- «Aprobado el 2026-02-10:» governs one statement.
- «Revisado el 2026-06-22:» governs a chain of two statements. «(DR-14)» governs from the end, and the cell does not show whether it supports both statements or only the second: a boundary with two readings.
- «Pendiente:» governs up to the end of the cell.

> Edit: The cell stays as worded.

At edit depth, a split inside «Decidido el 2026-05-04:» takes two statements out of the lead, or needs a repeated lead, which is an added word; a split inside «Revisado el 2026-06-22:» can cut DR-14 from a statement that it supports. The edit records two findings: a C6 finding with the proposed order (the entries are not in date order), and an M4 finding that becomes an open question on DR-14.

> Restructure: Aprobado el 2026-02-10: el presupuesto de la ampliación del almacenamiento (RM-41). Decidido el 2026-05-04, sobre la exportación, el registro y los lotes anteriores al traslado. La exportación pasa al nuevo clúster. El registro queda en solo lectura hasta que termine el traslado. Los lotes anteriores al traslado se conservan 400 días. Revisado el 2026-06-22: el traslado se aplaza al tercer trimestre de 2026 y el registro se amplía a 2 TB (DR-14). Pendiente: la fecha del traslado.

The entries were in no consistent date order, so they now go oldest first, each with its own date; «Pendiente:» stays after the entries. The decided group has three statements, so its lead becomes a sentence of its own (form 3), and the next lead, «Revisado el 2026-06-22:», closes the group. The words «sobre la exportación, el registro y los lotes anteriores al traslado» are orientation, listed with their source: the three statements that follow. The revised group stays in one sentence, exactly as worded, with the open question on DR-14; the uncertain boundary holds back that group only. The cell goes from 66 words to 77: the orientation words add 11, and without them the ratio is 1.00. [The owner's facts](meaning-protection.md#the-owners-facts) settles DR-14 in a second pass.

---

## Coherence and the depth of a rewrite

The owner chooses one of three depths: `edit` («edición»), `restructure` («reestructuración»), or `cold-reader rewrite` («reescritura para un lector nuevo»). If the owner does not choose, use edit and say so. The table of what each depth permits is in SKILL.md and in [meaning protection](meaning-protection.md#the-m-rules-by-depth). For the C rules:

- **Edit.** Fix what can be fixed inside a sentence (C4, a pronoun, a repeated term, or a subject written out for C5). Record each other C problem as a finding with a proposed order.
- **Restructure.** Reorder sentences and paragraphs within a section, split and merge paragraphs, add an orientation sentence, a frame, a label, or a gloss, and take a dense cell or item through cell mode.
- **Cold-reader rewrite.** Restructure, and also add an introduction, an overview, or a glossary section, and move content between sections, after the owner approves an outline.

A subject written out for C5 is a fix at edit depth only when the original gives that subject one reading; otherwise it is an open question (M5).

The limits that hold at every depth are in [meaning protection](meaning-protection.md#the-m-rules-by-depth): an order that carries meaning (steps, precedence, chronology, numbered requirements) is protected, also inside a cell; an orientation sentence, a frame, a label, and a gloss add no content and are listed with their sources; and each reorder is read for what it implies.

---

## The discourse pass

The discourse pass is the first working step of every workflow: writing new text, a rewrite, and a review. It comes before the sentence pass.

1. **State the reader and the prerequisites.** Ask the owner; without an answer, assume them and say what you assumed.
2. **Write the point of each section and each paragraph in one line:** what it is about and what the reader takes from it. If you cannot state the point in one line, the paragraph has two topics or none: a C3 finding.
3. **Check the order of the points.** Mark each thing used before it is introduced (C2), each dependence on later text, and each place where two threads are interleaved (C3).
4. **Act as the depth permits.** At edit depth, record the findings and propose an order; fix only what can be fixed inside a sentence. At restructure depth, reorder, frame, and add orientation within the limits. At cold-reader depth, write the outline, get the owner's approval, then apply it.
5. **Then run the sentence pass** (P, then L), and then the M checks.

---

## The paragraph map

The paragraph map is a deliverable from restructure depth up, and a working note at edit depth. It has one line for each paragraph: its number, its point, and what changed in its order. Keep it compact. The map is written in the language of the user: for a Spanish-speaking user, its headers and points are Spanish.

| # | Idea principal | Cambio de orden |
|---|---|---|
| 4.1 | Los expedientes cerrados hace más de cinco años pasan cada mes al archivo histórico, que solo admite consultas, y la destrucción de un expediente requiere la autorización de la comisión de valoración documental | Frase de orientación añadida (fuente: 4.1, oraciones 1 a 4); el día del paso al archivo, junto al paso |

---

## The cold-read check

The cold-read check tests the result. It is required from restructure depth up, and recommended for any text for new readers.

1. A reviewer who has not seen the document, its subject, or the paragraph map reads each section once, in order, with only the stated prerequisites.
2. Without looking back, the reviewer writes: what the section is about; its point in two sentences; each term, actor, or abbreviation that was not introduced; each place where the reviewer had to stop or read again, and why.
3. The writer compares the answers with the paragraph map. A mismatch is a C finding, and the text is corrected, not the reviewer.

With agents, the reviewer is a subagent that receives only the text and the prerequisites. A correction made after the cold-read check is a change after the independent check: a reviewer reads it again (M7).
