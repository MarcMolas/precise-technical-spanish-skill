# Legibility rules: L1 to L7

The L rules need judgment. They are weighed against each other, against the [precision rules](precision-rules.md), and against the [coherence rules](coherence-rules.md). When a C rule and an L rule conflict, the C rule wins: words that orient the reader are not waste, and a correct order matters more than a sentence shape. When a P rule and an L rule conflict, the P rule wins: a longer sentence that is exact is better than a short one that is not. When two L rules conflict, choose what a careful reader of this text type finds easier. The judgment weighs three things: whether the reader can follow the logic in one reading, whether each condition, exception, and reason stays with the statement it governs, and how many words the choice costs. No numeric limit is a rule; the numbers in this file are diagnostics, provisional and not calibrated for Spanish until a pilot on a Spanish corpus.

Each rule below has the rule, why it matters, and examples; the checks for each rule are in the [review checklist](review-checklist.md). For L1 to L4 there are three examples: the weak text, an over-corrected version, and a balanced version. The over-corrected version is what a rigid controlled Spanish produces: short sentences, a subject repeated in each sentence, a closed set of verb forms (no subjunctive, no compound tense, no progressive, no gerund), a fixed list of connectors, and a fixed list of preferred verbs. A line under it says what it lost. Word counts are whitespace-separated words.

In these examples the writer knows the facts. In a rewrite, the M rules of [meaning protection](meaning-protection.md) also apply: a connecting word, an actor, or a value goes into the rewrite only when the original states it.

---

## L1 One main idea in each sentence, with everything that belongs to it

**Rule.** A sentence carries its condition, its exception, and its reason when they govern the main clause; a split must not cut that link. Weigh each split in these terms:

- Keep one subject with two or three short coordinated verbs in one sentence when the verbs share the same force and the same condition («El proxy valida el token y reenvía la petición»).
- Split when two verbs have different requirement keywords or different conditions, or when the sentence joins independent clauses with different actors.
- Split a chain of clauses joined by semicolons, «y», or gerunds into its ideas, and turn three or more parallel conditions or actions into a vertical list (L5).

There is no word limit. As a diagnostic only: a sentence over about 40 words deserves a look, and most technical prose reads well with a mean of about 18 to 30 words and with varied lengths. Spanish needs more words than English for the same content (articles, and «de» complements where English stacks nouns), so the English figures do not carry over.

**Chains inside a cell or a list item.** "The structure is protected" is not a reason to leave a chain unread: the inside of a table cell or a list item is text, not structure. At edit depth, a chain of independent statements becomes sentences in the same cell, when each statement already has its subject and verb and no word is added. At restructure depth and above, a cell or item with more than one statement goes through [cell mode](coherence-rules.md#cell-mode) (C6).

**The scope of a lead.** A lead (a status lead, a dated lead, a topic lead with a colon, a scope phrase, a requirement keyword) governs the statements after it («Especificado; en producción desde el 17 de marzo de 2026: a; b; c.»); a closing reference or a trailing status governs its group backward. A split inside the group that a lead governs takes one of the three forms of [M4](meaning-protection.md#m4-keep-the-force-and-the-status), and no statement ends up outside the lead that governed it.

**Why it matters.** A chain of clauses makes the reader hold every clause in memory to find which one governs which. A split that separates a value from its condition, or a rule from its exception, makes the reader rebuild a link that the writer cut.

> Weak (70 words): Al arrancar, el planificador lee la tabla de trabajos, que queda bloqueada durante la lectura; los trabajos cuya próxima ejecución ya ha pasado se ejecutan de inmediato salvo que tengan desactivado el indicador de recuperación, en cuyo caso se omiten y su próxima ejecución se aplaza; los trabajos añadidos en tiempo de ejecución se detectan antes de que transcurra un intervalo de sondeo, que por defecto es de 30 s.

> Over-corrected (84 words): El planificador lee la tabla de trabajos al arrancar. La tabla de trabajos está bloqueada durante la lectura. Algunos trabajos tienen una hora de ejecución pasada. El planificador ejecuta estos trabajos inmediatamente. Un trabajo puede tener desactivado el indicador de recuperación. Después, el planificador omite el trabajo. Después, el planificador aplaza la próxima ejecución del trabajo. Un usuario puede añadir un trabajo en tiempo de ejecución. El planificador detecta este trabajo en un intervalo de sondeo. El intervalo de sondeo es de 30 s.

What it lost: «algunos trabajos» turns "every job whose time has passed" into an unstated subset; the recovery flag is no longer visibly an exception to «se ejecutan de inmediato»; two «después» add a time order; «un usuario» is an invented actor; without the subjunctive, «antes de que transcurra» became «en un intervalo», which no longer states a deadline; «es de 30 s» turns a default into a fixed value. It is 20% longer than the weak text.

> Balanced (72 words): Al arrancar, el planificador lee la tabla de trabajos, que queda bloqueada durante la lectura. El planificador ejecuta de inmediato cada trabajo cuya próxima ejecución ya ha pasado, salvo que el trabajo tenga desactivado el indicador de recuperación; en ese caso, el trabajo se omite y su próxima ejecución se aplaza. Un trabajo añadido en tiempo de ejecución se detecta antes de que transcurra un intervalo de sondeo (por defecto, 30 s).

Three ideas, three sentences. The exception stays in the sentence of the rule it limits, and the semicolon that remains joins the exception to what happens in that case. The balanced version is 3% longer than the weak text: the repeated subjects «el planificador» and «el trabajo» give each statement its actor.

**When to keep and when to split a compound requirement.** The examples are from a document that declares Spanish keywords (P4).

> Keep: El proxy DEBE validar el token y reenviar la petición.

One subject, one keyword, one condition for both verbs. Two sentences would repeat the subject and the keyword and add nothing.

> Split: El cliente DEBE reintentar con espera exponencial y DEBERÍA registrar cada intento fallido.

> Balanced: El cliente DEBE reintentar con espera exponencial. El cliente DEBERÍA registrar cada intento fallido.

The verbs have different keywords. In two sentences, each keyword has one verb in its scope. An omitted subject would have one candidate here, but a requirement is read and cited alone, so the new sentence repeats the subject and its force has a stated actor.

The checks for L1 are in the [review checklist](review-checklist.md#l1-one-main-idea-in-each-sentence-with-everything-that-belongs-to-it).

---

## L2 Keep the logic visible

**Rule.** Use the connecting words that carry the reasoning: «porque», «ya que», «por eso», «por lo tanto», «para que», «aunque», «salvo que», «si», «cuando», «mientras», «pero», «sin embargo». The list is not closed: any connecting word of standard Spanish is available when it states the relation that is true. Subordinate clauses, also with the subjunctive, are good Spanish and often the most precise form. A row of short sentences without connecting words makes the reader rebuild the logic. Each connecting word states a relation (cause, condition, contrast, time, purpose); use it only when that relation is true and, in a rewrite, only when the original states it.

**Connecting words with two readings.** Use them where the sentence leaves one reading; otherwise choose the word that states the relation.

| Word | Readings | A form with one reading |
|---|---|---|
| «como» | Cause («Como el disco está lleno, …»), manner or conformity («Como indica la tabla 2, …»), comparison, condition with the subjunctive («Como falle la réplica, …») | «Porque», «ya que»; «si» for a condition |
| «mientras» / «mientras que» | «Mientras» is time; «mientras que» is contrast, and some writers use either for both | «Mientras» at the start for time; «, mientras que» or «en cambio» for contrast |
| «cuando» | Time of an event that will occur; condition that might not occur | «Cuando» for time; «si» for a condition |
| «siempre que» | With the subjunctive, usually a condition («siempre que el disco tenga espacio»), and "each time" when the main clause is a future or an instruction («Siempre que se reinicie el nodo, revisar el registro»); with the indicative, each time | «Si», «con la condición de que»; «cada vez que» |
| «pues» | Cause («…, pues el disco está lleno»); consequence, between commas («El disco, pues, debe vaciarse») | «Porque»; «por lo tanto» |
| «por lo que» | Consequence of the whole clause before it, or of its last part only | «Por eso» after a full stop, or a sentence that names the cause |
| «desde que» | Time («desde que se reinició el nodo»); cause in some varieties | «Desde que» for time; «porque» for a cause |

**A gerund hides the relation it states.** «Reiniciando el servicio, se libera la memoria» can state a means, a condition, a time, or a cause. A gerund is correct Spanish (L4), but the reader must infer its relation. Read each gerund for the relation it states, and use a connecting word where the relation matters to what the reader does.

**Why it matters.** The relations between facts are part of the content. A reader who must infer a cause can infer the wrong one, and a translator has no word to translate.

> Weak (33 words): Teniendo cada nodo su propia caché y yendo las escrituras al primario, una lectura en otro nodo puede devolver datos obsoletos, enviándose por ello al primario la lectura que sigue a una escritura.

> Over-corrected (30 words): Cada nodo tiene una caché propia. Las escrituras van al primario. Una lectura en otro nodo puede devolver datos obsoletos. Además, una lectura después de una escritura va al primario.

What it lost: the first two sentences are the cause of the third, and nothing says so; «además», taken from a fixed list of connectors, presents the consequence in the fourth sentence as one more fact.

> Balanced (35 words): Como cada nodo tiene su propia caché y las escrituras van al primario, una lectura en otro nodo puede devolver datos obsoletos. Por eso, la lectura que sigue a una escritura se envía al primario.

«Como» at the start of the sentence, with the indicative and a clause that states a fact, reads as cause; with a verb of saying or showing («Como indica la tabla 2, …») it means "as". The gerunds of the weak text stated a cause and a consequence without naming either.

> Weak: El agente envía una alerta siempre que el uso del disco supera el 90 %.

> Balanced: El agente envía una alerta cada vez que el uso del disco supera el 90 %.

With the indicative, «siempre que» means "each time"; a reader who expects a condition reads "provided that". «Cada vez que» has one reading.

The checks for L2 are in the [review checklist](review-checklist.md#l2-keep-the-logic-visible).

---

## L3 Economy

**Rule.** Use the fewest words that keep the meaning and the links. Orientation sentences, frames, labels, and glosses that the C rules call for are not waste. «Su» and the other pronouns are permitted when P3 holds, and so is the omitted subject. Do not repeat the subject in every sentence. Remove words that carry nothing. In Spanish technical prose, the usual padding is:

- An empty verb with a noun that carries the action: «proceder a la verificación de», «llevar a cabo», «realizar», «efectuar» + noun («efectuar una comprobación de»).
- Frames that announce instead of saying: «cabe señalar que», «hay que tener en cuenta que», «es por ello que», «el hecho de que», «en lo que respecta a».
- Long compound prepositions where a short one states the same relation: «con el objeto de», «a fin de» («para»); «con anterioridad a» («antes de»); «de cara a», «a nivel de» where no level is meant.
- A pasiva perifrástica with a nominalization («la verificación es realizada por el sistema») where a verb states the same.

These are not wrong; they cost words. A nominalization that names a thing stays: a heading («Sustitución del filtro»), a defined term («par de apriete»), or a status.

For a rewrite, length is a check, and growth is the signal. The length line gives the ratio with everything and without the added orientation sentences, frames, labels, and glosses; the growth signal applies to the second figure. When the rewrite is more than about 10% longer than its original by that figure, find the cause (over-splitting, repeated nouns, «de» chains) and state it. A rewrite can grow where the original was telegraphic or left a step out. A shorter rewrite needs no reason, unless it is more than about 25% shorter: then check block by block that nothing was dropped (M2). Do not pad or cut text to move the ratio.

**Why it matters.** Each word that carries nothing costs the reader time and hides the words that carry the content. A rewrite that grows by a third also gives the owner a third more text to review.

> Weak (53 words): Cabe señalar que, con el objeto de garantizar que el proceso de copia de seguridad pueda llevarse a cabo de manera satisfactoria, es necesario que el operador proceda a la comprobación de que el espacio libre en disco es, como mínimo, igual al tamaño de la base de datos más un 10 %.

> Over-corrected (58 words): La copia de seguridad necesita espacio libre en disco. El espacio libre en disco debe ser igual al tamaño de la base de datos más un 10 %. O el espacio libre en disco debe ser mayor. El operador debe comprobar esto. Si el espacio libre en disco no es suficiente, la copia de seguridad no se completa.

What it lost: «como mínimo» became two sentences; «esto» can point to either requirement; «suficiente» brings back the vague word that the value had replaced; the purpose («para que … pueda llevarse a cabo») became a separate statement of need. It is longer than the padded original.

> Balanced (34 words): Para que la copia de seguridad pueda completarse, el operador debe comprobar que el espacio libre en disco es, como mínimo, igual al tamaño de la base de datos más un 10 %.

The balanced version is 36% shorter than the weak text. A cut this large calls for the block-by-block check of M2: the purpose, the actor, the obligation, and the value are all still there.

**A chain of nominalizations.**

> Weak: Se procede a la realización de la verificación de la firma del paquete.

> Balanced: El instalador verifica la firma del paquete.

(The actor comes from the writer. In a rewrite without it, the balanced form is «Se verifica la firma del paquete.»)

The checks for L3 are in the [review checklist](review-checklist.md#l3-economy).

---

## L4 Verb forms that tell the truth about time

**Rule.** All tenses, moods, and forms of standard Spanish are available. Use the one that states the real time, status, and mood: the present indicative for what is always true and for specified behavior; the pretérito perfecto compuesto for a completed event that matters now; the past tenses for history; the status words of the set («está previsto», «está programado», «se prevé») for plans; the future for a decided future event, a fixed date, or the certain result of a stated condition; the conditional for hypotheses; the subjunctive where the event is not yet certain, is wanted, or is a condition; «estar» + gerundio for what is in progress. In a specification that declares keywords, the future never states an obligation (P4).

Mood carries meaning. A subjunctive is never "simplified" to an indicative, a compound tense is never flattened to a simple one, and a future is never turned into a present: each of these changes what the sentence states (M4). Gerunds, participles, and infinitives are fine when their subject is the subject of the main clause, is stated, or has one candidate; the generic reader of a procedure or an interface text is one candidate («Al pulsar “Guardar”, la aplicación guarda los cambios»). An «al» + infinitive or a gerund whose subject has two candidates is a defect. Prefer a verb to a noun made from a verb («decidir», not «tomar una decisión») when no meaning is lost.

**Gerunds.** The Guía panhispánica de lenguaje claro y accesible (RAE and ASALE, 2024, pp. 79 to 82) treats the gerund of simultaneity and manner and the gerund in «estar» + gerundio as correct, and advises against three uses: the gerund of posteriority when the second action is not immediate, the gerund that specifies a noun as an adjective would, and the linking gerund that adds an action with no relation of manner. Those three uses are findings under L4. Every other gerund is a signal: read it for the relation it states (L2), and keep it when that relation is clear.

**Why it matters.** The verb form is the cheapest way to say whether something exists, is in progress, is planned, or is only a condition. With a closed set of forms, a writer must write a plan as a present fact, a condition as a fact, or add words to say what the form would have said.

> Weak (37 words): La migración de la base de datos de pedidos al nuevo clúster se encuentra actualmente en curso, con una finalización prevista en mayo, tras lo cual está programada la retirada del clúster antiguo, en servicio desde 2019.

> Over-corrected (32 words): El equipo migra la base de datos de pedidos al nuevo clúster. La migración termina en mayo. Después, el equipo retira el clúster antiguo. El clúster antiguo entró en servicio en 2019.

What it lost: «migra» reads as a fact or a habit, not as work in progress; «termina en mayo» turns an expectation into a fact; «retira» turns a scheduled step into a decided one; «el equipo» is an invented actor, and a word with two senses (P6); «entró en servicio en 2019» no longer says that the old cluster is still in service.

> Balanced (37 words): La base de datos de pedidos se está migrando al nuevo clúster, y está previsto que la migración termine en mayo. Tras la migración está programada la retirada del clúster antiguo, que está en servicio desde 2019.

«Se está migrando» states work in progress, «está previsto que … termine» an expectation in the subjunctive, «está programada» a step that depends on the migration, and «está en servicio desde» a state that still holds.

**A verb and a mood that change the task.**

> Over-corrected: Comprobar que la válvula está cerrada.

> Balanced: Asegurarse de que la válvula esté cerrada.

What it lost: «asegurarse de que … esté» makes the reader responsible for the result (close the valve if it is open); «comprobar que … está» asks only for an inspection. The verb carries most of that difference («asegurarse de que» also takes the indicative in standard Spanish), and the subjunctive marks the state as one to reach. A controlled language that bans the subjunctive and keeps «comprobar» as its preferred verb makes this change by rule.

**A hypothesis written as a fact.**

> Over-corrected: Con una segunda región, el tiempo de recuperación es de 5 minutos.

> Balanced: Con una segunda región, el tiempo de recuperación sería de 5 minutos.

The design alternative is not built. The present states it as a fact about the system.

**An «al» + infinitive whose subject has two candidates.**

> Weak: Al reiniciar, el registro muestra la versión nueva.

> Balanced: Cuando el servicio se reinicia, el registro muestra la versión nueva.

The log does not restart, so the subject of «reiniciar» is not the subject of the main clause, and two candidates are left: the service that restarts, or the operator who restarts it. (The service as the subject comes from the writer.)

**A noun made from a verb.**

> Weak: El operador realiza la validación de la suma de comprobación y toma una decisión sobre la reversión.

> Balanced: El operador valida la suma de comprobación y decide si revierte el cambio.

### What each verb form states

| Form | When it is the exact one | Example |
|---|---|---|
| Presente de indicativo | What is always true; specified behavior; a current fact; a habit; a future event with a fixed date | El servidor devuelve `429` cuando un cliente supera la cuota asignada. El certificado caduca el 1 de marzo de 2027. |
| Pretérito perfecto compuesto | A completed event whose result matters now; in Spain, also an event within the current period. In much of America the pretérito perfecto simple covers this use too: in a rewrite, the tense of the original stays | El proveedor ha corregido la vulnerabilidad en la versión 2.4.1. |
| Pretérito perfecto simple | An event at a stated time in the past; history | La interrupción del 3 de junio de 2026 duró 47 minutos. |
| Pretérito imperfecto | A state or a repeated action in the past; the background of another past event | Cuando saltó la alerta, el disco estaba lleno. |
| Pretérito pluscuamperfecto | An event before another past event | El disco se había llenado antes de que saltara la alerta. |
| Futuro simple | A decided future event; the certain result of a stated condition; the mandate of contracts and tender documents (P4). Never conjecture in technical text | Si el disco se llena, la escritura fallará. |
| «Ir a» + infinitive | An event that is imminent or intended now; it states no mandate | La sesión va a cerrarse en 60 s. |
| «Está previsto», «está programado», «se prevé», «vence el» | A plan, a schedule, or an expectation, with its status | Está previsto publicar la versión 3.2 en el segundo trimestre de 2027. |
| Condicional | A hypothesis or a design alternative; a recommendation with «debería»; the future seen from the past | Una segunda región reduciría el tiempo de recuperación. |
| Presente de subjuntivo | An event not yet certain after «cuando», «hasta que», «antes de que», «para que»; a condition after «siempre que», «salvo que», «en caso de que»; after verbs of will, requirement, and doubt | Mantener pulsado el botón hasta que el indicador se encienda. |
| Imperfecto de subjuntivo | A remote condition («si fallara, … -ría»), against the open condition «si falla, …»; the past of the present subjunctive | Si el nodo primario fallara, la réplica asumiría el papel de primario en 30 s. |
| Futuro de subjuntivo | Legal text only; keep it there as worded (P4, M4) | Si el adjudicatario incumpliere el plazo, se aplicará la penalización del apartado 7. |
| «Estar» + gerundio | An action in progress now; exact for a status | El índice se está reconstruyendo; hasta que termine, las consultas usan el índice anterior. |
| Gerundio | An action at the same time as the main verb, or its manner, with the subject of the main clause | Encender el servidor manteniendo pulsada la tecla F2. |
| Participio | A completed state: as an adjective, or in an absolute construction with its own noun | Una vez cerrada la transacción, el cliente libera el bloqueo. |
| Infinitivo de instrucción | An instruction to a generic reader (L6) | Reiniciar el servicio. |
| Imperativo de usted | An instruction addressed to the reader (L6) | Reinicie el servicio. |
| «Deber», «tener que», «poder», «deber de» + infinitive | Force: see the table in P4 | El cliente debe enviar la cabecera `Idempotency-Key`. |
| Pasiva perifrástica | The patient comes first; with «por» and the agent when the agent is named; without it, a formal register | La solicitud es aprobada por el comité de cambios antes del despliegue. |
| Pasiva refleja | The actor is unknown, irrelevant, or everyone (P2) | Cada registro se almacena con su fecha de creación. |

The checks for L4 are in the [review checklist](review-checklist.md#l4-verb-forms-that-tell-the-truth-about-time).

---

## L5 Structure that fits the content

**Rule.** A sequence becomes numbered steps. Parallel items, conditions, or cases become a vertical list or a table. There is no sentence count limit for a list item or a cell; an item that grows long is a sign that the structure is wrong, and the inside of a cell is text to read, not structure to leave alone (see L1). In instructions, a precondition comes before the command, and a stop condition («hasta que») comes after it. The topic and the order of a paragraph are coherence rules (C1, C3). In a rewrite, a new list or table needs restructure depth and house rules that permit it.

**Why it matters.** Structure shows the reader what is parallel, what is ordered, and what is conditional before the reader reads a word of it.

> Weak: Para configurar la replicación, el primario necesita el registro binario activado, un usuario de replicación con el privilegio de replicación y un identificador de servidor único, la réplica tiene que poder conectarse al puerto 3306 del primario y, si el primario exige TLS, la réplica necesita el certificado de la autoridad de certificación.

> Balanced: Para configurar la replicación, se necesita lo siguiente:
>
> - En el primario: el registro binario activado, un usuario de replicación con el privilegio de replicación y un identificador de servidor único.
> - En la red: que la réplica pueda conectarse al puerto 3306 del primario.
> - Si el primario exige TLS: el certificado de la autoridad de certificación en la réplica.

**The precondition before the command.**

> Weak: Reiniciar el nodo si la comprobación de estado falla tres veces seguidas.

> Balanced: Si la comprobación de estado falla tres veces seguidas, reiniciar el nodo.

The reader who acts on the first words of the weak sentence restarts a healthy node.

**The stop condition after the command.**

> Weak: Hasta que el indicador parpadee en verde, mantener pulsado el botón de reinicio.

> Balanced: Mantener pulsado el botón de reinicio hasta que el indicador parpadee en verde.

At the front, the stop condition is read before the reader knows which action it ends. After the command, it tells the reader when to stop.

The checks for L5 are in the [review checklist](review-checklist.md#l5-structure-that-fits-the-content).

---

## L6 Register that fits the document

**Rule.** A procedure is imperative and short. A specification is exact and regular. A white paper or a concept paper argues: it needs connected reasoning, varied sentences, and honest emphasis. A policy keeps its terms of law. A contract or a tender document keeps «deberá», «podrá», the future of mandate, and the future subjunctive as it uses them (P4, M4). Do not make every document sound like a procedure.

**One instruction form.** The procedures of a document set use one instruction form: the infinitive («Reiniciar el servicio») or the usted imperative («Reinicie el servicio»), as the house rules decide. For new text without house rules, use the infinitive and state that choice at the top of the delivery. «Tú» is a house-rule choice for consumer interface text, not an error. In a rewrite, the form that the document uses stays unless the house rules direct a change. Two forms in one procedure are a finding.

**Why it matters.** The register tells the reader what to do with the text: follow it, implement it, weigh it, or obey it. A white paper written as a procedure states facts and leaves out the argument that the reader came for. A procedure that changes its instruction form makes the reader wonder whether the steps have different authors or different readers.

> Weak (white paper): El sistema usa una cola. La cola guarda los eventos. El consumidor lee los eventos. El consumidor puede estar desconectado. Los eventos se quedan en la cola.

> Balanced: Situamos una cola entre los productores y el consumidor porque el consumidor está desconectado una hora como máximo en cada ventana de mantenimiento. La cola conserva los eventos mientras el consumidor está desconectado, de modo que no se pierde ningún evento y los productores no esperan al consumidor.

The «nosotros» of «situamos» is the authors, whom the white paper names (P2).

> Weak (procedure): Detenga el servicio. Hacer una copia del archivo de configuración. Edita el parámetro `max_conn`.

> Balanced (infinitive, the default): Detener el servicio. Hacer una copia del archivo de configuración. Editar el parámetro `max_conn`.

> Balanced (usted imperative, where the house rules choose it): Detenga el servicio. Haga una copia del archivo de configuración. Edite el parámetro `max_conn`.

> Weak (policy): Puedes pedir que borremos tus datos.

> Balanced: El interesado podrá solicitar al responsable del tratamiento la supresión de sus datos personales.

The balanced text keeps the force of the weak one, a permission to ask, in the form that normative text uses for it («podrá», P4), and adds no condition. It names the parties and the action with the policy's terms of law («interesado», «responsable del tratamiento», «supresión», «datos personales»). (That the «nosotros» of «borremos» is the controller comes from the writer.)

> Original (technical specifications of a tender): El adjudicatario deberá entregar el informe mensual en los cinco primeros días hábiles de cada mes.

> Weak rewrite: Entregar el informe mensual en los cinco primeros días hábiles de cada mes.

> Precise rewrite: The original stays as it is.

The weak rewrite turned a contractual obligation of a named party into a procedure step with no actor.

The checks for L6 are in the [review checklist](review-checklist.md#l6-register-that-fits-the-document).

---

## L7 Write for readers with Spanish as a second language and for translation

**Rule.** Use standard vocabulary before rare vocabulary when both are exact. In new text, use international Spanish when the house rules name no variant: no regional word where a word that all readers know is exact. In a rewrite, a regional or variant word stays as it is; a change is a term question for the owner (M6), unless the house rules or the glossary map the word. Use no idiom («modismo»), no colloquial word, and no set phrase with an opaque meaning. In new text, when the glossary is silent, use an established Spanish term before an unadapted anglicism; in a rewrite, a term change is a term question (M6). Treat a chain of «de» complements (about four or more links) or a long noun group, and a chain of adverbs in «-mente», as signals to read the sentence again. A fixed compound such as «base de datos» or «tiempo de espera» is one term, not a link of the chain. A defined term, a product name, or an interface label that is a longer chain stays as it is (P1, M1). Long words and technical terms are fine when they are the exact ones. Do not make the content simpler than it is.

**Why it matters.** A reader with Spanish as a second language, a reader from another country, and a translation engine read an idiom word by word. A chain of «de» complements hides which noun each complement modifies, and the reader has to guess.

> Weak: Si el despliegue canario se tuerce, hay que tirar para atrás y levantar otra vez los servidores viejos; el valor del parámetro de tiempo de espera del grupo de conexiones de la base de datos se setea en el fichero de config.

> Balanced: Si el despliegue canario falla, revertir a la versión anterior y volver a iniciar los servidores de la versión anterior. El tiempo de espera del grupo de conexiones de la base de datos se configura en `config.yaml`.

«Se tuerce» is an idiom, «tirar para atrás» a colloquial phrase, and «levantar» jargon with an opaque meaning. «Setear» is an anglicism that is not established in standard Spanish, where «configurar» is. «Fichero» is usual in Spain, and «archivo» is understood everywhere; in this new text, the file has its own name. «Despliegue canario» stays: it is the exact technical term. The chain of the weak text has five links after «el valor»; the balanced text has three, because «tiempo de espera» and «base de datos» are fixed compounds. «Hay que» became the procedure's instruction form (P2, L6). (The file name and the version that «viejos» refers to come from the writer. In a rewrite, «fichero» stays, as every regional word does, and a change is a term question.)

**A chain of adverbs in «-mente».**

> Weak: Actualmente, el agente normalmente sincroniza automáticamente los registros.

> Balanced: Desde la versión 4.1, el agente sincroniza los registros de forma automática cada 15 minutos.

«Actualmente» and «normalmente» hid a status and a frequency. (The version and the frequency come from the writer; «normalmente» also hid the exceptions, which the writer states or rules out. In a rewrite without these facts, each is an open question.)

**Exact terms stay.**

> Over-simplified: La petición se puede enviar otra vez sin ningún efecto malo.

> Balanced: La petición es idempotente.

For engineers, «idempotente» is the exact and shorter term. Explain it once in a guide for readers who do not know it; do not replace it.

The checks for L7 are in the [review checklist](review-checklist.md#l7-write-for-readers-with-spanish-as-a-second-language-and-for-translation).
