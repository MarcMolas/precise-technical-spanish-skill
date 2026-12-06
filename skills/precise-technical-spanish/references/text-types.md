# Text types

Precision means different things in different documents. This file gives, for each text type, what precision means there, the register, the default order of information, the typical defects, and a short example pair. The rules themselves are in [precision rules](precision-rules.md), [coherence rules](coherence-rules.md), and [legibility rules](legibility-rules.md); the conventions that a document set decides once (the instruction form, the decimal sign, the safety label scheme, the variant of Spanish) are in [Spanish conventions](spanish-conventions.md).

The order of information is the order that the coherence rule C3 expects by default; the house rules can set another. A document often mixes types: a «pliego de prescripciones técnicas» with a justification section, a README with an installation procedure, a «memoria técnica» with a roadmap table. Classify each part, and apply the register of that part (L6). Do not make every part sound like a procedure.

Under each type, the Spanish document kinds that it covers are named where that helps. The examples are new text, so the writer has the facts. In a rewrite, a value, an actor, or an identifier that the original does not have becomes an open question ([meaning protection](meaning-protection.md)).

---

## Procedure, runbook, work instruction

Covers «procedimiento», «instrucción técnica», «instrucción de trabajo», «manual de operación», «guía de ejecución», and the steps of a «manual de mantenimiento».

**What precision means.** One action in each step; two actions share a step only when the reader performs them at the same time («Mantener pulsado el botón de reinicio y conectar el cable de alimentación»). The precondition comes before the command, and a stop condition («hasta que …») comes after it (L5). The expected result follows the action, so that the reader knows the step worked. Values, tolerances, and limits are in the step, not in a note. Steps are in the order of execution, and a step that restores a state (reconnect, re-enable, exit maintenance mode) is present.

**Notes.** A note informs and never instructs. The procedure works with every note removed: an action in a note moves to a step, and a risk in a note becomes a safety message.

**Safety messages.** A safety message comes before the step it protects, one message for each risk, and it is built in this order:

1. The label that fits the risk, from the one label scheme of the document set ([Spanish conventions](spanish-conventions.md#8-safety-label-schemes)).
2. The command or the condition: what to do, or not to do, to avoid the risk.
3. The risk and its consequence, stated specifically. A label alone, or a hazard with no command, is not a safety message.

**Register.** Short, in the one instruction form of the document set, the infinitive or the usted imperative, which the house rules decide ([Spanish conventions](spanish-conventions.md#1-the-settings-and-their-defaults), L6). Present indicative for results.

**Order of information.** Goal and when to use the procedure; prerequisites; steps, each safety message before its step; expected result.

**Typical defects.** Two or more actions in one step; the condition after the command («Purgar el circuito si hay aire en el visor»); a gerund that hides the order or the condition of two actions («Abrir la válvula, comprobando la presión»); no expected result; a stop with no criterion («girar un poco»); a warning that describes a hazard and gives no command; a label with no risk («PRECAUCIÓN: Cuidado con el par de apriete»); an instruction hidden in a note; an instruction disguised as a description with a «se» form or a future («Se apretarán los tornillos»); two instruction forms in one set; a missing step at the end; «según sea necesario» or «si procede» with no criterion.

> Weak: 4. Ajustar la tensión de salida girando el potenciómetro, tras desconectar la carga si la fuente está en servicio. NOTA: No pasar de 12,5 V.

> Precise:
>
> 4. Si la fuente está en servicio, desconectar la carga de la salida J2. El LED «OUT» se apaga.
>
> PRECAUCIÓN: No superar 12,5 V en la salida J2. Una tensión superior puede dañar los equipos conectados.
>
> 5. Girar el potenciómetro R7 hasta que el voltímetro indique 12,0 V ± 0,1 V.
> 6. Si la carga se desconectó en el paso 4, conectar la carga a la salida J2. El LED «OUT» se enciende en verde.

The condition stands before its command, and the stop condition after the command it ends. The limit that the note hid is now a safety message, with its command first and its consequence stated, before the step that it protects. Step 6 restores the state that step 4 changed. A note that only informs stays a note: «NOTA: El potenciómetro R7 tiene un recorrido de 20 vueltas.» In a set whose house rules choose the usted imperative, the same steps read «desconecte», «gire», «conecte».

---

## Specification and requirement

Covers «especificación de requisitos», «pliego de prescripciones técnicas», «norma técnica interna», and the requirements of an interface or protocol specification.

**What precision means.** One requirement in each sentence, with its keyword or its force word, its subject, and its condition. Defined terms are used as defined. Requirement identifiers are stable. The rationale is kept apart from the requirement, and normative text is marked apart from informative text (notes, examples, rationale). The document's convention decides the force words: English RFC 2119 and RFC 8174 keywords kept in English uppercase, Spanish keywords that the document declares («DEBE», «NO DEBE», «DEBERÍA», …), or the «deberá» and the future of mandate of a tender document ([P4](precision-rules.md#p4-exact-force)).

Where the document adopts requirement patterns of the EARS kind, each requirement takes one of five forms. The Spanish wording below is this skill's own; it is written with «DEBE», and the document's own force word replaces it:

- Always active: «El <sistema> DEBE <respuesta>.»
- During a state: «Mientras <estado>, el <sistema> DEBE <respuesta>.»
- On an event: «Cuando <evento>, el <sistema> DEBE <respuesta>.»
- On an unwanted condition: «Si <condición no deseada>, el <sistema> DEBE <respuesta>.»
- For an optional feature: «En la configuración con <función>, el <sistema> DEBE <respuesta>.»

The mood after «cuando» and «mientras» follows the main clause: with a present that states a general rule, the indicative («Cuando el operador confirma la orden, el sistema DEBE registrarla»); with «deberá» or a future of mandate, the grammar requires the subjunctive («Cuando el operador confirme la orden, el sistema deberá registrarla»). Use one pattern for each kind of requirement in a set; in a rewrite, the mood of the original stays (M4).

**Register.** Exact and regular. The same kind of requirement uses the same sentence pattern. The present indicative states specified behavior.

**Order of information.** For each section: purpose; terms; requirements; rationale and notes.

**Typical defects.** Two requirements in one sentence; a keyword with no subject, often in a «se» form («DEBE validarse la firma»); lowercase «debe», «debería», «puede», or «deberá» in a document that uses keywords; «puede» or «podrá» with two forces; «deber de» for an obligation; a requirement inside a note or an example; a keyword that the convention does not define («NUNCA DEBE»); «etc.» in a requirement; in new text, «y/o» where «A, B o ambos» states the same (in a rewrite, «y/o» stays); a «su», a relative, or an omitted subject with two candidates.

> Weak: REQ-07: Los justificantes deben conservarse durante un periodo suficiente y deberían sellarse, y se admite la descarga en PDF.

The owner's facts below supply actors, a period, and forces that REQ-07 does not state, so in a rewrite they are corrections: the rewrite keeps REQ-07 and lists the precise text for the owner as the wording ready to apply; new text written from the same facts reads the same ([the owner's facts](meaning-protection.md#the-owners-facts)). The facts (el gestor documental conserva y sella los justificantes; el plazo de conservación es de 5 años desde la fecha de emisión; el sellado con el sello electrónico del órgano es una recomendación; la descarga en PDF desde la sede electrónica es obligatoria; el documento declara como palabras clave DEBE y DEBERÍA; el propietario aprueba dividir REQ-07 en REQ-07a, REQ-07b y REQ-07c):

> Precise:
> REQ-07a: El gestor documental DEBE conservar cada justificante durante 5 años desde la fecha de emisión del justificante.
> REQ-07b: El gestor documental DEBERÍA sellar cada justificante con el sello electrónico del órgano.
> REQ-07c: La sede electrónica DEBE permitir la descarga de cada justificante en PDF.

Before those facts, a rewrite also keeps REQ-07 as it is, and the delivery lists the open questions that ask for them:

1. (critical, missing fact) ¿Qué componente debe conservar los justificantes, y cuál debe sellarlos?
2. (critical, ambiguity) «Se admite la descarga en PDF»: ¿un hecho sobre el producto actual o un requisito? Redacción para cada lectura: «Se admite la descarga en PDF» o «El <componente> DEBE permitir la descarga de cada justificante en PDF».
3. (major, missing fact) «Un periodo suficiente»: ¿cuál es el plazo de conservación, y desde qué hecho se cuenta? Redacción: «durante [plazo] desde [hecho que inicia el plazo]».
4. (major, missing fact) «Sellarse»: ¿con qué sello (el sello electrónico del órgano, un sello de tiempo, otro)?
5. (major, term question) ¿«Justificantes» incluye los acuses de recibo, o solo los justificantes de pago?

---

## Reference and architecture description

Covers «documento de arquitectura», «manual de referencia», «descripción funcional», and the descriptive part of a «memoria técnica».

**What precision means.** The present tense states behavior. Each component that acts is named; a «se» form that hides the component is the frequent Spanish defect here (P2). Each data item has the component responsible for it and the place where it is stored. The sequence of interactions is explicit. The description says what it does not cover, and what happens on failure. A paragraph covers one topic and opens with it (C1, C3), and each sentence starts from what the paragraph has established (C4). Descriptive text gives no instructions: an action that the reader must take moves to a procedure.

**Register.** Descriptive, third person, present tense.

**Order of information.** What the thing is; its parts; how they work together; what is not covered.

**Typical defects.** A «se» form or a passive that hides the component; «el sistema» for two or more components; plans mixed with present behavior; no failure behavior; an instruction in the middle of a description; a diagram that disagrees with the text.

> Weak: Las lecturas se validan y se agregan, y después se publican en el panel.

> Precise: El concentrador recibe la lectura de cada contador cada 15 minutos y descarta las lecturas sin firma válida. El servicio de agregación suma las lecturas de cada contador por horas y publica cada hora el resultado en el panel de consumo. Si el servicio de agregación no responde, el concentrador guarda las lecturas durante 72 horas. El concentrador no reenvía las lecturas descartadas.

---

## White paper, concept paper, proposal

Covers «libro blanco», «documento de posición», «propuesta técnica», and the part of a «memoria técnica» of a tender offer that argues the proposal.

**What precision means.** Each argument has its claim, its evidence, and its limit. Facts are kept apart from plans and from opinion (P8). Each number has its source. Each plan has its status. Each comparison names both sides. No hype: no superlative without evidence, no metaphor where a plain statement exists.

**Register.** Argued and connected: reasoning words («porque», «por tanto», «aunque», «pero»), varied sentence lengths, and emphasis that the evidence supports. The first person plural is fine for the authors' position, when the text says who the authors are (P2). This is the text type where rigid controlled language does the most harm: short sentences in simple tenses remove the argument and write plans as facts.

**Order of information.** For each section: claim; why it matters; evidence; limit or status.

**Typical defects.** A plan written as a fact; a metaphor or an idiom; a superlative without evidence; an opinion written as a fact; a claim with no source; a «nosotros» with no stated referent; a rewrite that reads like a procedure.

> Weak: Nuestra plataforma es la solución más segura del mercado para custodiar historias clínicas y cumple plenamente con toda la normativa.

> Precise: La plataforma cifra cada historia clínica con una clave propia de cada paciente y registra cada acceso. Una auditoría externa de octubre de 2026 no encontró ninguna incidencia crítica. Todavía no hemos solicitado ninguna certificación; tenemos prevista la primera solicitud para 2027.

---

## Policy, terms, and regulatory text

Covers «pliego de cláusulas administrativas particulares», «contrato», «condiciones generales», «política de privacidad», «acuerdo de nivel de servicio», and internal regulations.

**What precision means.** Terms of law stay as they are («interesado», «responsable del tratamiento», «adjudicatario»). Defined terms are used as defined. Each condition and exception stays with its rule. The text says who decides, who acts, and who is notified. Each time limit has its start event, and says whether it counts «días hábiles» or «días naturales». References to laws and to other sections stay exact. In a contract, a tender document, a standard, or a binding policy, «debe», «deberá», «tiene que», and the future of mandate stay exactly as the document uses them, and so does the future subjunctive where the document uses it; never replace one with another unless the house rules direct it (M4). A contract or a service level agreement also states, for each commitment, its measurement window, its exclusions, and its remedy.

**Register.** Formal, with the force words that the policy defines. The parties are named in the third person. The skill keeps the text precise; it does not judge legal effect and gives no legal advice.

**Order of information.** For each clause: who and what it covers; the rule; conditions and exceptions; who decides.

**Typical defects.** A term of law replaced by a plain word («usuario» for «interesado»); «deberá» replaced by «debe», «tiene que», or a present; an exception dropped in a split; «puede» or «podrá» with two forces; a time limit with no start event («en un plazo de 30 días»), or with no kind of day; an availability commitment with no measurement window or no exclusions; a policy written as a friendly guide in «tú».

> Weak: Borraremos tus datos en 30 días.

> Precise: El responsable del tratamiento suprimirá los datos personales del interesado en el plazo de 30 días naturales desde la recepción de una solicitud de supresión válida, salvo que el apartado 7.2 obligue al responsable del tratamiento a conservar esos datos.

---

## Roadmap, status report, changelog, decision record

Covers «hoja de ruta», «informe de estado», «registro de cambios», «registro de decisiones», and «acta».

**What precision means.** Status words have one meaning each, from the set's own status vocabulary. Dates are absolute. Past, present, and plan are kept apart. Each item has a status and, where the set has them, a responsible team and a date. A decision record has its context, the decision, the alternatives, and the consequences. A changelog entry has its version, its date, and its kind of change (added, changed, fixed, removed). An «acta» records its date, the attendees, each agreement («acuerdo») in the words agreed, and each action with its responsible party and its date; a proposal that was discussed and not agreed is not written as an agreement.

**Register.** Compact. Tables are common, and a cell can be a fragment when it has one reading (P7).

**Order of information.** Each reference stays beside the statement that it supports, in every kind of row or cell. An order that carries meaning (a chronology, a sequence of steps, a priority) is kept, also inside a cell.

- Roadmap or status row or cell: the status (the status word, and since when or by when); what; conditions and exceptions; what is not included or not done. In a cell with several statuses, the status that comes first is the status of the row's subject. Where the column header gives the status, a rewrite does not add it to the cell. A status cell that is also a chronology (dated segments in date order) keeps the chronology.
- History or changelog cell of a governance record: the entries in the original's order when that order is a consistent date order (oldest first or newest first), and otherwise oldest first; a plan or a next date after the entries. Each entry opens with its date or its dated lead, then says what changed, then the reason where the cell states one. An entry moves only together with its own date; a statement without a date stays with the entry that it follows.
- Decision record: context; decision; consequences.
- Decision cell: the decision and its date; what it covers; conditions and exceptions; what it leaves out or leaves open; consequences.
- «Acta»: date and attendees; agreements, in the order of the agenda; actions, each with its responsible party and its date; open items.

[Cell mode](coherence-rules.md#two-cells-in-cell-mode) shows a status cell and a history cell in these orders.

**Typical defects.** «Terminado», «listo», and «en producción» used for three different statuses, or one status with three names; relative dates («el próximo sprint», «en breve»); a plan in the present tense, which in Spanish can also state a scheduled future («La versión 5 incluye la firma por lotes» is a fact or a plan); history and plan in one cell; a discussion written as an agreement; a telegraphic cell rewritten into sentences that it did not need.

| Item | Weak | Precise |
|---|---|---|
| Firma por lotes | Terminada, sale en breve | Construida; probada en preproducción el 2026-11-27; despliegue en producción previsto para el 2026-12-15 |

---

## README and guide

Covers «guía de inicio», «guía de instalación», «manual de usuario», and the README of a repository.

**What precision means.** One sentence that says what the thing is and who it is for. Prerequisites with their versions. Commands that work as written, with placeholders marked. The expected output of each command. An honest status (experimental, stable, unmaintained). Where to get help, and the license.

**Register.** Direct. Steps in the instruction form of the house rules; the reader addressed as the house rules decide («usted» or «tú»), the same in the whole guide.

**Order of information.** What the thing is; for whom; how to start; details.

**Typical defects.** A marketing opening; a missing prerequisite; an unmarked placeholder in a command; «simplemente» or «basta con» before a step that has a precondition; claims such as «rapidísimo» with no number; «tú» and «usted» mixed.

> Weak: ¡Simplemente arranca el servicio y listo!

> Precise: Ejecutar `./arrancar.sh` desde la carpeta del proyecto con un usuario del grupo `servicio`. El script arranca el servicio en el puerto 8080 y muestra `servicio iniciado`.

---

## API and interface documentation

Covers API references, interface specifications, and the field descriptions of a data exchange format.

**What precision means.** Each parameter has its name, type, whether it is required, its default, its unit, and its allowed range. Each error has its code, the condition that causes it, and what the client can do. Rate limits, idempotency, side effects, and versions are stated. Examples match the schema and run as written. A number in a code example or a request body keeps the format of the code, whatever the house rules say for numbers in prose (M1).

**Register.** Regular reference form: the same fields in the same order for each endpoint or element. Present tense.

**Order of information.** For each entry: purpose; request; response; errors; limits.

**Typical defects.** «Opcional» with no default; a value with no unit («tiempo_espera: 30»); «devuelve un error» with no code; errors with no condition; an example that disagrees with the schema; a decimal comma inside a code example; an interface label in the text that differs from the label on the screen.

> Weak: `max_resultados` (opcional): cuántos resultados devolver.

> Precise: `max_resultados` (entero, opcional, valor por defecto 50): número máximo de resultados de cada página de la respuesta, de 1 a 500, ambos incluidos. Si el valor está fuera de ese intervalo, el servidor devuelve `400` con el código de error `PARAMETRO_FUERA_DE_RANGO`.

---

## Test, acceptance, and verification text

Covers «plan de pruebas», «protocolo de pruebas», «pruebas de aceptación», and the verification part of a «pliego de prescripciones técnicas».

**What precision means.** The environment is stated: versions, configuration, test data. Each step has one action. Each step that is checked has its expected result, with a value and its unit where there is one. Pass and fail criteria are stated before the test runs, including what happens on a partial result. Each test names the requirement identifier that it verifies.

**Register.** Steps in the instruction form of the house rules; expected results in the present tense.

**Order of information.** Environment; steps; expected result; pass and fail criteria.

**Typical defects.** «Funciona correctamente» as a result; a pass criterion with no value; an environment that is not stated; two checks in one step; a requirement identifier that is missing or paraphrased.

> Weak: Probar la firma masiva y comprobar que va bien.

> Precise: Entorno: preproducción, versión 4.2.1. Paso 3: firmar el lote `lote-500.zip` (500 documentos) desde el portal de tramitación. Resultado esperado: el portal firma los 500 documentos en 300 s o menos, y el servicio de validación da por válida cada firma. Criterio de superación: se cumplen las dos condiciones. Requisito verificado: REQ-31.

---

## User-interface text and messages

Covers interface labels, error and confirmation messages, and notification texts.

**What precision means.** Each message has one fixed wording, used every time the same condition occurs. An error message says what happened and the action that the user can take. A label names the thing with its glossary name. Placeholders (`{nombre}`, `%d`) are protected content (M1). Each string is written for translation and for agreement: a full phrase, no sentence built from fragments at run time, and a full phrase for each grammatical number where the interface permits it, because gender and number agreement around a placeholder breaks when the parts are assembled («Se ha eliminado {n} archivo(s)»). «Tú» or «usted» is a house rule, one for the whole interface ([Spanish conventions](spanish-conventions.md#1-the-settings-and-their-defaults)).

**Register.** Short and consistent. The form of address of the house rules, or no person; no blame, no humor.

**Order of information.** What happened; what the user can do.

**Typical defects.** Two wordings for one condition; an error message with no action; an error code with no text; a label that differs from the name in the documentation; a sentence assembled from parts, which a translation cannot reorder; «(s)» or «/a» where a full phrase for each form is possible; «tú» and «usted» mixed.

> Weak: ¡Vaya! Algo ha fallado con tu archivo.

> Precise: El archivo `{nombre}` ocupa más de 25 MB y no se ha subido. Suba un archivo de 25 MB o menos.

The precise message is in the usted form; where the house rules choose «tú», the action reads «Sube un archivo de 25 MB o menos».

---

## Incident report and postmortem

Covers «informe de incidente», «análisis posterior al incidente», and the incident part of an «informe de servicio».

**What precision means.** The chronology is in the past tense, with absolute times and their time zone: the pretérito perfecto simple for dated events, the imperfecto for a state that lasted. What is known is kept apart from what is assumed (P8). The causal chain is stated step by step, each step with its evidence, and a step without evidence is marked as a hypothesis. The conditional of conjecture or report («el fallo se debería a …») leaves the status open: write the hypothesis as one («Hipótesis sin confirmar: …», or «es posible que» with the subjunctive). Each action has a responsible party and a date.

**Register.** Factual and blameless: it names components, decisions, and conditions, not the faults of persons.

**Order of information.** Summary; timeline; cause; actions.

**Typical defects.** Relative times («al poco rato»); a cause stated as a fact with no evidence; a hypothesis in the conditional of conjecture; «error humano» as a root cause; a «se» form that hides who acted; actions with no responsible party or no date; a plan written as done.

> Weak: Al poco de cambiar la configuración se cayó la VPN de las oficinas por un certificado, y se arregló enseguida.

> Precise: A las 09:12 UTC del 2026-10-08, el equipo de redes aplicó la configuración 2026-41 en el concentrador VPN. Entre las 09:13 y las 09:55 UTC, ninguna oficina pudo conectarse a la VPN. El registro del concentrador muestra que la configuración 2026-41 usaba un certificado que había caducado el 2026-10-01. A las 09:55 UTC, el equipo de redes restauró la configuración anterior, y las 14 oficinas se conectaron de nuevo antes de las 09:58 UTC. Hipótesis sin confirmar: la revisión del cambio no comprobó la fecha de caducidad del certificado. Acción prevista: el equipo de redes añadirá una comprobación de caducidad de certificados a la revisión de cambios, a más tardar el 2026-11-15.
