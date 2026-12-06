# Precision rules: P1 to P8

The P rules are strict. Each violation is a finding, and a delivered text has no P finding left, except where only the owner can supply the fix; that finding stays in the delivery as an open question. When a P rule conflicts with a C rule or an L rule, the P rule wins. In a rewrite, the M rules in [meaning protection](meaning-protection.md) also apply, and they win over a P rule when the fix would need a guess.

Each rule below has the rule, why it matters, and examples; the checks for each rule are in the [review checklist](review-checklist.md). The examples are invented Spanish sentences from generic technical fields. "Weak" is text that breaks the rule; "precise" is text that keeps it. Where a rule names a Spanish word or form, the Spanish form is the subject of the rule; the explanations are in English.

---

## P1 One name for one thing

**Rule.** Each thing, role, state, and action of the subject field has one name, used the same way every time, in every document of a set. Do not vary a name for style. Do not use one name for two things. The names come from the glossary: the documents' own defined terms, product names, and interface labels, not an external word list. Defined terms, status words, parameter names, and requirement identifiers are never paraphrased. The gender and number forms of a term are the same name («la réplica», «las réplicas»; «el nodo primario», «los nodos primarios»).

**Why it matters.** A reader who sees two names assumes two things, and a reader who sees one name for two things merges them. In a requirement, either error changes what must be built or tested.

**A habit of Spanish prose.** School writing in Spanish teaches the writer not to repeat a word, so technical Spanish drifts through synonyms: «el servidor… el equipo… la máquina… dicho sistema». In technical text that variation is a defect: each new name is a second thing to the reader. Repeat the name, or use a pronoun or an omitted subject when it has one possible antecedent (P3); never a synonym.

**Two names for one thing.**

> Weak: La réplica consulta al nodo primario cada 5 s. Si el nodo secundario no recibe respuesta a tres consultas seguidas, el equipo de reserva pasa a ser el nodo primario.

> Precise: La réplica consulta al nodo primario cada 5 s. Si tres consultas seguidas quedan sin respuesta, la réplica pasa a ser el nodo primario.

«Réplica», «nodo secundario» and «equipo de reserva» are one machine. A reader of the weak text can look for three, and «equipo» also names a team in many documents.

**One name for two things.**

> Weak: La pasarela de API cierra la sesión tras 30 minutos sin peticiones. Cada sesión admite como máximo 100 peticiones simultáneas.

> Precise: La pasarela de API cierra la sesión de usuario tras 30 minutos sin peticiones. Cada conexión HTTP/2 admite como máximo 100 peticiones simultáneas.

The first «sesión» is a login session; the second is a connection. Each now has its own name, and both names go into the glossary.

**A paraphrased status word.**

> Weak: Cuando el pago está completado, el libro mayor lo registra.

> Precise: Cuando el pago está liquidado, el libro mayor lo registra.

The document set defines «liquidado» as a status. «Completado» is no status of the set, so the reader cannot tell which state is meant.

**Three limits of the glossary in a rewrite.**

- *A house-rule word in another sense.* When the original uses a word of the house rules in another sense (a status word as a plain verb, a name from the "do not use" list), do not replace it with a word of your choice: record a term question. A change of tense, mood, gender, or number that keeps the word is permitted.
- *Use against mention.* A record of what was said or named at an earlier date keeps the name of that date: a history row, a changelog entry, a quotation. The glossary applies to the statements that the document makes now.
- *What a mapping is.* A glossary row maps an old name to a new one only when it gives both names and its stated context applies to the sentence. A "do not use" entry with a condition applies only where the condition clearly holds; in every other case it is a term question (M6). The recommended columns of a glossary are Term, Definition, Do not use, and Context; `lint.py` reads the term column and the not-to-use column under English or Spanish names ("Term" or «Término», "Do not use" or «No usar», and the others that [`scripts/README.md`](../scripts/README.md#lintpy) lists).

> Original (changelog, 2025-03-02): Se añadió la orden `purge` al planificador de tareas.

> Weak rewrite (the glossary now says «ejecutor de tareas», not «planificador de tareas»): Se añadió la orden `purge` al ejecutor de tareas.

> Precise rewrite: The original stays as it is: the entry records the name of its date.

The checks for P1 are in the [review checklist](review-checklist.md#p1-one-name-for-one-thing).

---

## P2 Name the actor

**Rule.** The reader must know who or what does each action that matters: which party, which component, which process. Use a form that names the actor when the actor is known. A form that hides the actor is correct when the actor is unknown, is irrelevant, or is everyone. Never invent an actor to avoid such a form.

**Why it matters.** An obligation without an actor has nobody to fulfill it and nobody to audit. An invented actor assigns a duty or a capability that the system does not have.

**How Spanish hides the actor.** Each of these forms is correct Spanish; the finding is a known actor that the reader needs and does not get.

| Form | Example |
|---|---|
| Pasiva refleja | «Se validará la firma antes del envío.» |
| «Se» impersonal | «Se recomienda rotar la clave cada 90 días.» |
| Pasiva perifrástica without an agent | «La firma es validada antes del envío.» |
| Omitted subject with no single candidate | «Valida la firma y descarta el mensaje.» after a sentence that names two components |
| Infinitive outside a procedure | «Validar la firma antes de aceptar el mensaje.» in a specification |
| Nominalization | «La validación de la firma tiene lugar antes del envío.» |
| «Hay que» | «Hay que renovar el certificado antes del 1 de marzo.» |
| First person plural with no stated referent | «Validamos la firma de cada mensaje.»: the provider, the operations team, or the authors? |

The pasiva refleja is the most natural Spanish form when the actor is unknown, irrelevant, or everyone. The Guía panhispánica de lenguaje claro y accesible (RAE and ASALE, 2024, pp. 99 to 101) describes the passive with «ser» as correct but rigid, the pasiva refleja as the more common and natural form, and recommends an active sentence, not a pasiva refleja with «por» and an agent, when the agent must appear. In a procedure the reader is the actor, and the instruction form says so (L6); there «hay que» is an instruction with no actor and becomes the document's instruction form. A «nosotros» is correct when the document states who «nosotros» is, as the authors of a white paper.

**A known actor hidden by a «se» form.**

> Weak: Se valida el certificado del servidor antes de enviar la primera petición.

> Precise: El cliente valida el certificado del servidor antes de enviar la primera petición.

The writer knows that the client validates. In the weak text, the gateway, the client, or a proxy could do it.

**A correct «se» form.**

> Precise: Cada copia de seguridad se almacena cifrada con AES-256.

Which component encrypts the file does not matter to the reader of this sentence; the fact that matters is the state of the file.

**An actor hidden by a first person plural.**

> Weak (service specification): Conservamos los registros de acceso durante 90 días.

> Precise: El proveedor del servicio conserva los registros de acceso durante 90 días.

The writer knows that the obligation falls on the provider. «Conservamos» could be the provider, the operations team, or the authors of the document.

**An invented actor.**

> Original: Los tokens caducados se rechazan.

> Weak rewrite: El servidor de autorización rechaza los tokens caducados.

> Precise rewrite: Los tokens caducados se rechazan. (Pregunta abierta: ¿qué componente los rechaza, la pasarela de API o el servidor de autorización?)

The original does not say which component rejects. The weak rewrite chose one, and a tester will now test the wrong component.

The checks for P2 are in the [review checklist](review-checklist.md#p2-name-the-actor).

---

## P3 One referent

**Rule.** Each pronoun, possessive, demonstrative, relative, apposition, and omitted subject has exactly one possible antecedent. If there are two candidates, repeat the noun. Repeat it only in that case: a pronoun or an omitted subject with one clear antecedent is better than a repeated noun.

In a rewrite, decide between a P3 fix and an open question in three steps:

1. List the candidates for the pronoun or the omitted subject.
2. If the facts stated in the text permit only one candidate, repeat the noun: a P3 fix.
3. If the text permits two, and a reader would understand or act differently on each, keep the wording and record an open question (M5).

Never choose by what is more likely.

**Why it matters.** A pronoun with two candidates gives the sentence two readings, and the reader picks one without knowing that there was a choice.

**Sources of two readings in Spanish.**

- «Su», «sus», «suyo»: the owner can be any third person, singular or plural, a thing or a person, or «usted».
- The clitics «lo», «la», «le», «les», and «se» (also «se» for «le» in «se lo»), when two nouns that agree with the clitic precede it («le», «les», and «se» show number only, so two nouns of the same number are enough).
- The demonstratives «este», «ese», «aquel» and the neuter «esto», «eso», «ello», which can point to a noun, a clause, or a whole paragraph.
- «El mismo», «la misma», «dicho», «el citado» used as pronouns: they point back without saying how far. The Guía panhispánica (RAE and ASALE, 2024, p. 121) recommends reducing «el mismo», «aquel», and similar distant references because they create indeterminacy and ambiguity.
- Relatives («que», «el cual», «quien», «cuyo») after a noun with its own complement, as in «el puerto del servidor que está bloqueado».
- The omitted subject, when the content makes a noun of the sentence before other than its subject a plausible subject. A reader takes the subject of the sentence before by default, so the risk is a misreading that nobody notices.

**Agreement that selects one antecedent makes the pronoun exact.** In «La pasarela recibe el mensaje y lo reenvía a la cola de salida», «lo» can only be «el mensaje»: «la pasarela» and «la cola» are feminine. Repeating «el mensaje» adds words and no precision. With two candidates of the same gender and number, agreement selects nothing: repeat the noun.

**«Su» with three owners.**

> Weak: El balanceador reenvía la petición al servidor de aplicaciones y anota su tiempo de respuesta.

> Precise: El balanceador reenvía la petición al servidor de aplicaciones y anota el tiempo de respuesta del servidor.

«Su» can be the response time of the balancer, of the server, or of the request. (If the writer means the time of the whole request, write «el tiempo de respuesta de la petición».)

**An omitted subject that the content makes uncertain.**

> Weak: El controlador notifica el fallo al supervisor del clúster. Después reinicia el nodo.

> Precise: El controlador notifica el fallo al supervisor del clúster. Después, el supervisor reinicia el nodo.

A Spanish reader takes the subject of the sentence before, «el controlador», as the subject of «reinicia». The content makes «el supervisor» a candidate too: it is the component that receives the fault. If the writer means the supervisor, the weak text is misread, and nothing tells the reader. The precise text names the actor that the writer knows. In a rewrite, the original stays unless a source states the actor; where the content leaves both candidates open, it is an open question.

**«Esto» with no single referent.**

> Weak: El cliente de la base de datos reintenta la escritura tres veces y después notifica un error de tiempo de espera. Esto evita la pérdida de datos.

> Precise: El cliente de la base de datos reintenta la escritura tres veces y después notifica un error de tiempo de espera. Los reintentos evitan la pérdida de datos durante un corte breve de la red.

«Esto» can point to the retries, to the error report, or to both. (The scope «durante un corte breve de la red» comes from the writer; in a rewrite without it, it is an open question.)

**«La misma» with two candidates.**

> Weak: Retirar la tapa del módulo de alimentación y comprobar el estado de la misma.

> Precise: Retirar la tapa del módulo de alimentación y comprobar el estado de la tapa.

«La misma» can be «la tapa» or «la alimentación». «Su estado» would not help: «su» can also be the module.

**An apposition with two hosts.**

> Weak: Las alertas llegan al técnico de guardia del grupo de plataforma, responsable del procedimiento operativo.

> Precise: Las alertas llegan al técnico de guardia del grupo de plataforma. El grupo de plataforma es el responsable del procedimiento operativo.

The apposition can describe the technician or the group.

**An omitted subject that is correct.**

> Precise: El planificador se inicia automáticamente. Lee la configuración en `/etc/planificador.conf`.

The omitted subject of «lee» has one possible antecedent: «el planificador» is the only noun before it. Repeating «el planificador» adds words and no precision.

The checks for P3 are in the [review checklist](review-checklist.md#p3-one-referent).

---

## P4 Exact force

**Rule.** Each statement shows what kind it is: an obligation, a prohibition, a permission, a recommendation, a capability, a possibility, a fact, a plan, a schedule, an assumption, or a claim. Requirement keywords are used as the document defines them, each with its subject and its scope. «Puede» must not leave permission, capability, and possibility open; «no puede» must not leave prohibition and incapacity open; a future must not leave plan, mandate, and conjecture open. A plan, a target, or a condition that is still to be met is not written as a present fact. A schedule («vence el») is not an obligation. Implementation status (implemented, planned, tested) is stated with the document set's own status words.

In a specification, the present indicative states specified behavior («el servidor devuelve `404`»), and the document's status says whether that behavior is built. Outside a specification, the present indicative states what exists now.

**Why it matters.** Force decides what a reader must do, is permitted to do, or can rely on. A recommendation read as an obligation adds cost; an obligation read as a fact is never tested; a plan read as a fact is a false statement.

### The forms of each kind

This table is the reference for every file of the skill.

| Kind | Spanish forms | Notes |
|---|---|---|
| obligation | «debe», «deberá», «tiene que», «ha de», «es obligatorio», future of mandate («El proveedor entregará…»), imperative, infinitive of instruction | «hay que» states an obligation with no actor (P2). «deberá» and the future of mandate are the normal forms of contracts and tender documents: keep them as the document uses them (M4). «Debe» + infinitive is read as obligation in technical and normative text; where the context also allows a supposition («el enlace debe estar caído»), which reading holds is an open question. |
| prohibition | «no debe», «no deberá», «se prohíbe», «no se permite», «no está permitido» | «no puede» has two readings: prohibition and incapacity. |
| permission | «se permite», «está autorizado a», «tiene permiso para», «podrá» in normative text | «puede» has three readings: permission, capability, possibility. |
| recommendation | «debería», «se recomienda», «conviene», «es recomendable» | |
| capability | «es capaz de», «admite», «permite» | |
| possibility | «es posible que» + subjunctive, «puede ocurrir que», «podría» | |
| fact | present indicative, past tenses | |
| plan | «está previsto», «se prevé», «está planificado», future | The future has three readings: plan or prediction, mandate, conjecture («será un fallo de red»). |
| schedule | «vence el», «está programado para», «está previsto para el» | A schedule is not an obligation. |
| assumption | «se supone que», «partimos del supuesto de que» («este diseño parte del supuesto de que») | «Asumir» in the sense of «suponer» is not a form of this skill. In a rewrite, an original «se asume que» stays as it is (M6), and a rewrite never introduces it. |
| claim | stated with its source or status (P8) | |

**«Deber de» + infinitive** has two readings for Spanish readers: probability («debe de haber un fallo de red») and obligation. In new text, never use it for obligation. In a rewrite, it is an open question unless the context states which reading is meant. Do not report it as incorrect Spanish: the finding is its two readings.

**Requirement keywords.** The document's own convention decides. Three cases exist in Spanish documents:

1. The keywords of RFC 2119 and RFC 8174 kept in English uppercase (MUST, SHOULD, MAY).
2. Spanish forms that the document declares as keywords, for example «DEBE», «NO DEBE», «DEBERÍA», «NO DEBERÍA», «PUEDE», «OBLIGATORIO», «RECOMENDADO», «OPCIONAL».
3. No convention.

This skill imposes no translation of the RFC keywords, and no official Spanish version of them is known to it. In a document with a convention, use the keywords as it defines them; in a document without one, use the forms of the table.

**New text and rewrites.** In new text, choose a form with one reading. In a rewrite, a «puede», «no puede», «deber de», or future with two live readings stays as it is and becomes an open question (M5).

**A keyword with an unclear scope.**

> Weak (a document that declares Spanish keywords): El cliente NO DEBE reintentar la petición y cerrar la conexión.

> Precise (each action is forbidden): El cliente NO DEBE reintentar la petición ni cerrar la conexión.

> Precise (only the two actions together are forbidden): El cliente NO DEBE hacer ambas cosas: reintentar la petición y cerrar la conexión.

With «y», «NO DEBE» can forbid each action or only the combination of the two; Spanish joins two prohibitions with «ni». An affirmative «DEBE» with two coordinated infinitives governs both, and has one reading («El proxy DEBE validar el token y reenviar la petición», [L1](legibility-rules.md#l1-one-main-idea-in-each-sentence-with-everything-that-belongs-to-it)). Two verbs with different keywords go in two sentences (L1). In a rewrite, the weak sentence stays as it is and becomes an open question (M5).

**«Puede»: permission, capability, or possibility.**

> Weak: El servidor puede cerrar las conexiones inactivas tras 60 s.

> Precise (permission, in a document that declares «PUEDE» as a keyword): El servidor PUEDE cerrar una conexión que lleve 60 s o más sin tráfico.

> Precise (capability): El servidor es capaz de cerrar una conexión que lleve 60 s o más sin tráfico.

> Precise (possibility, in a document without a keyword convention): Es posible que el servidor cierre una conexión que lleve 60 s o más sin tráfico.

The first reading gives the server implementers a choice. The second states a function of the product. The third tells client implementers what can happen. The weak sentence leaves all three open. (In the three precise versions, «60 s o más» settles the bound of «tras 60 s»; that value comes from the writer.)

**«No puede»: prohibition or incapacity.**

> Weak: El operador no puede reiniciar el nodo durante la ventana de mantenimiento.

> Precise (prohibition): El operador no debe reiniciar el nodo durante la ventana de mantenimiento.

> Precise (incapacity): Durante la ventana de mantenimiento, la consola no permite reiniciar el nodo.

(The console as the cause of the incapacity comes from the writer.)

**A future with two readings.**

> Weak (specification): El sistema conservará los registros durante un año.

> Precise (mandate, in a document that declares Spanish keywords): El sistema DEBE conservar los registros durante un año.

> Precise (plan): Está previsto que la versión 3.2 conserve los registros durante un año.

The weak sentence can be a requirement on the system or an announcement of a future version. The third reading of the future, conjecture («será un fallo de red» for "it is probably a network fault"), has no place in technical text: state the status instead (P8).

**«Deber de» in a rewrite.**

> Original (incident report): El nodo debe de reiniciarse después de cada actualización.

> Precise rewrite: The original stays as it is, with an open question: «¿“Debe de reiniciarse” indica que el nodo probablemente se reinicia después de cada actualización, o que es obligatorio reiniciarlo?»

**A plan written as a fact.**

> Weak: La API admite el flujo de autorización de dispositivos de OAuth 2.0.

> Precise: Está previsto que la versión 3.2 de la API admita el flujo de autorización de dispositivos de OAuth 2.0.

**A condition that is still to be met, written as a fact.**

> Weak: Fin de la fase 2: los clientes piloto usan la versión 2. El informe de auditoría está publicado.

> Precise: La fase 2 termina cuando se cumplan dos condiciones: que los clientes piloto usen la versión 2 y que el informe de auditoría esté publicado. Todavía no se cumple ninguna de las dos.

In the weak text, each sentence reads as a fact about the present. In the precise text, the subjunctive after «cuando» places the end of the phase in the future, and the last sentence states that no condition is met yet.

**A schedule written as an obligation.**

> Original: El plazo de renovación del certificado TLS vence el 1 de marzo de 2027.

> Weak rewrite: El certificado TLS debe renovarse antes del 1 de marzo de 2027.

> Precise rewrite: The original stays as it is.

«Vence» states a date in a schedule. «Debe» creates an obligation that the original does not state, and «antes del» moves the date by one day.

**Status written in plain words instead of status words.**

> Weak: La conmutación automática por error funciona.

> Precise: Conmutación automática por error: implementada; probada en preproducción el 8 de octubre de 2026; no desplegada en producción.

The weak text can mean any of the three statuses. The precise text uses the set's own status words.

In a rewrite, each fact that these examples add (a status, a date, a version, «todavía no se cumple ninguna de las dos») is content that the original does not state. Without an owner's fact, the original text stays and the gap is an open question (M5); with one, the fact is a correction: the original text still stays, and the delivery lists the correction for the owner with the wording ready to apply ([the owner's facts](meaning-protection.md#the-owners-facts)).

**Lowercase force words and the future.** In a document that declares requirement keywords, lowercase «debe», «debería», and «puede» are suspect: decide which force is meant, and use the keyword or a statement of the kind that is meant. The future has fixed roles:

- In a specification that declares keywords, the future never states an obligation. In a specification without keywords that writes its requirements in the future, the future of mandate is the document's form of obligation: keep it, and say so in the house rules.
- For a fixed date, the present or the future is exact («El certificado caduca el 1 de marzo de 2027»).
- A plan takes the status words of the set («está previsto», «está programado», «se prevé»).
- In other prose, the future states a decided future event or the certain result of a stated condition («Si el disco se llena, la escritura fallará»).

**Contracts, tender documents, standards, and binding policies.** In these documents, keep «deberá», «podrá», the future of mandate, the impersonal imperative («notifíquese»), and the future subjunctive («si el adjudicatario incumpliere…») exactly as the document uses them. Never replace one with another unless the house rules direct it (M4). The Guía panhispánica (RAE and ASALE, 2024, p. 38) recommends replacing the future subjunctive, the impersonal imperative, and the future of obligation with current forms in legal text; adopting that advice is a decision for the owner's house rules, never a change that a rewrite makes on its own.

The checks for P4 are in the [review checklist](review-checklist.md#p4-exact-force).

---

## P5 Exact quantity and logic

**Rule.** Values have units. Bounds say which side is included («como mínimo», «más de», «hasta 100, incluido»). Time limits say when they start, when they end, and which days count. The scope of «solo», «todos», «cada», «cualquier», «no», «y», and «o» has one reading. Each condition («si», «cuando», «siempre que», «salvo que», «a menos que», «en caso de que») and each exception is attached to the statement it governs. No vague quantifier or degree word where a value exists («varios», «algunos», «pronto», «adecuado», «grande», «según corresponda»). When the value is not known, say so or ask; never invent one.

**Why it matters.** Quantities and logical words decide what passes a test. Two engineers who read «entre 1024 y 2048» differently build two different systems, and both pass their own tests.

**Bounds and time limits in Spanish.**

| Words | What to check |
|---|---|
| «hasta» | With a date or a time, whether the end is included («hasta el viernes»); in some American varieties «hasta» with a time can also mark when an event starts («abrimos hasta las 10» for "we do not open before 10"), so for readers in several countries, do not use «hasta» alone for a time limit. With a quantity, «hasta N» is usually read as including N; write «N como máximo» where a test depends on the bound. |
| «desde», «a partir de» | Whether the starting point is included. «Desde el 1 de marzo, incluido» leaves no doubt. |
| «entre … y» | Whether both ends are included. Write «del 1024 al 2048, ambos incluidos», or «más de 1024 y menos de 2048». |
| «antes de», «antes del» | The date named is excluded: «antes del 1 de marzo» ends on the last day of February. |
| «como máximo», «no más de», «como mínimo», «al menos» | The bound is included. |
| «más de», «menos de» | The bound is excluded. |
| «en 5 días», «dentro de 5 días», «en el plazo de 5 días» | «En 5 días» can be a duration or a deadline. «Dentro de 5 días» usually names a point 5 days from now. «En el plazo de 5 días» is a deadline that needs its starting event. |
| «días hábiles», «días naturales» | «Días» alone leaves open which days count. |

**A value without a unit.**

> Weak: Ajustar el tiempo de espera de lectura a 30.

> Precise: Ajustar el tiempo de espera de lectura a 30 s.

**A bound that does not say which side is included.**

> Weak: El servicio acepta cuerpos de petición de hasta 1 MB.

> Precise: El servicio acepta cuerpos de petición de 1 MiB (1 048 576 bytes) como máximo.

«MB» can mean 10^6 or 2^20 bytes, and «hasta» leaves the reader to assume that 1 MB itself is accepted, where a test depends on that bound.

> Weak: Usar un puerto entre 1024 y 2048.

> Precise: Usar un puerto del 1024 al 2048, ambos incluidos.

**A time limit without its start or its kind of day.**

> Weak: El proveedor corrige las incidencias críticas en 5 días.

> Precise: El proveedor corrige cada incidencia crítica en el plazo de 5 días hábiles, contados desde la notificación de la incidencia.

**The scope of «solo».** «Solo» restricts the words that it focuses, and its position changes what it restricts. «Solo los administradores pueden borrar registros archivados» restricts who can act. «Los administradores solo pueden borrar registros archivados» restricts what the administrators can do. The two sentences state different things, and a rewrite never moves «solo» from one place to the other ([M3](meaning-protection.md#what-a-spanish-rewrite-adds-or-changes-without-noticing)). The second placement still has two readings:

> Weak: Los administradores solo pueden borrar registros archivados.

> Precise (one reading): Los administradores pueden borrar registros archivados y ningún otro registro.

> Precise (the other reading): Con los registros archivados, los administradores no pueden hacer otra operación que borrarlos.

The force of «pueden» is a question of its own (P4).

«Solo» can also be an adjective that means "by itself": «el proceso se ejecuta solo cuando el disco está lleno» can mean that it runs only in that case, or that it runs without an operator when the disk is full. Write «únicamente» or «de forma automática», whichever is meant.

**The scope of «no» with «todos».**

> Weak: Todas las peticiones no se registran.

> Precise (one reading): No todas las peticiones se registran: las peticiones a `/health` no se registran.

> Precise (the other reading): No se registra ninguna petición.

(`/health` comes from the writer.)

The double negation of «No se registra ninguna petición» is normal Spanish with one reading: no request is logged. It is never "corrected", and the two negations never cancel each other.

**Inclusive or exclusive «o».**

> Weak: Los usuarios se autentican con una contraseña o con una llave de seguridad.

> Precise: Los usuarios se autentican con una contraseña, con una llave de seguridad o con las dos.

> Precise (the other reading): Los usuarios se autentican con una sola de estas credenciales: una contraseña o una llave de seguridad.

«Y/o» states the inclusive reading and has one meaning, but many Spanish readers see it as a calque; in new text, write «A, B o ambos». In a rewrite, «y/o» stays. «U» before a word that starts with the sound /o/ is the same word as «o».

**A condition that floats between two statements.**

> Weak: Reintentar la transferencia salvo que el error sea `403` y avisar al operador.

> Precise: Si el error es `403`, no reintentar la transferencia. Avisar al operador de cada error, sea `403` o no.

The weak sentence does not say whether the operator is notified on a `403` error. The precise text shows one reading; if the writer does not know which reading is meant, it is an open question.

**A vague quantity where a value exists.**

> Weak: La caché guarda un gran número de entradas y descarta las antiguas poco después de llenarse.

> Precise: La caché guarda como máximo 10 000 entradas. Cuando está llena, descarta la entrada que lleva más tiempo sin usarse antes de añadir una nueva.

If the writer does not have the value, the precise text keeps the vague word and records an open question; it does not invent «10 000», nor the eviction policy: «las antiguas» can be the entries added first or the entries unused for the longest time, which are two policies.

**«Si» and «si y solo si».**

> Weak: El trabajo se ejecuta si la cola no está vacía.

> Precise: El trabajo se ejecuta si y solo si la cola no está vacía.

The weak sentence does not say whether the job can also run when the queue is empty.

**Large numbers and the decimal sign.** «Un billón» is 10^12 (in the Spanish of the United States the academic dictionary also records 10^9: see [Spanish conventions](spanish-conventions.md#2-numbers-and-units)). The English "billion" (10^9) is «mil millones»; never translate one by the other, and when a text translated from English says «billón», check which value is meant (an open question when no source states it). A document set uses one decimal sign and one digit grouping, set by its house rules ([Spanish conventions](spanish-conventions.md)). In a rewrite, a number is protected content: a change of decimal sign or digit grouping is authorized only by the house rules, through the `--expected` file or the script option, never in silence (M1).

The checks for P5 are in the [review checklist](review-checklist.md#p5-exact-quantity-and-logic).

---

## P6 The exact word

**Rule.** Choose the word with the right meaning, and only that meaning, in this context. Do not replace a precise word with an easier near-synonym (see the [trap list](near-synonym-traps.md)). Avoid a word that has two live senses in the same document. Use no idiom («modismo»), metaphor, colloquial word, or slang where a plain statement exists, and no intensifier or hedge that carries no information. In new text, use no regional word where a word that all readers know is exact; in a rewrite, a regional word stays, and a change is a term question (L7, M6). Do not use a false friend of English in its English sense («eventualmente» for "finally", «actualmente» for "actually"); the [Spanish conventions](spanish-conventions.md) list the false friends and anglicisms, and the trap list the Spanish pairs that look interchangeable. Expand an abbreviation at its first use when it is specific to the project or the field, or when it has two meanings. Do not expand a standard identifier that the reader of this text type knows (HTTP, TLS, JSON, API, URL, UTC, SQL). An abbreviation that is a glossary name keeps its glossary form. In a rewrite, an expansion comes from the original, the glossary, or the owner; an unknown abbreviation with no expansion becomes a term question (M3).

**Why it matters.** An easier word often means something weaker, stronger, or different. A metaphor, an idiom, or a regional word gives a reader from another country, a reader with Spanish as a second language, and a translation engine a literal meaning that the writer did not intend.

**An easier near-synonym.**

> Original: La firma cubre la cabecera y la carga útil.

> Weak rewrite: La firma incluye la cabecera y la carga útil.

A signature is computed over bytes; it does not contain them. The rewrite changes what is signed.

> Original: El auditor verifica la firma de cada lote.

> Weak rewrite: El auditor revisa la firma de cada lote.

«Verificar» a signature is a check with a pass or fail result; «revisar» is to look it over. A word list that maps «verificar» and «revisar» to one preferred verb makes this error by design.

**A word with two live senses.**

> Weak: El equipo de guardia apaga el equipo antes de sustituir el disco.

> Precise: El equipo de guardia apaga el servidor de almacenamiento antes de sustituir el disco.

«Equipo» now has one sense in the sentence: the team, which is its glossary name. The machine has its own name.

**An idiom and a colloquial phrase.**

> Weak: La migración del esquema es un hueso duro de roer, así que le meteremos mano cuando pase la congelación.

> Precise: La migración del esquema modifica 40 tablas y requiere 6 horas de parada, por lo que está previsto iniciarla cuando termine la congelación de cambios, el 10 de enero de 2027.

(The values come from the migration plan. If the writer does not have them, they are open questions.)

**A hedge and an intensifier.**

> Weak: El parche prácticamente soluciona la fuga y mejora notablemente la estabilidad.

> Precise: El parche corrige la fuga de memoria en los 14 casos que se reprodujeron en el laboratorio. Los informes de fallo pasaron de 31 por semana antes del parche a 4 por semana después.

«Prácticamente» hides the cases that the patch does not fix. «Notablemente» has no number behind it.

**A false friend.**

> Weak: El proceso eventualmente libera la memoria.

> Precise (the writer meant "in the end"): El proceso libera la memoria al terminar cada lote.

In Spanish, «eventualmente» means "possibly, depending on circumstances"; a reader who knows the English word reads "in the end". The weak sentence gives two readers two meanings. (The time «al terminar cada lote» comes from the writer; in a rewrite without it, it is an open question.)

**An abbreviation without its expansion.**

> Weak: Ajustar la MTU a 9000 en las dos interfaces.

> Precise (in a guide for application developers): Ajustar la unidad máxima de transmisión (MTU) a 9000 bytes en las dos interfaces.

For network engineers, «MTU» is a standard identifier and needs no expansion; «9000 bytes» still needs its unit. An English acronym keeps its letters and takes the gender of its Spanish head noun («la MTU», for «la unidad»).

The checks for P6 are in the [review checklist](review-checklist.md#p6-the-exact-word).

---

## P7 Complete statements

**Rule.** Prose is written in full sentences, with their articles and their verbs. No telegraphic style in prose. A table cell, a list item, or a user-interface label can be a fragment when it has one reading. A comparison names both sides. A list item is parallel to the others.

P7 is about telegraphic prose whose missing words leave the force, the tense, or the actor open. In Spanish, the usual causes are a dropped article («Reiniciar servicio»), a dropped verb («Configuración recargada con SIGHUP»), and a participle without its auxiliary, which leaves open whether a thing is done, must be done, or is planned («Copia de seguridad cifrada»). A labeled fragment («Criterio de salida: el informe de auditoría está publicado», «Estado: implementado»), a button label in the infinitive («Guardar»), and a short verbless line used for emphasis in an argued text are complete statements when they have one reading.

**Why it matters.** A dropped article or verb leaves the reader to rebuild the sentence, and a reader with Spanish as a second language can rebuild it wrong. A comparison with one side gives a number with no meaning.

**Telegraphic prose.**

> Weak: Configuración recargada con SIGHUP, sin necesidad de reinicio.

> Precise: El servicio recarga la configuración al recibir `SIGHUP`, por lo que no es necesario reiniciarlo.

**A participle that leaves the status open.**

> Weak (a list of milestones): Copia de seguridad cifrada.

> Precise: Copia de seguridad cifrada: implementada desde la versión 2.1.

The weak line can state a fact (the backup is encrypted), a requirement (it must be), or a plan (it will be). (The status and the version come from the owner; without them, the line stays and becomes an open question.)

**A fragment that is correct.**

| Función | Estado |
|---|---|
| Réplicas de lectura | No admitidas |

The cell has one reading. A sentence («Esta versión no admite réplicas de lectura.») adds words and no precision.

**A comparison with one side.**

> Weak: El nuevo índice tiene una latencia un 40 % menor.

> Precise: Con el nuevo índice, la mediana de latencia de las consultas es un 40 % menor que con el índice anterior (prueba de rendimiento del 2 de septiembre de 2026).

The weak text names neither the measure (the median, a percentile) nor the second term. «Más rápido», «superior», «mayor», and «mejor» without their second term have the same defect, and a speed and a latency are not the same figure: 40 % more speed is about 29 % less time.

**List items that are not parallel.**

> Weak: El agente puede: recopilar métricas; reenvío de registros; y reinicia los servicios que fallan.

> Precise (the writer states capabilities): El agente es capaz de recopilar métricas, reenviar registros y reiniciar los servicios que fallan.

The weak list mixes an infinitive, a noun, and a finite verb. The precise text gives the three items one form, and states the capability that the writer means instead of «puede», which has three readings (P4).

The checks for P7 are in the [review checklist](review-checklist.md#p7-complete-statements).

---

## P8 State what is known

**Rule.** Keep fact, requirement, assumption, and opinion apart. A figure of performance, capacity, reliability, cost, or market size has its source or its status (measured, estimated, target). A constant, a port, a status code, a limit, or a timeout that the text defines is a definition and needs no source. A claim that the text cannot support is marked as a claim or removed. P8 is the rule where precision matters most in white papers and plans.

**Why it matters.** A reader acts on a fact, plans around an estimate, and weighs an opinion. When the three look the same, the reader treats each one as a fact.

**A number with no source.**

> Weak: El sistema procesa 10 000 peticiones por segundo.

> Precise (measured): En una prueba de carga del 11 de agosto de 2026 (4 nodos, cargas útiles de 1 KiB), el sistema procesó 10 000 peticiones por segundo con un percentil 99 de latencia de 80 ms.

> Precise (target): El objetivo de diseño es de 10 000 peticiones por segundo con 4 nodos. Todavía no se ha medido.

**A claim that the text cannot support.**

> Weak: El protocolo elimina el fraude.

> Precise: El protocolo permite que cualquier verificador detecte un recibo falsificado. No impide el fraude de una parte que tenga una clave de firma válida.

**An assumption written as a fact.**

> Weak: Los relojes de los clientes están sincronizados.

> Precise: Este diseño parte del supuesto de que el reloj de cada cliente difiere de UTC en 2 s como máximo. Si el reloj de un cliente difiere de UTC en más de 2 s, la validación del token falla.

**An opinion written as a fact.**

> Weak: Una cola de mensajes es el diseño adecuado para esta carga.

> Precise: Este documento recomienda una cola de mensajes para esta carga, porque los productores y los consumidores trabajan a ritmos distintos y cada consumidor queda desconectado una hora como máximo en cada ventana de mantenimiento.

**An unconfirmed claim in the conditional.** Spanish can mark a claim as unconfirmed with the conditional («condicional de rumor»). Many readers, and translation engines, read it as a hypothesis or a condition.

> Weak (incident report): La caída se habría debido a un certificado caducado.

> Precise: Hipótesis sin confirmar sobre la causa de la caída: un certificado caducado.

In a rewrite, the status stays: «se habría debido» never becomes «se debió» (M4).

In a rewrite, each fact that these examples add (a test date, a load, a limit, a reason) is content that the original does not state. Without an owner's fact, the original text stays and the gap is an open question (M5); with one, the fact is a correction: the original text still stays, and the delivery lists the correction for the owner with the wording ready to apply ([the owner's facts](meaning-protection.md#the-owners-facts)).

The checks for P8 are in the [review checklist](review-checklist.md#p8-state-what-is-known).
