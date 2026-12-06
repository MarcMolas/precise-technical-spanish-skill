# Review checklist

The review pass for text written, rewritten, or reviewed with Precise Technical Spanish, and the only place where the checks of the rules are listed. Run it in order before every delivery. The rules are in [precision rules](precision-rules.md), [coherence rules](coherence-rules.md), [legibility rules](legibility-rules.md), and [meaning protection](meaning-protection.md), and the house-rule settings in [Spanish conventions](spanish-conventions.md); each rule there points to its part of this list. The sections follow the order of the work: setup, coherence (the discourse pass), precision and legibility (the sentence pass), meaning protection, the cold-read check, diagnostics, and delivery.

A checked box means that the item was checked, not that the text has no problem: each problem that the pass finds becomes a finding or an open question. Each line states a result to verify. A line never requires a change that its rule makes conditional: where a rule asks for judgment, the line asks whether the place was read and decided. The Spanish words in a line are examples of what to look for, not a closed list. A line marked "by reading" has no script behind it.

---

## 1. Setup

- [ ] The text type of each document, or of each part of a mixed document (a «pliego de prescripciones técnicas» with a justification section, a «memoria técnica» with a roadmap table), is known ([text types](text-types.md))
- [ ] The reader is known: field, role, whether Spanish is their second language, and the countries where they read
- [ ] The prerequisites are stated by the owner, or assumed and stated as assumed
- [ ] For a rewrite: the depth is known (edit, restructure, or cold-reader rewrite), chosen by the owner or set to edit with a note that the owner did not choose; for a cold-reader rewrite, the owner approved the outline before the sections changed
- [ ] The glossary is at hand, or its absence is stated and the names used are listed as candidates
- [ ] The house rules are at hand: style guide, status words, fixed sentences, instruction form, variant of Spanish, decimal sign and digit grouping, date format, safety label scheme, inclusive-language directive ([Spanish conventions](spanish-conventions.md#1-the-settings-and-their-defaults)). For new text, each setting that the owner leaves open takes the default of this skill, and the conventions line names it; for a rewrite, each setting that the house rules leave open stays as the original has it
- [ ] The keyword convention of each document is known: English RFC 2119 and RFC 8174 keywords in English uppercase, Spanish keywords that the document declares, or none; for declared Spanish keywords, the list is ready for `integrity.py --keywords`
- [ ] For new text: each fact that the text cannot be written without was asked for before drafting, or is an open question
- [ ] For a rewrite: the whole original was read before the first block changed, and the protected content is listed
- [ ] For a rewrite: it is known whether a change of meaning has a cost: normative, contractual, safety, or regulatory text, a tender document, or claims made to investors, customers, or a contracting authority (M7)
- [ ] The facts file (the owner's recorded facts and answers) and the `--expected` file of authorized differences are at hand, or their absence is stated; where the owner gives access to primary sources (decision records, cited specifications, code, changelog, version history), the access is known

## 2. Coherence

### Discourse pass

- [ ] The point of each section and each paragraph was written in one line; each block whose point could not be stated in one line is a C3 finding
- [ ] The order of the points was read for things used before they are introduced, dependences on later text, and interleaved threads

### C1 Announce, then explain

- [ ] Each document, section, and paragraph opens with its subject and its point, or, where the depth does not permit an opening, a finding proposes one
- [ ] Each table and each long list whose heading and header row do not already say what its rows or items are has a lead-in that says it, or a finding proposes one; no lead-in repeats the column headers
- [ ] Each opening promises only what its block delivers

### C2 Introduce before use

- [ ] Each term, actor, abbreviation, component, and concept is introduced at or before its first use, or is a stated prerequisite, or is a finding
- [ ] Each forward reference is marked as one («la sección 6 describe …»), and the reader can go on without following it
- [ ] No sentence depends on something that the text says only later, or a finding records it

### C3 One thread, in an order the reader can follow

- [ ] Each paragraph has one topic, and its sentences follow one order principle that fits the content
- [ ] No two threads are interleaved, or a finding proposes an order
- [ ] The sections follow the order that a new reader needs, or a finding proposes one (sections move only in a cold-reader rewrite)
- [ ] No order that carries meaning (steps, precedence, chronology, numbered requirements) was changed

### C4 From the known to the new

- [ ] Each sentence that opens with something the reader does not yet know (often a long subject full of new information) was read; it starts from the known where a change inside the sentence permits, for example with the subject after its verb, or it is a finding
- [ ] After each change of word order, the next sentence was read again when it omits its subject: the reader still takes the same noun as its subject (C5, P3)

### C5 Link each sentence to what came before

- [ ] Each sentence has a visible link to the one before it: a repeated key term, a pronoun with one referent, an omitted subject with one candidate, or a connecting word that states a true relation
- [ ] Each omitted subject used as a link takes the subject of the sentence before, and no other noun of that sentence is a plausible subject (agreement in number can rule one out); where the content makes another noun a candidate and a reader would act differently on each, new text writes the noun, and a rewrite keeps the wording and records an open question (M5). By reading: no script detects an omitted subject
- [ ] Each sentence with no link was linked, moved within what the depth permits, given its own paragraph, or recorded; none was deleted
- [ ] A subject written out for C5 at edit depth is one that the original gives one reading; otherwise it is an open question

### C6 Frame lists, sequences, and dense items

- [ ] Each enumeration is announced with its count or its organizing idea («tres condiciones», «en este orden»), its items are parallel, and it is closed before a new thread starts, or a finding proposes the frame
- [ ] Each count in a frame passes the test of C6: the original states the count, or each counted item is one thing of the class that the frame names and the grouping is not an open question; otherwise the frame has no count
- [ ] Each item of a new vertical list has its own subject where the running text had an omitted one, taken from the same sentence
- [ ] Each long table cell or list item was read; at edit depth its chain became sentences in the same cell, or a finding records it
- [ ] At restructure depth and above, each cell or item with more than one statement went through cell mode, unless it is a data cell or a cell whose exact text other documents cite: one statement in each sentence with its subject, the cell still one cell on one line, the fixed order of its kind, and each order that carries meaning kept
- [ ] Each subject repeated after a split is the original's own noun from the same cell, never a synonym
- [ ] Each list of parallel noun phrases under one lead stayed a list
- [ ] Each label made from a statement's own verb («Especificado:») governs exactly what the verb governed, and each label keeps the original's word («Motivo:» does not become «Causa:»)
- [ ] Each gloss inside a cell is at the term's first use in the cell, short, in the words of its source, and brings in no term that is not defined; each longer gloss is a proposed glossary entry instead
- [ ] No cell was left unchanged because one boundary of a lead's scope has two readings: that group stays as worded with an open question, and the rest of the cell is segmented

## 3. Precision

### P1 One name for one thing

- [ ] The names of parties, components, states, and actions were listed; each thing has one name, the glossary name, used the same way everywhere
- [ ] No thing is renamed for style along a paragraph («el servidor… el equipo… la máquina… dicho sistema»); a repeated name, or a pronoun or an omitted subject with one antecedent, replaces each such synonym
- [ ] Each name that is not in the glossary is a new term (added as a candidate) or a variant (replaced by the glossary name; in a rewrite, only as M6 permits)
- [ ] Each pair of names with the same head noun («clave de firma» and «clave de firmado», «registro de auditoría» and «traza de auditoría») was read: it is one thing, or each name has a definition
- [ ] No name is used for two things («sesión» for a login session and for a connection; «equipo» for a team and for a machine)
- [ ] Defined terms, status words, parameter names, and identifiers are not paraphrased and have the same spelling, accents, and capitalization every time; a change of gender or number of a term is the same name
- [ ] No name from the glossary's "do not use" column appears in new text
- [ ] In a rewrite, each word of the house rules that the original uses in another sense was kept and recorded as a term question
- [ ] Each record of an earlier date (a history row, a changelog entry, a quotation) keeps the names of its date
- [ ] Each rename under the glossary rests on a row that gives both names and whose context applies to the sentence; each other case is a term question

### P2 Name the actor

- [ ] Each form that hides the actor in a statement whose actor matters, starting with requirement text, was read: pasiva refleja («se validará la firma»), impersonal «se» («se recomienda»), pasiva perifrástica without an agent, an omitted subject with no single candidate, an infinitive outside a procedure, a nominalization («la validación de la firma»), «hay que», and a «nosotros» with no stated referent; where the actor is known, the sentence names it
- [ ] Each such form whose actor is unknown is an open question in requirement text, and stays in a description where the actor is unknown, irrelevant, or everyone
- [ ] Each «nosotros» refers to a party that the document names, such as the authors of a white paper
- [ ] Each named agent of a pasiva refleja («se valida por el cliente») became an active sentence where the agent must appear
- [ ] In a procedure, each «hay que» was read as an instruction with no actor; in new text it takes the document's instruction form (L6)
- [ ] No actor was invented to avoid one of these forms

### P3 One referent

- [ ] For each pronoun, possessive, clitic, and demonstrative, the nouns of the same and the previous sentence that agree with it in gender and number were listed, and there is exactly one candidate
- [ ] Each «su», «sus», and «suyo» has one possible owner among the third persons of the sentence and «usted»
- [ ] Each «lo», «la», «le», «les», and «se» (also «se» for «le» in «se lo») after two nouns that agree with it has one referent («le», «les», and «se» show number only)
- [ ] Each «este», «ese», «aquel», «esto», «eso», and «ello» points to one noun, one clause, or one paragraph, and the reader can tell which
- [ ] Each «el mismo», «la misma», «dicho», and «el citado» used as a pronoun points to one noun; where it has two candidates, the noun is repeated (a «su» there can have the same defect)
- [ ] Each relative («que», «el cual», «quien», «cuyo») after a noun with its own complement («el puerto del servidor que está bloqueado») has one antecedent
- [ ] Each omitted subject points to one noun: the reader takes the subject of the sentence before by default, and the content makes no other noun of that sentence a plausible subject. By reading: no script detects an omitted subject
- [ ] Each apposition describes one noun
- [ ] No noun was repeated where agreement already selects one antecedent
- [ ] In a rewrite, each pronoun or omitted subject with two candidates was decided in three steps: the candidates listed; one candidate permitted by the facts of the text gives a repeated noun; two candidates on which a reader would act differently give an unchanged wording and an open question (M5); none was chosen by likelihood

### P4 Exact force

- [ ] Each statement shows its kind: obligation, prohibition, permission, recommendation, capability, possibility, fact, plan, schedule, assumption, or claim, in one of the forms of the [table of force](precision-rules.md#the-forms-of-each-kind)
- [ ] Each requirement keyword has a subject and an object, and its scope over «y» and «o» has one reading
- [ ] The keywords follow the document's convention: English RFC keywords in English uppercase, Spanish keywords as the document declares them, and no keyword that the convention does not define («NUNCA DEBE»); no keyword was translated from one convention to the other
- [ ] In a document that declares keywords, each lowercase «debe», «debería», «deberá», and «puede» was read, and the force that it means is stated with the keyword or with a statement of that kind
- [ ] Each «puede» states one of permission, capability, and possibility, and the text shows which; in new text, the form chosen has one reading («se permite», «es capaz de», «es posible que» + subjunctive)
- [ ] Each «no puede» states a prohibition or an incapacity, and the text shows which
- [ ] Each «deber de» + infinitive was read: new text never uses it for an obligation; in a rewrite it is an open question unless the context states the reading. It is not reported as incorrect Spanish
- [ ] Each «debe» + infinitive was read as obligation in technical and normative text; where the context also allows a supposition («el enlace debe estar caído»), it is an open question in a rewrite
- [ ] Each future states one of plan or prediction, mandate, and conjecture; in a specification that declares keywords, no future states an obligation; no future states a conjecture in technical text; in other prose, each future states a decided event, a fixed date, or the certain result of a stated condition
- [ ] In a contract, a tender document, a standard, or a binding policy, «debe», «deberá», «tiene que», «podrá», the future of mandate, the impersonal imperative («notifíquese»), and the future subjunctive are as the document uses them
- [ ] Each statement in the present indicative is true now, or is specified behavior in a specification
- [ ] No plan, target, or condition that is still to be met is written as a present fact; no schedule («vence el», «está programado para») is written as an obligation
- [ ] Each status uses a status word of the set, not a plain verb («funciona»)
- [ ] In a rewrite, each «puede», «no puede», «deber de», or future with two live readings stayed as it is and is an open question (M5)

### P5 Exact quantity and logic

- [ ] Each number has a unit, and each unit is unambiguous (MB or MiB, s or ms)
- [ ] Each bound says whether it is included: «hasta» with a date or a time, «desde», «a partir de», and «entre … y» were each read, and each «hasta N» with a quantity that a test depends on; «como máximo», «como mínimo», «al menos», and «no más de» include the bound, «más de» and «menos de» exclude it, and «antes del» excludes the date named
- [ ] No «hasta» alone states a time limit for readers in several countries
- [ ] Each time limit says when it starts and which days count («días hábiles», «días naturales»); each «en 5 días» and «dentro de 5 días» was read for whether it is a duration, a point, or a deadline
- [ ] What each «solo», «todos», «cada», «cualquier», «no», «y», and «o» governs has one reading; each «solo» is the adverb "only" or the adjective "alone", and the text shows which
- [ ] Each «todos … no» has one reading («no todas las peticiones» or «ninguna petición»)
- [ ] No double negation («no se registra ninguna petición») was "corrected": it has one reading
- [ ] Each «o» whose reading matters shows whether it is inclusive or exclusive; new text writes «A, B o ambos» instead of «y/o», and a rewrite keeps «y/o»
- [ ] Each condition («si», «cuando», «siempre que», «salvo que», «a menos que», «en caso de que») and each exception is attached to one statement, and the reader can tell which
- [ ] Each «si» that is meant as a necessary condition says «si y solo si» or «solo si»
- [ ] Each vague quantifier or degree word («varios», «algunos», «pronto», «adecuado», «grande», «suficiente», «según corresponda», «según sea necesario», «a la mayor brevedad», «etc.») was read: where a value exists, the value is used; where no value is known, it is an open question
- [ ] Each «billón» means 10^12; in a text translated from English or written in the United States, a «billón» whose value no source states is an open question
- [ ] The document uses one decimal sign and one digit grouping; each number such as «1.500» whose format has two readings was read (P5, and M1 in a rewrite)

### P6 The exact word

- [ ] Each word that replaced an earlier word was looked up in the [trap list](near-synonym-traps.md)
- [ ] No key word has two live senses in the document («equipo», «sesión», «controlar», «registrar», «ignorar» (not know, or disregard), «evidencia» (certainty, or proof))
- [ ] No idiom, metaphor, colloquial word, or slang («un hueso duro de roer», «meterle mano», «se tuerce», «tirar para atrás», «levantar» for starting servers); regional words are checked under L7
- [ ] No intensifier or booster («muy», «realmente», «extremadamente», «sumamente», «totalmente»; «claramente» and «obviamente» when they only assert certainty; «altamente» outside a set term such as «altamente disponible»), and no «notablemente», «significativamente», or «considerablemente» without a number
- [ ] No empty hedge («básicamente», «esencialmente», «prácticamente», «relativamente», «bastante», «en cierto modo», «más o menos», «parece que»); a hedge that states a real limit stays
- [ ] No false friend of English in its English sense («eventualmente» for "finally", «actualmente» for "actually", «soportar» for "support", «asumir» or «se asume que» for "assume" (in a rewrite, an original one stays; a rewrite never adds one), «consistente» for "consistent", «remover» for "remove"); in a rewrite, each one is a finding or an open question, never a silent swap ([Spanish conventions](spanish-conventions.md#5-anglicisms-false-friends-and-words-the-authorities-advise-against))
- [ ] Each abbreviation that is specific to the project or the field, or that has two meanings, is expanded at its first use; standard identifiers that the reader knows (HTTP, TLS, JSON, API, URL, UTC, SQL) are not expanded; an abbreviation that is a glossary name keeps its glossary form; an English acronym takes the gender of its Spanish head noun («la MTU»)
- [ ] In a rewrite, each expansion comes from the original, the glossary, or the owner, and each unknown abbreviation with no expansion is a term question (M3)

### P7 Complete statements

- [ ] Each sentence of prose has its subject (stated, or omitted with one candidate), its verb, and its articles: no dropped article («Reiniciar servicio»), no dropped verb («Configuración recargada con SIGHUP»)
- [ ] Each participle without its auxiliary («Copia de seguridad cifrada») states one of fact, requirement, and plan, or has a label or a status that says which
- [ ] Each fragment in a cell or a list item, each labeled fragment («Estado: implementado»), each button label in the infinitive, and each verbless line used for emphasis has one reading
- [ ] Each comparative («más rápido», «superior», «mayor», «mejor», «un 40 % menor») names what it is compared with, and the measure
- [ ] The items of each list have the same grammatical form, and each item completes the lead-in

### P8 State what is known

- [ ] Fact, requirement, assumption, and opinion are kept apart
- [ ] Each figure of performance, capacity, reliability, cost, or market size is measured (when, how, on what), estimated (by whom, on what basis), or a target; constants, ports, status codes, limits, and timeouts that the text defines are definitions and need no source
- [ ] Each strong claim («elimina», «garantiza», «siempre», «nunca», «seguro», «la solución más segura») has its evidence in the text, or is marked as a claim, narrowed to what the evidence supports, or an open question
- [ ] Each assumption is stated as an assumption («se supone que», «partimos del supuesto de que», «este diseño parte del supuesto de que»), with what happens if it fails when the text knows that
- [ ] Each opinion or recommendation names who holds it and why
- [ ] Each unconfirmed claim is stated as one («causa sin confirmar: …», «hipótesis sin confirmar: …»), not in the conditional of rumor («se habría debido a»); in a rewrite, such a conditional keeps its status and never becomes a fact (M4)
- [ ] Each plan has a status and, where the set gives dates, a date

## 4. Legibility

### L1 One main idea in each sentence, with everything that belongs to it

- [ ] Each long sentence, and each sentence with three or more semicolons, four or more clauses joined by «y», or a chain of gerunds, was read and decided
- [ ] Where a sentence was split, each new sentence keeps its condition, exception, and reason, and a subject or a keyword is repeated only where the split needs it; a requirement split into two sentences repeats its subject, because each requirement is read and cited alone
- [ ] One subject with two or three short verbs that share the same force and the same condition stays in one sentence
- [ ] Verbs with different requirement keywords or different conditions, and independent clauses with different actors, are in separate sentences; three or more parallel conditions or actions are a list (L5)
- [ ] No split cut a value from its condition, a rule from its exception, or a keyword or a lead from its scope
- [ ] Each chain inside a table cell or a list item was read; its protected structure was not a reason to leave it unread

### L2 Keep the logic visible

- [ ] Each pair of adjacent sentences was read; where the reader needs a relation (cause, condition, contrast, time, purpose), a connecting word or a subordinate clause states it
- [ ] Each connecting word states a true relation: «después» a time order, «por tanto» and «por eso» a result, «porque» and «ya que» a cause
- [ ] Each connecting word with two readings has one reading in its sentence, or was replaced by a word that states the relation: «como» (cause, manner or conformity, comparison, condition), «mientras» and «mientras que» (time, contrast), «cuando» (time, condition), «siempre que» (with the subjunctive, usually a condition, and "each time" with a future or an instruction; "each time" with the indicative), «pues» (cause, consequence), «por lo que» (consequence of the whole clause or of its last part), «desde que» (time, cause), «entonces» (time, consequence)
- [ ] Each gerund was read for the relation it states (means, manner, condition, time, cause, consequence); where that relation matters to what the reader does and the gerund leaves it to inference, a connecting word states it
- [ ] No row of short sentences leaves a cause or a consequence unstated where the writer knows it; no connector from a fixed list («además») presents a consequence as one more fact
- [ ] In a rewrite, each connecting word that the original does not have was checked against the [table of added words](near-synonym-traps.md#words-that-a-rewrite-adds)

### L3 Economy

- [ ] No empty verb carries a noun that holds the action: «proceder a la verificación de», «llevar a cabo», «realizar», «efectuar» + noun («efectuar una comprobación de»), «tomar una decisión»
- [ ] No frame announces instead of saying: «cabe señalar que», «cabe destacar que», «hay que tener en cuenta que», «es por ello que»; and no «el hecho de que» where «que» says the same («el hecho de que falle» is «que falle»)
- [ ] No long compound preposition where a short one states the same relation: «con el objeto de», «a fin de» («para»), «con anterioridad a» («antes de»), «de cara a», «en lo que respecta a» («sobre», «en cuanto a»), «a nivel de» where no level is meant
- [ ] No pasiva perifrástica with a nominalization («la verificación es realizada por el sistema») where a verb states the same; a nominalization that names a thing (a heading, a defined term, a status) stays
- [ ] Each run of three or more sentences that open with the same subject was read for over-splitting
- [ ] Each chain of «de» complements was read; where a shorter form says the same and the term is not a defined one, it is used
- [ ] Possessives, pronouns, and omitted subjects that meet P3 are used where they are exact

### L4 Verb forms that tell the truth about time

- [ ] Each verb form states the real time, status, and mood of its statement ([what each verb form states](legibility-rules.md#what-each-verb-form-states))
- [ ] Each plan uses a status word of the set («está previsto», «está programado», «se prevé»), with a date where the set gives one
- [ ] Each hypothesis or design alternative is in the conditional or the subjunctive, not in the present («sería de 5 minutos», not «es de 5 minutos»); each remote condition («si fallara, … -ría») is kept apart from an open one («si falla, …»)
- [ ] Each event not yet certain, wanted, or set as a condition after «cuando», «hasta que», «antes de que», «para que», «siempre que», «salvo que», «en caso de que», or a verb of will, requirement, or doubt is in the subjunctive; each «asegurarse de que» + subjunctive and «comprobar que» + indicative states the action that is meant
- [ ] Each work in progress or current status uses «estar» + gerundio where the present would read as a fact or a habit
- [ ] Each gerund, participle, and infinitive has as its subject the subject of the main clause, a subject stated in its own clause, or one candidate (the generic reader of a procedure is one); each «al» + infinitive or gerund whose subject has two candidates is a finding («Al reiniciar, el registro…»: the service or the operator)
- [ ] Each gerund of posteriority where the second action is not immediate, each gerund that specifies a noun as an adjective would, and each linking gerund that adds an action with no relation of manner is a finding; each other gerund is kept where its relation is clear
- [ ] Each noun made from a verb («realizar la validación», «tomar una decisión») was read, and it is a verb where the verb loses no meaning and the actor is stated or not needed
- [ ] In a rewrite, by reading: no subjunctive became an indicative, no compound tense became a simple one, and no future became a present (M4); in much of America the pretérito perfecto simple covers the compound past, so the tense of the original stays

### L5 Structure that fits the content

- [ ] Each sequence of actions is a numbered list, in the order the reader does them
- [ ] Parallel items, conditions, and cases that a sentence cannot carry in one reading are lists or tables
- [ ] Each list item or cell much longer than its neighbors was read: it is one item, or it was split, or it moved out of the list where the depth permits
- [ ] Each new list or table in a rewrite is at restructure depth or above and is permitted by the house rules
- [ ] In instructions, each precondition comes before its command, and each stop condition («hasta que …») comes after it

### L6 Register that fits the document

- [ ] The register of each document or part fits its text type
- [ ] A white paper has claims, evidence, and limits, connected by reasoning words, and does not read like a procedure
- [ ] A procedure has one action in each step
- [ ] The procedures of the set use one instruction form, the infinitive or the usted imperative, as the house rules decide; new text without house rules uses the infinitive and the conventions line says so; two forms in one procedure are a finding; «tú» is a finding only where the house rules choose another form
- [ ] In a rewrite, the instruction form of the original stays unless the house rules direct a change
- [ ] A policy keeps its defined terms and its terms of law («interesado», «responsable del tratamiento», «adjudicatario»), and is not written as a friendly guide in «tú»
- [ ] A contract or a tender document keeps «deberá», «podrá», the future of mandate, and the future subjunctive as it uses them; no obligation of a named party became a procedure step with no actor

### L7 Write for readers with Spanish as a second language and for translation

- [ ] No idiom, colloquial word, set phrase with an opaque meaning, or culture-bound reference
- [ ] In new text, with no variant in the house rules, no regional word where a word that all readers know is exact («archivo», not «fichero»); where the house rules name a variant, its words are used and recorded in the glossary; in a rewrite, each regional or variant word stays, a change is a term question (M6) unless the house rules or the glossary map the word, and a set that uses two words for one thing has a term question
- [ ] In new text, with the glossary silent, an established Spanish term with the same meaning is used before an unadapted anglicism («configurar», not «setear»); product names, commands, API names, and interface labels are never translated; in a rewrite, each such word stays and a term change is a term question (M6)
- [ ] Each chain of four or more «de» complements and each long noun group was read (a fixed compound such as «base de datos» or «tiempo de espera» is one term); a defined term, a product name, or an interface label that is a longer chain stays as it is
- [ ] Each chain of adverbs in «-mente» was read, and each adverb that hides a status or a frequency («actualmente», «normalmente») states it or is an open question
- [ ] Each rare word was read; where a standard word is equally exact, the standard word is used; exact technical terms are kept («idempotente»), and the content is not made simpler than it is

### Spanish conventions

The settings, their defaults, and their effect in a rewrite are in [Spanish conventions](spanish-conventions.md). A departure from a default of this skill is reported as a departure from the house rules or from this skill's guidance, never as incorrect Spanish.

- [ ] For new text: each house-rule setting (instruction form, variant, decimal sign, digit grouping, date format, safety label scheme, inclusive language) is the owner's choice or this skill's default, and the conventions line at the top of the delivery names each default applied
- [ ] For a rewrite: a convention changed the original only where the owner's house rules direct it; each other difference between the original and the conventions is a minor finding, a finding under the P rule it breaks when it gives a sentence two readings, or a term question when it concerns a name
- [ ] Each change of a number format, a unit, a date, a defined term, or a name that a house rule directs is authorized for `integrity.py`: one line in the `--expected` file, or `--normalize-numbers` for a format change across a whole document; no number format changed in silence, and each form whose reading the script cannot decide («1.500», «12,500») has its own line in the `--expected` file
- [ ] The document set uses one choice for each setting: one instruction form, one decimal sign, one date format, one label scheme, one spelling of each doublet («periodo» or «período»), one name for each thing; a set that mixes two choices has a finding, and in a rewrite the choice goes to the owner
- [ ] Each missing accent and each missing opening «¿» or «¡» outside protected content was corrected when the sentence has one reading, and listed as a minor finding; inside protected content, the original stays and the finding goes to the owner; an accent that selects between two words that both fit («como» and «cómo», «que» and «qué», «este» and «esté») is an open question
- [ ] In new text: each value with a unit is in digits, with a space before the symbol (except the degree, minute, and second of a plane angle) and before «%»; no abbreviation replaces a unit symbol («s», not «seg»); a number between −1 and 1 has a zero before the decimal sign; a table column uses one number format; identifiers, versions, ports, and years have no digit grouping; no «1.500» grouped with a point
- [ ] Each number in code, a command, a configuration file, a data format, or an interface string keeps the format of the code, whatever the house rules say for prose (M1)
- [ ] Each date has one reading for a mixed readership: no date in figures with slashes in new text; times on the 24-hour clock, with the time zone when the events cross time zones
- [ ] In new text: headings in sentence case, with an infinitive or a noun and not a gerund; acronym plurals invariable in writing («las API»); no ad hoc abbreviation («p/», «c/», «q», «x»); an unadapted foreign word that is not code, a product name, or an interface label in the type that the house rules set. In a rewrite, an ad hoc abbreviation with one expansion is expanded, one with two is a term question, and a heading that other text refers to stays unless the house rules direct a change
- [ ] Each safety message uses the one label scheme of the set, and no label of the default scheme stands beside a label of the ISO scheme; in a rewrite, each label keeps its level, and a label changes only where the house rules map the old label to the new one (M4)
- [ ] Inclusive language follows the owner's policy; new text has no «@», «x», or «-e» endings and no slashed doublets («los/as operadores/as»); each collective that replaced a role plural («el personal de operación» for «los operadores») was read for a collective reading of a distributive statement (P5), and each dropped article was read (M3)
- [ ] The vocabulary guidance of this skill (preferred verbs, shorter words, the international choice for a regional word, the Spanish word for an anglicism) was used only in new text with the glossary silent; in a rewrite it licensed no swap (M6)

## 5. Meaning protection, for a rewrite

### The depth of the rewrite

- [ ] Each change is within what the chosen depth permits
- [ ] Each orientation sentence, frame, label, and gloss is listed in the delivery with its source, and adds no fact, claim, value, condition, actor, or cause
- [ ] Each reorder was read for what it implies: no new time order or cause, and each pronoun, definite noun phrase («el traslado»), and omitted subject still points to its noun
- [ ] No heading, section number, numbered item, table row or column, or identifier changed below cold-reader depth

### M1 Protected content stays identical

- [ ] `integrity.py` passed with the `--expected` file, or the comparison was done by hand and the delivery says so
- [ ] Without the script: each code span, placeholder, number as written, date, reference, keyword, and link of the original is in the rewrite, none is invented, and the headings and the shapes of tables and lists are the same
- [ ] The project's reference tokens were given to `integrity.py` with `--ref-pattern`, the keywords that the document declares with `--keywords`, and the names to track in prose with `--names`; placeholders outside code spans were compared by hand
- [ ] Each number keeps its written form, its decimal sign, and its digit grouping; `--normalize-numbers` was used only where the house rules direct a format change, and each of its "ambiguous" warnings was read and authorized in the `--expected` file or restored
- [ ] Each number written as a word in the original («tres») was compared by hand: the script does not compare it with a figure
- [ ] Each warning for fewer occurrences of an item was read, and no statement was dropped; each warning for a table whose rows were reordered, or for an item that moved to another section, was read against what the depth permits
- [ ] Where a split needed it, the new sentence repeats the requirement keyword, the lead, the defined term, the identifier, or the inline code span
- [ ] No keyword was lowered to a force word that the convention does not define («DEBE» to «tiene que»), no identifier lost its code formatting, and no reference changed its form («§3.4» to «el apartado 3.4»)

### M2 Drop nothing

- [ ] For each block, the statements, conditions («si», «cuando», «salvo que», «a menos que», «siempre que», «en caso de que»), qualifiers («solo», «como mínimo», «como máximo», «hasta», «en su caso», «cuando la ley lo permita», «entre otros», «aproximadamente»), examples, and references of the original were listed and found in the rewrite
- [ ] Each block was compared with its original after the rewrite; from restructure depth up, each section was compared with its original section, and each statement of the original is in the same section
- [ ] After each split, each condition and each exception is still attached to the statement it governed
- [ ] A rewrite more than about 25% shorter than its original was checked block by block

### M3 Add nothing

- [ ] Each connecting word, modal word, and quantifier in the rewrite states a relation that the original or an owner's fact of kind reading or term states, in any words ([table of added words](near-synonym-traps.md#words-that-a-rewrite-adds))
- [ ] Each actor in the rewrite is named at that place in the original; no «se» form, impersonal form, or infinitive gained a named subject that the original does not name
- [ ] No noun was written for a «su», a relative, or an omitted subject by a guess; each one comes from the original's one candidate or from a reading fact (P3, M5)
- [ ] Each article («el», «un»), grammatical number, and place of a negation or of «solo» is the same as in the original
- [ ] No actor, example, value, status, or support of a claim appears beyond the original and the owner's recorded facts of kind reading or term, and no frame gives a count that fails the test of C6
- [ ] No connecting word states a relation that a chain of clauses in the original left unstated
- [ ] Each completed fragment was left without its subject by a split (a group with no finite verb, or an omitted subject with no candidate or two candidates), uses only words of the same cell or of a reading fact, takes as its subject the antecedent's own noun or a row name that the header or the cell makes the only candidate, has a verb only where the lead, the column header, or the same sentence fixes the tense, the mood, and the status, turns no decision, plan, or target into a fact, and adds no place, time, cause, or scope; each other fragment with one reading stayed a fragment
- [ ] Where `sweep.py` ran, each of its entries was checked; the changes that it has no rule for (a mood, a tense of the past, an article, a grammatical number, a moved «no» or «solo») were checked by reading

### M4 Keep the force and the status

- [ ] Each statement has the same kind in the original and in the rewrite; no «debe», «deberá», «tiene que», «ha de», and «debería» was swapped for another; no «puede» became «podrá», «es capaz de», or «es posible que»; no «vence» became «debe»
- [ ] Each verb keeps the mood and the tense that carry its force or its status: no subjunctive became an indicative («elige un nodo que tenga» to «que tiene»), no remote condition became an open one, no future became a present, and no compound past became a simple one. By reading: no script compares moods or tenses
- [ ] Each requirement keyword governs the same verbs and objects as in the original, and each lead governs the same statements; no statement entered the scope of a lead that did not govern it
- [ ] Each split inside the scope of a lead uses one of the three forms of M4; form 3 is used only where the next lead or the end of the cell or item closes the group, and the delivery says which
- [ ] Each form was chosen in the order of preference of M4, and each lead repeated three or more times in one cell was read for a regrouping
- [ ] Each colon was read: a colon after a complete sentence that only explains it governs nothing after its sentence
- [ ] Each element that governs its group from the end (a closing reference, a trailing status, a trailing scope phrase such as «todo ello, solo para la región UE») is still with every statement that it supports and with no other: the group stayed in one sentence, the element moved to the front in the same words, or it was repeated where the original shows that it supports each statement; where its scope is uncertain, it is an open question
- [ ] Each change of punctuation after a lead (a semicolon to a full stop, a comma to a semicolon) was read as a split
- [ ] Each inner group of a nested lead is still under the outer lead and under its own inner lead only; where the inner lead replaces the outer status, the two statuses do not stand side by side in a new sentence
- [ ] No split crosses a boundary of a lead's scope that has two readings, and each such boundary is an open question
- [ ] Each status word and each safety label is the same as in the original; each conditional of rumor keeps its status
- [ ] In a contract, a tender document, a standard, or a binding policy, «debe», «deberá», «tiene que», «podrá», the future of mandate, and the future subjunctive are as the document uses them

### M5 Do not resolve an ambiguity by a guess

- [ ] Each finding whose fix needs a fact that the original does not give is kept as worded and is an open question
- [ ] Each ambiguity of the original is as open as it was, or an owner's fact settles it: no noun for an omitted subject, no change of mood or tense, no article that selects, and no accent that selects a word picked a reading
- [ ] Each reading taken from a source rests on a source that states the fact, recorded as an owner's fact; none rests on a pattern or a convention
- [ ] Each contradiction between two documents of the set is one open question with both locations and both statements; neither was chosen

### The owner's facts

- [ ] Before the open questions went to the owner, the owner's primary sources were searched where the owner gave access
- [ ] Each fact in the facts file has its number, the question it answers, its unit, its kind (reading, term, or correction), the fact, and its source (path and quote, or «respuesta del propietario» with its date)
- [ ] Each change that applies a fact of kind reading or term cites it in the finding; each one settles only the point that the fact names, and does what the fact says and no more
- [ ] A fact that supplies a value, an actor, a status, or the support of a claim that the original does not state, or that says that the original is wrong, out of date, or overstated, is a `correction`: the rewrite keeps the original statement, records a finding, and lists the correction for the owner with the wording ready to apply; the owner changes the source. Each answer to a missing-fact question is a correction, and the wording of its template, with the placeholder filled in, is the wording that the owner can apply
- [ ] No correction was applied: each one has its finding, and is listed for the owner with the wording ready to apply
- [ ] Each protected item that the gloss of a term fact brings into the text is in the `--expected` file under the fact's number
- [ ] Each block that a fact affects was rewritten again with the facts and read again under the independent check

### M6 Do not rename

- [ ] Each name is the name that the original uses at that place, or the owner-approved glossary maps it, and the rename is in the `--expected` file
- [ ] Each pair of names that seems to mean one thing, and each mapping that is only a candidate, is a term question
- [ ] Each role name changed for inclusive language («los usuarios» to «las personas usuarias») is directed by the house rules, mapped in the glossary, and listed in the `--expected` file; otherwise the original's name stays
- [ ] No plain word, preferred verb, international word, or Spanish term for an anglicism replaced a word of the original on the strength of this skill's guidance for new text

### M7 An independent check

- [ ] Text where a change of meaning has a cost, and every text rewritten at restructure depth or above, had the independent check by a reviewer who did not write the rewrite, or the status line says that it is still needed
- [ ] The reviewer asked the eight questions of the [protocol](meaning-protection.md#the-independent-check-block-by-block) for each pair (dropped, added, actor, force, logic, term, protected, Spanish), and reported each change of meaning with its rule, its kind, and its severity
- [ ] Each change made after the independent check was read again by a reviewer who did not make it

## 6. Cold-read check

Required from restructure depth up, and recommended for any text for new readers.

- [ ] A reviewer who had not seen the document, its subject, or the paragraph map read each section once, in order, with only the stated prerequisites, and wrote the subject, the point, the terms not introduced, and the places to stop or reread
- [ ] The answers were compared with the paragraph map, and each mismatch is a C finding that was corrected in the text
- [ ] Each correction after the cold-read check was read again by a reviewer who did not make it

## 7. Diagnostics

The signals are listed in [SKILL.md](../SKILL.md#diagnostics-not-limits). Their figures are provisional, not calibrated for Spanish. Look at each one, decide under the rules, and record a finding only when a rule is broken.

- [ ] Each signal of the list was read, with `lint.py` and `metrics.py` where they ran and by hand for the rest
- [ ] Each category of `lint.py` was read where it ran: `long-sentence`, `chain`, `staccato`, `initial-pronoun`, `ambiguous-modal`, `deber-de`, `obligation-without-actor`, `gerund`, `vague`, `intensifier-hedge`, `filler`, `noun-for-verb`, `mismo-dicho`, `y-o`, `de-chain`, `mente-chain`, `opening-mark`, `acronym`, `acronym-plural`, `used-before-defined`, `forward-reference`, `unlinked-sentence`, `mixed-convention`, `term-variant`, `passive`, `se-passive`, `estar-gerund`; each candidate was decided under its rule, and the last three were read as information only
- [ ] The signals that no script finds were read by hand: an omitted subject with two candidates, a change of mood or tense between original and rewrite, a pair of names with the same head noun, and a cell much longer than its neighbors
- [ ] For text made of table cells, the length of the cells and their segments were read; sentence statistics were not used to describe cells
- [ ] For each cell in cell mode, the cell signals were read: a sentence over about 35 words (after the groups that M4 keeps together are set aside), a cell more than about 15% longer than its original, a lead repeated three or more times, and a cell that was only re-punctuated; each signal that stays has its stated cause
- [ ] For a rewrite, the length ratio was computed (`metrics.py --compare`, or by hand); growth of more than about 10% (without the added orientation sentences, frames, labels, and glosses) has its stated cause; a cut of more than about 25% had the block-by-block check of M2; no text was padded or cut to move the ratio
- [ ] No readability score (the Szigriszt-Pazos index or its INFLESZ band) is reported as evidence of clarity
- [ ] No count of a script and no line of this checklist drove a change by itself: each change has a rule behind it

## 8. Delivery

- [ ] The text is complete, with no "unchanged" markers and no skipped blocks
- [ ] For new text, the conventions line opens the delivery and names each convention applied, with each default of this skill marked as a default
- [ ] Identifiers are in English (rule identifiers, depth names, severities, kinds of question and of fact, question and fact numbers); the bodies of findings, questions, and facts are in the language of the user; for a Spanish-speaking user, section names, table headers, and the length line are Spanish; the delivered technical text is Spanish
- [ ] For a rewrite, the findings table has every critical and major finding, every change that applies an owner's fact, every correction, and every finding that became an open question; minor findings are counted by rule, with at most ten representative rows. For a review, the table has every finding
- [ ] Each row has the rule, the severity, the original, the problem, and the rewrite or resolution (in a review: the proposed text or resolution); a finding that became an open question is one row with the number of the question, and its detail is only in the question
- [ ] The glossary additions and the term questions are listed together
- [ ] The open questions are numbered, critical first, each with its severity and its kind, in the template of its kind
- [ ] Where facts were recorded, the facts file is delivered, and the corrections for the owner are listed with the wording ready to apply
- [ ] For a rewrite: the length line gives the original words, the rewritten words, and the ratio; from restructure depth up, also the ratio without the added orientation sentences, frames, labels, and glosses; with the cause when the rewrite is more than about 10% longer by that figure; in cell mode, also the words that repeated leads and subjects add, apart from the orientation words
- [ ] From restructure depth up: the paragraph map and the list of added orientation sentences, frames, labels, and glosses with their sources are delivered
- [ ] Each gap in the inputs is stated: what was missing and what it affects
- [ ] The status line, in Spanish, states the depth and says what was checked and how, what was not checked, and that the text is AI-assisted and must be reviewed by a person who knows the subject before use
- [ ] Nothing in the delivery claims compliance with any standard, or calls the text official, certified, or approved
