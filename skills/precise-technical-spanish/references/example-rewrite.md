# Example: worked rewrites

Six worked passages. Passages A and B show full deliveries of a rewrite at `edit` depth: A is a paragraph from the specification of a document upload API, and B a paragraph from a white paper about the cold chain of vaccination centers. Passages C and D show what the depth of a rewrite changes: C is a paragraph that reads as a collection of sentences, and D a dense cell of a status table; each is rewritten at `edit` depth and at `restructure` depth. Passage E shows [cell mode](coherence-rules.md#cell-mode) on a dense status cell and a history cell, and passage F a second pass of a cell with the owner's facts. All passages are invented for this example.

Passages A and B each have the original, an over-corrected version, the Precise Technical Spanish version, the findings in the form of a rewrite delivery (every critical and major finding, every change that applies an owner's fact, every correction, every finding that became an open question, and the minor findings as counts), the glossary additions and term questions, the open questions, the length line, and the status line; passage B also has the owner's facts and the corrections for the owner. The over-corrected version is what a rigid controlled Spanish produces: short sentences, a subject repeated in each sentence, a closed set of verb forms, a fixed list of connectors, and a list of preferred verbs. It is here to show what such a rewrite loses.

The delivery parts of each passage (the rewritten text, the findings, the open questions, the facts file, the corrections, the paragraph map, the length line, and the status line) are written for a Spanish-speaking user. Identifiers stay in English: rule identifiers, depth names, severities, the kinds of open question and of owner's fact, and the numbers Q1 and F1. Everything else in a delivery is Spanish, with the decimal comma, and a sentence is an «oración»; the process term *lead* stays in italics, glossed once in each delivery as «elemento rector» ([output formats](../SKILL.md#output-formats)). The commentary around the deliveries is in English. Word counts are prose words as `metrics.py` counts them, a bold label included. Every pair of an original and its precise rewrite below was compared with `integrity.py`, swept with `sweep.py --with-logic`, and measured with `metrics.py --compare`; the length lines and the status lines give the results of those runs. The length signals that the passages apply (growth of about 10%, about 15% for a cell, and the ratios 1.10 and 0.75 of `integrity.py`) are provisional, not calibrated for Spanish.

---

## Passage A: a specification paragraph

The document declares Spanish requirement keywords in its section 1.3 («DEBE», «NO DEBE», «PUEDE», …), always in uppercase. The owner did not choose a depth, so the rewrite is at `edit` depth. The owner was not available before delivery, so every question stays open.

### Original (88 words)

> **5.2 Carga de documentos.** El cliente DEBE enviar cada documento en una petición `PUT` con la cabecera `Content-SHA256`, y el servidor DEBE comprobar el resumen y rechazar la petición con el código `422` si el resumen no coincide con el contenido o si el documento ocupa más de 50 MiB; los documentos se cifran antes de almacenarse; cada versión del documento se conserva hasta su fecha de caducidad; una carga interrumpida puede reanudarse durante 24 horas, y el cliente no puede reutilizar el identificador de una carga completada.

### Over-corrected (103 words)

> **5.2 Carga de documentos.** El cliente DEBE enviar cada documento en una petición `PUT`. El cliente DEBE añadir la cabecera `Content-SHA256`. El servidor DEBE comprobar el resumen. El resumen puede no coincidir con el contenido. El documento puede ocupar más de 50 MiB. En estos casos, el servidor rechaza la petición con el código `422`. El servidor cifra los documentos. Después, el servidor almacena los documentos. El servidor guarda cada versión del documento hasta la fecha de caducidad del documento. El cliente puede reanudar una carga interrumpida en 24 horas. El cliente no puede usar otra vez el identificador de una carga completada.

What it lost:

- The header became an obligation of its own: nothing says any longer that it goes in the request that carries the document (M2).
- The two conditions of the rejection became two statements of possibility with «puede», and «En estos casos» has to rebuild the condition that «si» stated (L2, P4).
- The rejection left the scope of the second «DEBE»: «rechaza», in the present and without a keyword, is no longer a requirement of the document's convention (M4).
- «El servidor cifra los documentos» invents the actor of «se cifran» (M3, P2).
- «Guarda» replaces «se conserva»: «guardar» says where data is stored, and «conservar» states a retention for a period (P6).
- «La fecha de caducidad del documento» resolves «su» by a guess (M5).
- «El cliente puede reanudar» invents an actor and still leaves «puede» open (M3, P4); «en 24 horas» replaces «durante 24 horas» and can be read as a deadline (P5).
- It is 17% longer than the original.

### Precise Technical Spanish (86 words)

> **5.2 Carga de documentos.** El cliente DEBE enviar cada documento en una petición `PUT` con la cabecera `Content-SHA256`. El servidor DEBE comprobar el resumen y rechazar la petición con el código `422` si el resumen no coincide con el contenido o si el documento ocupa más de 50 MiB. Los documentos se cifran antes de almacenarse. Cada versión del documento se conserva hasta su fecha de caducidad. Una carga interrumpida puede reanudarse durante 24 horas. El cliente no puede reutilizar el identificador de una carga completada.

The two requirements already had their keyword, their subject, and their condition, so their words did not change. The value of this rewrite is in the open questions: four of the seven come from Spanish forms that leave a reading or an actor open, which a split keeps exactly as open as before (a lowercase «puede», a «no puede», a «su», and a «se» form).

`lint.py` on the rewrite lists «puede» and «no puede» (`ambiguous-modal`), the two «se» forms (`se-passive`, for information only), and one `unlinked-sentence`: the sentence on interrupted uploads shares no word with the sentence before it. In a section of requirements, each requirement is read and cited alone, and each one is about the section's subject, the upload, so that candidate gives no C5 finding. `integrity.py` ran with `--keywords` and the four keywords of section 1.3. `sweep.py --with-logic` lists no candidate: the edit removed two «y» and changed no other word.

### Hallazgos

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 1 | P4 | critical | «una carga interrumpida puede reanudarse durante 24 horas» | «Puede» en minúscula, en un documento que declara palabras clave: un permiso, una posibilidad o una capacidad; cada lectura obliga a cosas distintas | Se mantiene; Q1 |
| 2 | P4 | critical | «el cliente no puede reutilizar el identificador de una carga completada» | «No puede»: una prohibición para el cliente o una incapacidad del sistema; las dos lecturas piden comprobaciones distintas | Se mantiene; Q2 |
| 3 | P3 | critical | «cada versión del documento se conserva hasta su fecha de caducidad» | «Su» puede ser de la versión o del documento; las dos lecturas conservan los datos durante plazos distintos | Se mantiene; Q3 |
| 4 | P2 | critical | «los documentos se cifran antes de almacenarse» | La forma con «se» no dice quién cifra, y de eso depende si el servidor recibe el documento sin cifrar | Se mantiene; Q4 |
| 5 | P5 | major | «hasta su fecha de caducidad» | No dice si el día de la fecha de caducidad está incluido | Se mantiene; Q5 |
| 6 | P5 | major | «durante 24 horas» | No dice desde qué hecho se cuentan las 24 horas | Se mantiene; Q6 |
| 7 | P6, C2 | major | «resumen» | Un término sin definir que en español nombra tanto un resumen criptográfico como un texto que resume otro | Se mantiene; Q7 |

Hallazgos menores aplicados en el texto: L1, 1. Fila representativa:

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 8 | L1 | minor | El párrafo entero, una oración con tres puntos y coma | Seis afirmaciones independientes en una oración | Dividida en los puntos y coma y en las dos «, y» que unen afirmaciones independientes; se quitan esas dos «y», y ninguna otra palabra cambia |

No son hallazgos: «se conserva» y «almacenarse» no nombran al actor, y qué componente conserva las versiones no cambia lo que el cliente puede esperar del servicio; esas formas con «se» se mantienen (P2). Si el propietario indica que el actor importa al lector, pasa a ser una pregunta abierta.

### Adiciones al glosario y preguntas de término

7. **Q7 (major, term question).** Apartado 5.2: «resumen». ¿Es el resumen SHA-256 que lleva la cabecera `Content-SHA256`? Entrada del glosario si lo es: «resumen: valor SHA-256 del contenido del documento, enviado en la cabecera `Content-SHA256`». Si no lo es: «resumen: [definición que dé el propietario]».

### Preguntas abiertas para el propietario

1. **Q1 (critical, ambiguity).** Apartado 5.2: «una carga interrumpida puede reanudarse durante 24 horas». Lectura A: la especificación da permiso para reanudar una carga interrumpida durante 24 horas. Lectura B: es posible reanudar una carga interrumpida durante 24 horas en algunos casos, sin garantía. Lectura C: el servicio admite la reanudación de una carga interrumpida durante 24 horas, como función del producto, sin que la especificación lo exija. Depende de la respuesta: si un servidor que rechaza la reanudación en ese periodo cumple la especificación, si el servidor debe conservar durante 24 horas la parte ya recibida, y si el cliente debe estar preparado para que la reanudación falle y enviar de nuevo el documento completo. Redacción para A: «Una carga interrumpida PUEDE reanudarse durante 24 horas». Redacción para B: «Durante 24 horas, es posible que se acepte la reanudación de una carga interrumpida». Redacción para C: «El servicio admite la reanudación de una carga interrumpida durante 24 horas». La redacción para C nombra el servicio porque una capacidad es de alguien; el original no nombra a nadie, y la respuesta del propietario lo confirma.
2. **Q2 (critical, ambiguity).** Apartado 5.2: «el cliente no puede reutilizar el identificador de una carga completada». Lectura A: el cliente tiene prohibido reutilizar ese identificador. Lectura B: el servidor no permite reutilizar ese identificador, y un cliente que lo intenta no lo consigue. Depende de la respuesta: si el servidor debe comprobar cada identificador contra las cargas completadas, y qué ocurre con la petición que lo reutiliza. Redacción para A: «El cliente NO DEBE reutilizar el identificador de una carga completada». Redacción para B: «El servidor no permite reutilizar el identificador de una carga completada». La redacción para B nombra el servidor por la misma razón que la redacción para C de Q1.
3. **Q3 (critical, ambiguity).** Apartado 5.2: «cada versión del documento se conserva hasta su fecha de caducidad». Lectura A: cada versión tiene su propia fecha de caducidad, y cada versión se conserva hasta la fecha de caducidad de esa versión. Lectura B: el documento tiene una fecha de caducidad, y todas las versiones del documento se conservan hasta esa fecha. Depende de la respuesta: cuánto tiempo se conserva una versión anterior, y qué fecha debe consultar un cliente antes de pedirla. Redacción para A: «Cada versión del documento se conserva hasta la fecha de caducidad de la versión». Redacción para B: «Cada versión del documento se conserva hasta la fecha de caducidad del documento».
4. **Q4 (critical, missing fact).** Apartado 5.2: «los documentos se cifran antes de almacenarse». Hecho necesario: la parte que cifra los documentos, el cliente o el servidor; de ello depende quién debe implementar el cifrado y si el servidor recibe los documentos sin cifrar. Redacción: «[El cliente | El servidor] cifra los documentos antes de que se almacenen».
5. **Q5 (major, missing fact).** Apartado 5.2: «hasta su fecha de caducidad». Hecho necesario: si el día de la fecha de caducidad forma parte del plazo de conservación; sin él, dos servidores que cumplen la especificación pueden borrar la misma versión con un día de diferencia. Redacción: «hasta su fecha de caducidad, [incluida | excluida]».
6. **Q6 (major, missing fact).** Apartado 5.2: «una carga interrumpida puede reanudarse durante 24 horas». Hecho necesario: el hecho desde el que se cuentan las 24 horas (la interrupción, el inicio de la carga o la última parte recibida); sin él, el cliente no sabe cuándo termina el plazo de reanudación. Redacción: «durante 24 horas desde [hecho que inicia el plazo]».

Longitud: original 88 palabras, reescritura 86 palabras, razón 0,98.

Estado: profundidad `edit`; comprobado por el autor de la reescritura con las reglas P, C, L y M1 a M6 de Español Técnico Preciso; contenido protegido comparado con `integrity.py` y las palabras clave del apartado 1.3 (correcto, sin avisos: 2 palabras clave, 3 fragmentos de código y 3 números, presentes y sin cambios); comprobación independiente (M7) necesaria, porque un cambio de significado en un texto normativo tiene un coste, y aún no hecha. Texto asistido por IA: una persona que conozca el tema debe revisarlo antes de usarlo.

---

## Passage B: a white-paper paragraph

The paragraph argues for continuous monitoring of the cold chain, and the paper is given to customers. The paper names its authors on its first page, so «nuestra» has a stated referent (P2). The owner chose `edit` depth. An earlier review of the paper, on 2026-11-20, left six open questions on this paragraph. The owner answered them in writing on 2026-11-27, and the writer recorded the answers as facts (the facts file, which the delivery gives with the open questions):

| # | Responde a | Unidad | Tipo | Hecho | Fuente |
|---|---|---|---|---|---|
| F1 | Q1 de la revisión del 2026-11-20 | Párrafo 1, oración 1 | term | «El eslabón más débil» quiere decir «el punto más débil». | Respuesta del propietario, 2026-11-27 |
| F2 | Q2 de la misma revisión | Párrafo 1, oración 2 | term | «A toro pasado» quiere decir «tarde». | La misma |
| F3 | Q3 de la misma revisión | Párrafo 1, oración 3 | term | «Cierra esta brecha» quiere decir «elimina este retraso». | La misma |
| F4 | Q4 de la misma revisión | Párrafo 1, oración 3 | correction | La única fuente de «registra la temperatura de cada frigorífico cada minuto» es un piloto: en un piloto con tres centros de vacunación, la plataforma registró la temperatura de cada frigorífico cada minuto. | La misma |
| F5 | Q5 de la misma revisión | Párrafo 1, oración 3 | correction | «En tiempo real» no está medido: la plataforma está diseñada para avisar al responsable si una lectura es inferior a 2 °C o superior a 8 °C, y el tiempo hasta el aviso no se midió en el piloto. | La misma |
| F6 | Q6 de la misma revisión | Párrafo 1, oración 3 | correction | La plataforma no es compatible con todos los sistemas de gestión de farmacia del mercado: hoy se integra con dos, y está prevista la integración con otros cuatro en 2027. | La misma |

F1 to F3 give the plain wording of a figure of speech: each is a term fact, and the rewrite applies it in the words of the fact. F4 to F6 supply the support or the status of a claim, or say that a claim is wrong or overstated: each is a correction ([the owner's facts](meaning-protection.md#the-owners-facts)). The rewrite keeps those claims as the original states them, records a finding for each one, and lists the corrections for the owner with the wording ready to apply; the owner changes the paper.

### Original (102 words)

> La revisión manual de los registros de temperatura es, sin duda, el eslabón más débil de la cadena de frío de los centros de vacunación. Las desviaciones se detectan a toro pasado, cuando las dosis ya se han administrado o desechado, y el registro en papel no permite reconstruir qué ocurrió. Nuestra plataforma de monitorización continua cierra esta brecha: registra la temperatura de cada frigorífico cada minuto, avisa al responsable en tiempo real y es totalmente compatible con todos los sistemas de gestión de farmacia del mercado. Así, los centros por fin pueden dejar de trabajar a ciegas y centrarse en vacunar.

### Over-corrected (83 words)

> La revisión manual de los registros de temperatura es un punto débil de la cadena de frío. Los centros detectan las desviaciones tarde. Entonces las dosis ya están administradas o desechadas. El registro en papel no es suficiente. La plataforma de monitorización soluciona este problema. La plataforma mide la temperatura de cada frigorífico cada minuto. La plataforma avisa inmediatamente al responsable. La plataforma funciona con todos los sistemas de gestión de farmacia. Por tanto, los centros no trabajan a ciegas. Los centros vacunan.

What it lost:

- The argument. Ten short sentences state facts side by side, and the reader must rebuild why one follows from another (L2, L6).
- «Un punto débil de la cadena de frío» drops «de los centros de vacunación», so the claim now covers the whole cold chain (M2).
- «Los centros detectan» invents an actor for «se detectan» (M3, P2), and «Entonces» turns a clause of time into a statement of its own, with a word that can also state a result (M3).
- «No es suficiente» replaces the limit that the original states, «no permite reconstruir qué ocurrió», with a vague word (M2, P5).
- «Mide» replaces «registra»: «medir» obtains a value, and «registrar» writes it to a record, which is what the argument needs (P6).
- «Soluciona este problema», «inmediatamente», and «funciona con todos los sistemas» restate the claims in other words and record no finding, so the owner never learns that they lack support and that the integrations are a plan (P8); «funciona con todos los sistemas» also drops «totalmente» and «del mercado» (M2).
- «Los centros no trabajan a ciegas» and «Los centros vacunan» turn a possibility («pueden») into facts, and keep the metaphor in a literal form that a translation cannot repair (M4, P6, L7).
- «Nuestra» is gone, so the reader no longer knows whose platform it is.

### Precise Technical Spanish (96 words)

> La revisión manual de los registros de temperatura es el punto más débil de la cadena de frío de los centros de vacunación. Las desviaciones se detectan tarde, cuando las dosis ya se han administrado o desechado, y el registro en papel no permite reconstruir qué ocurrió. Nuestra plataforma de monitorización continua elimina este retraso: registra la temperatura de cada frigorífico cada minuto, avisa al responsable en tiempo real y es totalmente compatible con todos los sistemas de gestión de farmacia del mercado. Así, los centros pueden dejar de trabajar a ciegas y centrarse en vacunar.

The rewrite changes words at five places, and the paragraph keeps its argument: a problem, its cost, the claim, and the result, joined by the colon and «Así». Three figures of speech take the owner's plain wording (F1 to F3). «Elimina este retraso» claims as much as «cierra esta brecha»: a plain wording that claimed less would say that the original is overstated, and would be a correction, not a term. Two words of emphasis go: «sin duda», which asserts a certainty that the paper does not support, and «por fin». The three claims of the third sentence stay as the original states them, «totalmente» included, because F4 to F6 are corrections: whether the paper gives the pilot's result, the design of the alert, and the integrations with their status is the owner's decision, and the delivery gives the wording for each. The original's «se han administrado» keeps its compound tense: the doses were used before the deviation was found.

`sweep.py --with-logic` lists one candidate: `cerrado`, for «cierra», which belongs to the figure of speech that F3 replaces and is not a status word here. `integrity.py` passes with no warning; the rewrite adds no protected item, so it needs no `--expected` file.

### Hallazgos

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 1 | P4, P8 | major | «es totalmente compatible con todos los sistemas de gestión de farmacia del mercado» | Un plan escrito como un hecho: hoy hay dos integraciones (F6) | Se mantiene; corrección F6 |
| 2 | P8 | major | «registra la temperatura de cada frigorífico cada minuto» | Una cifra de rendimiento sin fuente en el documento; su única fuente es un piloto (F4) | Se mantiene; corrección F4 |
| 3 | P8 | major | «avisa al responsable en tiempo real» | Una afirmación sin respaldo: el tiempo hasta el aviso no se midió (F5) | Se mantiene; corrección F5 |
| 4 | P8, P6 | major | «cierra esta brecha» | Una metáfora, y una afirmación sin respaldo en el documento | «elimina este retraso» (F3); la afirmación se mantiene; Q1 |
| 5 | P8, P6 | major | «es, sin duda, el eslabón más débil de la cadena de frío» | Un superlativo sin pruebas en el documento, con una marca de certeza | «es el punto más débil de la cadena de frío» (F1); se quita «sin duda», que afirma una certeza sin pruebas; la afirmación se mantiene; Q2 |
| 6 | P6 | major | «dejar de trabajar a ciegas» | Una metáfora cuya afirmación literal no está clara, sin redacción llana del propietario | Se mantiene; Q3 |

Hallazgos menores aplicados en el texto: P6, 2. Filas:

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 7 | P6, L7 | minor | «a toro pasado» | Un modismo que un lector con español como segunda lengua o una traducción leen al pie de la letra | «tarde» (F2) |
| 8 | P6 | minor | «por fin pueden» | Un intensificador que da énfasis y ninguna información | «pueden» |

### Adiciones al glosario y preguntas de término

- Ninguna. F1 a F3 dan la redacción llana de dos metáforas y un modismo, que no entran en el glosario.

### Preguntas abiertas para el propietario

Las tres son major; van en el orden de su efecto sobre lo que un cliente espera del producto.

1. **Q1 (major, missing fact).** Párrafo 1, oración 3: «cierra esta brecha» («elimina este retraso» en la reescritura, F3). Hecho necesario: el retraso con que se detecta una desviación con la plataforma, y la prueba que lo midió; F5 dice que el piloto no midió el tiempo hasta el aviso, y sin una medida la afirmación no tiene respaldo. Redacción: «Nuestra plataforma de monitorización continua [elimina este retraso | reduce este retraso a [tiempo]] ([prueba])».
2. **Q2 (major, missing fact).** Párrafo 1, oración 1: «es, sin duda, el eslabón más débil de la cadena de frío» («es el punto más débil» en la reescritura, F1). Hecho necesario: las pruebas, en el documento, de que la revisión manual es el punto más débil; sin ellas, el superlativo es una afirmación sin respaldo. Redacción: «La revisión manual de los registros de temperatura es el punto más débil de la cadena de frío de los centros de vacunación ([fuente])». Si no hay pruebas, la redacción es «un punto débil de la cadena de frío de los centros de vacunación».
3. **Q3 (major, ambiguity).** Párrafo 1, oración 4: «los centros pueden dejar de trabajar a ciegas». Lectura A: los centros pueden dejar de desconocer la temperatura de cada frigorífico entre dos revisiones manuales. Lectura B: los centros pueden dejar de decidir sobre las dosis afectadas sin saber qué ocurrió. Depende de la respuesta: qué afirmación puede exigir un cliente al documento. Redacción para A: «los centros pueden conocer la temperatura de cada frigorífico entre dos revisiones manuales». Redacción para B: «los centros pueden saber qué ocurrió antes de decidir sobre las dosis afectadas».

### Correcciones para el propietario

Las tres son de la oración 3. La reescritura no las aplica; el propietario decide si cambia el documento.

- **F4.** «registra la temperatura de cada frigorífico cada minuto». Redacción lista: «en un piloto con tres centros de vacunación, registró la temperatura de cada frigorífico cada minuto». Esta redacción da el resultado del piloto en lugar de la afirmación general; si la plataforma registra cada minuto también fuera del piloto, la afirmación general se mantiene, con el piloto como fuente.
- **F5.** «avisa al responsable en tiempo real». Redacción lista: «La plataforma está diseñada para avisar al responsable si una lectura es inferior a 2 °C o superior a 8 °C; el tiempo hasta el aviso no se midió en el piloto».
- **F6.** «es totalmente compatible con todos los sistemas de gestión de farmacia del mercado». Redacción lista: «La plataforma se integra hoy con dos sistemas de gestión de farmacia, y está prevista la integración con otros cuatro en 2027».

Con las tres aplicadas, la oración 3 queda así; «La plataforma» se repite porque, después de la oración del piloto, un sujeto omitido tendría dos candidatos femeninos singulares, «la plataforma» y «la temperatura» (P3), y «elimina este retraso» espera la respuesta a Q1:

«Nuestra plataforma de monitorización continua elimina este retraso: en un piloto con tres centros de vacunación, registró la temperatura de cada frigorífico cada minuto. La plataforma está diseñada para avisar al responsable si una lectura es inferior a 2 °C o superior a 8 °C; el tiempo hasta el aviso no se midió en el piloto. La plataforma se integra hoy con dos sistemas de gestión de farmacia, y está prevista la integración con otros cuatro en 2027».

Longitud: original 102 palabras, reescritura 96 palabras, razón 0,94.

Estado: profundidad `edit`; comprobado por el autor de la reescritura con las reglas P, C, L y M1 a M6 de Español Técnico Preciso, con los hechos del propietario F1 a F6 (F1 a F3 aplicados; F4 a F6, correcciones, no aplicados); contenido protegido comparado con `integrity.py` (correcto, sin avisos); comprobación independiente (M7) necesaria, porque el documento hace afirmaciones a clientes, y aún no hecha. Texto asistido por IA: una persona que conozca el tema debe revisarlo antes de usarlo.

---

## Passage C: a paragraph without a thread

The paragraph comes from the operations guide of a municipal water network. The stated prerequisites: the reader is a control-room operator who knows what a tank, its water level, and a telemetry server are. The passage is shown at `edit` depth and at `restructure` depth.

### Original (109 words)

> Cada UTR envía sus lecturas al servidor central cada 5 minutos. Las lecturas de más de dos años se borran el primer día de cada mes. El panel de la sala de control muestra cada lectura en cuanto llega al servidor central. La sala de control tiene dos puestos de operador. El servidor central archiva cada lectura en la base de datos histórica. Una unidad terminal remota (UTR) es el equipo que mide el nivel de agua de un depósito. Por estas razones, el operador ve el nivel de cada depósito con un retraso de 5 minutos como máximo y dispone de las lecturas de los dos últimos años.

### Mapa de párrafos del original

| # | Idea principal | Problemas |
|---|---|---|
| 1 | Solo en la última oración: el operador ve el nivel de cada depósito con un retraso de 5 minutos como máximo y dispone de las lecturas de los dos últimos años | «UTR» se usa en la oración 1 y se presenta en la oración 6 (C2); dos hilos intercalados, el retraso de las lecturas y su conservación (C3); la oración de los puestos de operador no tiene enlace con el párrafo (C5); la idea principal llega al final y nada la anuncia (C1) |

`lint.py` on the original lists «UTR» under `acronym` and `used-before-defined`, and two `unlinked-sentence` candidates: the sentence on the archive and the definition of the UTR. It does not list the sentence on the operator stations, which shares «sala de control» with the sentence before it. A shared word is not a link of meaning; the reader decides.

### Edit depth (112 words)

> Cada unidad terminal remota (UTR) envía sus lecturas al servidor central cada 5 minutos. Las lecturas de más de dos años se borran el primer día de cada mes. El panel de la sala de control muestra cada lectura en cuanto llega al servidor central. La sala de control tiene dos puestos de operador. El servidor central archiva cada lectura en la base de datos histórica. Una unidad terminal remota (UTR) es el equipo que mide el nivel de agua de un depósito. Por estas razones, el operador ve el nivel de cada depósito con un retraso de 5 minutos como máximo y dispone de las lecturas de los dos últimos años.

At `edit` depth the order of sentences cannot change. The one fix inside a sentence is the expansion of «UTR» at its first use, in the words of sentence 6 (C2, P6). The other C problems become findings with a proposed order:

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 1 | C1 | minor | El párrafo entero | La idea principal solo aparece en la última oración | Propuesta para `restructure`: una oración de orientación al principio |
| 2 | C3 | minor | Oraciones 1 a 6 | Dos hilos intercalados: el retraso de las lecturas (oraciones 1, 3 y 6) y su conservación (oraciones 2 y 5) | Orden propuesto: 6, 1, 3, 2, 5, y después la conclusión |
| 3 | C5 | minor | «La sala de control tiene dos puestos de operador.» | Sin enlace con el párrafo | Propuesta: un párrafo propio; una reescritura para un lector nuevo (`cold-reader rewrite`) puede llevarla a la sección de la sala de control |

Preguntas abiertas para el propietario: ninguna.

Longitud: original 109 palabras, reescritura 112 palabras, razón 1,03.

### Restructure depth (132 words)

> Este párrafo explica con qué retraso ve el operador el nivel de cada depósito y qué periodo cubren las lecturas de que dispone. Una unidad terminal remota (UTR) es el equipo que mide el nivel de agua de un depósito. Cada UTR envía sus lecturas al servidor central cada 5 minutos. El panel de la sala de control muestra cada lectura en cuanto llega al servidor central. Las lecturas de más de dos años se borran el primer día de cada mes. El servidor central archiva cada lectura en la base de datos histórica. Por estas razones, el operador ve el nivel de cada depósito con un retraso de 5 minutos como máximo y dispone de las lecturas de los dos últimos años.
>
> La sala de control tiene dos puestos de operador.

Orientación añadida, con su fuente:

- «Este párrafo explica con qué retraso ve el operador el nivel de cada depósito y qué periodo cubren las lecturas de que dispone.» Fuente: la última oración del original. Anuncia el tema de esa oración y no da ninguno de sus valores.

Cambios de orden y lo que implican:

- La definición de la UTR va primero, antes de su primer uso (C2). «Cada UTR» conserva la palabra del original, porque la oración anterior ya presenta la sigla.
- El retraso de las lecturas va antes de su conservación (C3). Ninguna oración gana un orden temporal ni una causa: el único conector, «Por estas razones», sigue en la conclusión.
- Dentro de la conservación, el borrado sigue antes del archivo, como en el original, y sigue a una oración que termina en el servidor central. Después de la oración del archivo, «las lecturas de más de dos años» podría leerse como las lecturas de la base de datos histórica: un lugar del borrado que el original no indica.
- «Sus lecturas» sigue teniendo un solo candidato en su nueva posición: «cada UTR» (P3).
- La oración de los puestos de operador sale del alcance de «Por estas razones». Esto supone que los puestos no eran una de las razones; la entrega deja anotado ese supuesto para el revisor (M3), que lo confirma o lo convierte en una pregunta abierta.

Mapa de párrafos:

| # | Idea principal | Cambio de orden |
|---|---|---|
| 1 | El operador ve el nivel de cada depósito con un retraso de 5 minutos como máximo, porque cada UTR envía sus lecturas cada 5 minutos, y dispone de las lecturas de los dos últimos años, porque las de más de dos años se borran el primer día de cada mes | Oración de orientación añadida; definición de la UTR llevada a su primer uso; los dos hilos, uno después del otro |
| 2 | Cuántos puestos de operador tiene la sala de control | Separado del párrafo 1, en la misma sección |

Preguntas abiertas para el propietario: ninguna.

Longitud: original 109 palabras, reescritura 132 palabras, razón 1,21; sin la oración de orientación, 109 palabras, razón 1,00. La señal de crecimiento se aplica a la segunda cifra, que está dentro del intervalo.

`integrity.py` passes on both versions; on the `restructure` version it gives one warning, the document length (ratio 1.21, above 1.10), which the orientation sentence explains. `sweep.py --with-logic` lists no candidate on either version; on the `restructure` version it leaves out the four sentences that only moved, and the list of reorders above is what the reviewer reads for them.

### Cold-read check, before and after

The cold reader got only the prerequisites and the paragraph. The answers below illustrate the format of a cold read; they were written for this example.

- **Before.** About: «lecturas, borrados y la sala de control». Point: «las lecturas llegan cada 5 minutos; algo sobre dos años». Not introduced: «UTR», en la primera oración. Stopped at: la oración de los puestos de operador («¿por qué está aquí?») y «Por estas razones» («¿qué razones?»).
- **After.** About: «con qué retraso ve el operador el nivel de cada depósito y qué periodo cubren sus lecturas». Point: «el operador ve el nivel con 5 minutos de retraso como máximo, porque cada UTR envía sus lecturas cada 5 minutos, y tiene dos años de lecturas, porque cada mes se borran las más antiguas». Not introduced: ninguno. Stopped at: ninguna parte.

The answers after the rewrite match the paragraph map, so the cold read gives no C finding.

Estado: profundidad `restructure`, con la versión `edit` para comparar; comprobado por el autor de la reescritura con las reglas P, C, L y M1 a M6 de Español Técnico Preciso; contenido protegido comparado con `integrity.py` en las dos versiones (correcto en las dos; en `restructure`, un aviso de longitud, que explica la oración de orientación); comprobación independiente (M7) aún no hecha; la lectura en frío de arriba es una ilustración, no una comprobación hecha. Texto asistido por IA: una persona que conozca el tema debe revisarlo antes de usarlo.

---

## Passage D: a dense status cell

The passage is one cell of the roadmap table of a health service's patient portal, row «Videoconsulta», column «Estado y notas». The table structure is protected; the inside of the cell is text. «Construido», «en producción», and «previsto» are status words of the house rules. The nested lead «Construido; en producción desde el 2026-04-20:» (the outer lead «Construido» and the inner lead «en producción desde el 2026-04-20») governs the two items that follow it, up to the end of its sentence.

### Original (115 words)

> Construido; en producción desde el 2026-04-20: videoconsulta para las consultas de atención primaria, que sustituyó a la consulta telefónica programada; la sala de espera virtual de la que depende la videoconsulta, mantenida por el equipo de plataforma. La grabación de las consultas, controlada por el indicador `video.grabacion`, se probó en preproducción el 2026-05-12, pero no está activada porque falta el informe de protección de datos, y el informe está previsto para el segundo trimestre de 2027 y depende de la revisión jurídica (RM-63), y la consulta telefónica se mantiene hasta el 2027-03-31, incluido, para los dos centros que todavía no tienen cámaras y después se retira (DR-18), y la videoconsulta admite como máximo 4 participantes.

### Edit depth (112 words)

> Construido; en producción desde el 2026-04-20: videoconsulta para las consultas de atención primaria, que sustituyó a la consulta telefónica programada; la sala de espera virtual de la que depende la videoconsulta, mantenida por el equipo de plataforma. La grabación de las consultas, controlada por el indicador `video.grabacion`, se probó en preproducción el 2026-05-12, pero no está activada porque falta el informe de protección de datos. El informe está previsto para el segundo trimestre de 2027 y depende de la revisión jurídica (RM-63). La consulta telefónica se mantiene hasta el 2027-03-31, incluido, para los dos centros que todavía no tienen cámaras y después se retira (DR-18). La videoconsulta admite como máximo 4 participantes.

The first sentence does not change. Its two items are parallel noun phrases under one lead: one statement with an enumeration, which stays a list. Its apposition «mantenida por el equipo de plataforma» agrees with «la sala de espera virtual» and with «la videoconsulta», so it stays as worded and becomes Q1. At `edit` depth no lead is repeated, because a repeated lead is an added word ([two cells in cell mode](coherence-rules.md#two-cells-in-cell-mode)). The chain of the second sentence became sentences in the same cell where each statement already had its subject and verb, and the three «y» that joined independent statements were removed at the sentence ends. Three groups stay whole. «Se probó …, pero no está activada porque falta …» keeps the contrast and the cause in the sentence of the statement that they qualify (L1), and «controlada» agrees only with «la grabación». «Está previsto … y depende de la revisión jurídica (RM-63)» and «se mantiene … y después se retira (DR-18)» each have one subject for two verbs, and each closing reference governs its group from the end: a split there could cut a reference from a statement that it supports (M4).

Longitud, `edit`: original 115 palabras, reescritura 112 palabras, razón 0,97.

### Restructure depth (112 words)

> Construido; en producción desde el 2026-04-20: videoconsulta para las consultas de atención primaria, que sustituyó a la consulta telefónica programada; la sala de espera virtual de la que depende la videoconsulta, mantenida por el equipo de plataforma. La consulta telefónica se mantiene hasta el 2027-03-31, incluido, para los dos centros que todavía no tienen cámaras y después se retira (DR-18). La videoconsulta admite como máximo 4 participantes. La grabación de las consultas, controlada por el indicador `video.grabacion`, se probó en preproducción el 2026-05-12, pero no está activada porque falta el informe de protección de datos. El informe está previsto para el segundo trimestre de 2027 y depende de la revisión jurídica (RM-63).

At `restructure` depth the cell goes through cell mode; [passage E](#passage-e-cell-mode) shows the procedure step by step.

- **The status group.** Its two items under a nested lead are a short group, so the group stays in one sentence, exactly as worded: form 2 of [M4](meaning-protection.md#m4-keep-the-force-and-the-status). The lead ends at the end of its sentence. The column header already names the segment («Estado y notas»), so the status gets no «Estado:» label, and the cell gets no other label.
- **Order.** The other sentences take the fixed order of a status cell ([text types](text-types.md#roadmap-status-report-changelog-decision-record)): after the status and what it covers, the exception (the telephone consultation that stays for two centers until 2027-03-31), the condition (the limit of 4 participants), and what is not done (the recording that is not active, with its reason, and the plan for the report that it waits for). No sentence after the first has a lead, as in the original, so no statement moved into or out of the scope of «Construido;».
- **What the new order implies.** «La consulta telefónica» now follows «la consulta telefónica programada» directly; it names the same service as in the original, where that was the only telephone consultation of the cell. «El informe» still follows the sentence that introduces «el informe de protección de datos». No sentence gains a time order or a cause, and RM-63 and DR-18 stay with their groups.
- **Words.** Each sentence keeps the words of the `edit` version.

`integrity.py` passes on both versions with no warning, and `sweep.py --with-logic` lists no candidate on either.

### Hallazgos

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 1 | P3 | critical | «la sala de espera virtual de la que depende la videoconsulta, mantenida por el equipo de plataforma» | Una aposición con dos candidatos: «mantenida» concuerda con «la sala de espera virtual» y con «la videoconsulta»; de la lectura depende quién mantiene cada componente | Se mantiene en las dos versiones; Q1 |

Hallazgos menores aplicados en el texto: L1, 1 (`edit` y `restructure`); C6, 1 (`restructure`). Filas representativas:

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 2 | L1 | minor | La segunda oración de la celda, cuatro afirmaciones unidas por «, y» | Afirmaciones independientes, con sujetos distintos, en una oración | Oraciones en la misma celda, sin palabras añadidas |
| 3 | C6 | minor | La celda entera | La información no sigue el orden de una celda de estado | `restructure`: el estado y lo que cubre; la excepción; la condición; lo que no está activado, con su motivo y lo que espera |

### Preguntas abiertas para el propietario

1. **Q1 (critical, ambiguity).** Fila «Videoconsulta», columna «Estado y notas»: «la sala de espera virtual de la que depende la videoconsulta, mantenida por el equipo de plataforma». Lectura A: el equipo de plataforma mantiene la sala de espera virtual. Lectura B: el equipo de plataforma mantiene la videoconsulta. Depende de la respuesta: a qué equipo se dirige una incidencia de cada componente. Redacción para A: «la sala de espera virtual, mantenida por el equipo de plataforma, de la que depende la videoconsulta». Redacción para B: «la sala de espera virtual de la que depende la videoconsulta. El equipo de plataforma mantiene la videoconsulta», con la nueva oración fuera del alcance de «Construido;».

Longitud, `restructure`: original 115 palabras, reescritura 112 palabras, razón 0,97; sin orientación añadida; nada repetido.

Estado: profundidad `restructure`, modo celda, con la versión `edit` para comparar; comprobado por el autor de la reescritura con las reglas P, C, L y M1 a M6 de Español Técnico Preciso; contenido protegido comparado con `integrity.py` en las dos versiones (correcto, sin avisos: 1 fragmento de código, 5 números y 2 referencias, presentes y sin cambios); comprobación independiente (M7) y lectura en frío aún no hechas. Texto asistido por IA: una persona que conozca el tema debe revisarlo antes de usarlo.

---

## Passage E: cell mode

Two cells of the operations register of a bank, rewritten at `restructure` depth in [cell mode](coherence-rules.md#cell-mode). The table structure, the row names, and the column headers are protected. «Especificado», «construido», «desactivado», «en producción», and «previsto» are status words of the house rules. The owner recorded one fact about the register:

| # | Responde a | Unidad | Tipo | Hecho | Fuente |
|---|---|---|---|---|---|
| F1 | Una pregunta anterior sobre el alcance de las palabras de estado | Columna «Estado y notas» de todo el registro | reading | En la columna «Estado y notas», una palabra de estado seguida de punto y coma rige las demás palabras de estado de la misma oración y lo que cada una rige. Ninguna palabra de estado rige más allá del final de su oración. | Respuesta del propietario, 2026-11-30 |

### Status cell: original (105 words)

Row «Transferencias inmediatas», column «Estado y notas»:

> Los importes superiores a 15 000 EUR no se admiten (se envían como transferencia ordinaria). Especificado (DS-14); en producción desde el 2026-02-23: envío de transferencias inmediatas desde la banca en línea, que sustituyó al envío diferido de las 17:00; construido y desactivado: envío desde la aplicación móvil controlado por el indicador `pagos.inmediata_app`; límite diario de 30 000 EUR por cliente. Cada transferencia queda retenida si el sistema antifraude la califica como sospechosa, salvo que el beneficiario figure como habitual (DR-30), y la lista de beneficiarios habituales la mantiene solo el ordenante; la devolución automática se está probando en preproducción; sin decidir: si se cobra comisión.

**The leads and their scope.** «Especificado (DS-14);» is the outer lead over the two inner leads, up to the end of its sentence (F1). «En producción desde el 2026-02-23:» ends at the next inner lead. «Construido y desactivado:» ends at the end of the sentence, or at the semicolon before «límite»: the punctuation permits both readings, so that boundary is Q1. «Sin decidir:» governs up to the end of the cell. The first sentence, and the third sentence up to «sin decidir:», are under no lead. «(DR-30)» closes the clause before it, and it cannot govern the clause that comes after it.

### Status cell: cell mode (106 words)

> Especificado (DS-14); en producción desde el 2026-02-23: envío de transferencias inmediatas desde la banca en línea, que sustituyó al envío diferido de las 17:00. Especificado (DS-14); construido y desactivado: envío desde la aplicación móvil controlado por el indicador `pagos.inmediata_app`; límite diario de 30 000 EUR por cliente. La devolución automática se está probando en preproducción. Cada transferencia queda retenida si el sistema antifraude la califica como sospechosa, salvo que el beneficiario figure como habitual (DR-30). La lista de beneficiarios habituales la mantiene solo el ordenante. Los importes superiores a 15 000 EUR no se admiten (se envían como transferencia ordinaria). Sin decidir: si se cobra comisión.

- **Order.** The statuses come first (the two specified groups, then the test in progress), then the condition and its exception (the retention, the list of habitual payees), then what is not included (amounts over 15 000 EUR), then what is not done («Sin decidir:»). DR-30 stays beside the statement that it supports.
- **The nested lead** takes form 1 of M4: each inner group is a sentence that starts with the outer lead and its own inner lead. Form 1 also keeps the moved sentences outside «Especificado (DS-14)»: each governed sentence carries its lead, so a sentence without one is under none. With form 3, nothing would close the outer group before the sentence on the test in progress.
- **The uncertain boundary.** The group of «construido y desactivado:» stays in one sentence, exactly as worded, with its semicolon. The rest of the cell is segmented.
- **The split at «, y»** gives two statements that each had their subject, so no word was added. «La lista de beneficiarios habituales la mantiene solo el ordenante» keeps its order: the known element first, taken up by the clitic «la», and the subject at the end ([C4](coherence-rules.md#c4-from-the-known-to-the-new)); «solo» stays on «el ordenante». «Salvo que … figure» keeps its subjunctive, and «la califica» keeps its one antecedent: the condition is about «cada transferencia», the subject of its own clause, which stays retained if the system rates it as suspicious. The feminine nouns of the sentence that now comes before («la devolución automática», «preproducción») were read and do not change that.
- **A status in progress.** «Se está probando» states work in progress (L4) and keeps its form. It moved into the status part of the cell with no lead, as it was in the original.
- **A fragment that stays a fragment.** «Sin decidir: si se cobra comisión.» has one reading. A completion such as «No se cobra comisión.» would turn an open point into a fact (M3).

### History cell: original (83 words)

Row «Política de conservación de grabaciones», column «Historial»:

> Próxima revisión prevista para el 2027-03-09. Modificada el 2026-07-14 (DR-29): plazo de conservación de las grabaciones de llamadas ampliado de 6 a 12 meses a petición del área de cumplimiento normativo, el cambio se aplica a las grabaciones hechas a partir de esa fecha; en vigor desde el 2026-04-01; aprobada el 2026-03-09 (DR-25); revisada el 2026-02-16: alcance limitado a las llamadas con clientes, llamadas internas excluidas (siguen la política de comunicaciones internas, PC-4); redactada el 2025-12-02 por el equipo de atención al cliente.

**The leads and their scope.** F1 covers the column «Estado y notas» only, so «en vigor desde el 2026-04-01;» governs nothing after its semicolon. Each dated entry is a lead. The participles «modificada», «aprobada», «revisada», and «redactada» agree with «política», the subject of the row. «Modificada el 2026-07-14 (DR-29):» ends at the next entry, «en vigor desde»: 2026-04-01 comes before the amendment of 2026-07-14, so «en vigor desde el 2026-04-01» is not part of the amendment, and the semicolon before it closes that entry. Whether it belongs to the approval is a question of grouping, not a boundary of a lead. «Revisada el 2026-02-16:» ends at «redactada». Every end is visible, so no boundary is uncertain. «Esa fecha» has two candidates: the date of its own entry, 2026-07-14, and the date of the sentence before, 2027-03-09. That is Q2.

### History cell: cell mode (83 words)

> Próxima revisión prevista para el 2027-03-09. Modificada el 2026-07-14 (DR-29): plazo de conservación de las grabaciones de llamadas ampliado de 6 a 12 meses a petición del área de cumplimiento normativo, el cambio se aplica a las grabaciones hechas a partir de esa fecha. En vigor desde el 2026-04-01. Aprobada el 2026-03-09 (DR-25). Revisada el 2026-02-16: alcance limitado a las llamadas con clientes, llamadas internas excluidas (siguen la política de comunicaciones internas, PC-4). Redactada el 2025-12-02 por el equipo de atención al cliente.

- **Order.** The cell keeps its order: newest first, the planned review included, which is a consistent date order. The default order of a history cell puts a plan after the entries ([text types](text-types.md#roadmap-status-report-changelog-decision-record)), but that move would leave «esa fecha» one candidate, the date of its own entry, and pick a reading that the original leaves open (M5). The plan stays first until Q2 is answered. Each semicolon that closed an entry became a full stop: the same boundary, so no statement changed its lead.
- **The amendment** stays in one sentence, form 2 of M4: a group of two statements is short, and «esa fecha» stays in the sentence that holds the date of its entry. Form 3 would put «esa fecha» in a sentence without a date, where it could point to any date of the cell (P3). The comma between its two clauses stays as the original has it. The sentence has 38 words; it is a group that M4 keeps together, so the signal for a long sentence in a cell does not apply to it.
- **Fragments that stay fragments.** «Próxima revisión prevista para el 2027-03-09.», «En vigor desde el 2026-04-01.», and «Aprobada el 2026-03-09 (DR-25).» each have one reading, and no split left them without a subject (P7).
- **What was not added.** No «porque» for «(siguen la política de comunicaciones internas, PC-4)»: the parentheses do not state a cause in words (M3). No frame with a count such as «Historial (cinco entradas):»: whether «en vigor desde el 2026-04-01» is an entry or the state that the approval started is a grouping that the cell does not settle (C6).
- **A cell signal that stays.** The cell kept its order, and its sentences are the entries of the old chain, so it reads as a cell that was only re-punctuated. The cause: the one move that its kind asks for waits for Q2, and each sentence is a dated entry with its own lead, with one reading.

`integrity.py` passes on both cells with no warning; it reports DS-14 as repeated once, in the repeated outer lead. `sweep.py --with-logic` lists seven candidates in the status cell and none in the history cell. The seven come from the alignment: a cell in cell mode changes both its punctuation and its order, so the units of the sweep do not line up with the statements, and a word shows on the original side of one unit and on the rewrite side of another. Each marked word («controlado», «solo», «desde», «cada», «si», «salvo») is in the rewrite of the same cell, unchanged. The history cell kept its order, so its units line up. The independent check reads each cell as a whole ([scripts](../scripts/README.md#known-limits)).

### Hallazgos

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 1 | P5, M4 | critical | «construido y desactivado: …; límite diario de 30 000 EUR por cliente» | El final del alcance del *lead* (elemento rector) tiene dos lecturas | Se mantiene como está; Q1 |
| 2 | P3 | critical | «el cambio se aplica a las grabaciones hechas a partir de esa fecha» | «Esa fecha» tiene dos candidatos: el 2026-07-14 y el 2027-03-09 | Se mantiene, y la próxima revisión sigue al principio de la celda; Q2 |

Hallazgos menores aplicados en el texto: C6, 2 (las dos celdas, en modo celda).

### Preguntas abiertas para el propietario

1. **Q1 (critical, ambiguity).** Fila «Transferencias inmediatas», columna «Estado y notas»: «construido y desactivado: envío desde la aplicación móvil controlado por el indicador `pagos.inmediata_app`; límite diario de 30 000 EUR por cliente». Lectura A: el límite pertenece al envío desde la aplicación móvil, y está construido y desactivado con él. Lectura B: el límite es un elemento aparte, solo bajo «Especificado (DS-14)», y la celda no le da un estado propio. Depende de la respuesta: si el límite, que es un valor y un control contra el fraude, está construido, y si el indicador `pagos.inmediata_app` lo activa. Redacción para A: «Especificado (DS-14); construido y desactivado: envío desde la aplicación móvil controlado por el indicador `pagos.inmediata_app`, con un límite diario de 30 000 EUR por cliente». Redacción para B: «Especificado (DS-14): límite diario de 30 000 EUR por cliente».
2. **Q2 (critical, ambiguity).** Fila «Política de conservación de grabaciones», columna «Historial»: «el cambio se aplica a las grabaciones hechas a partir de esa fecha». Lectura A: «esa fecha» es el 2026-07-14, la fecha de la modificación. Lectura B: «esa fecha» es el 2027-03-09, la fecha de la próxima revisión. Depende de la respuesta: qué grabaciones se conservan 12 meses y cuáles 6. Redacción para A: «el cambio se aplica a las grabaciones hechas a partir del 2026-07-14». Redacción para B: «el cambio se aplica a las grabaciones hechas a partir del 2027-03-09». Con cualquiera de las dos, la próxima revisión puede ir al final de la celda, después de las entradas.

Longitud, celda de estado: original 105 palabras, reescritura 106 palabras, razón 1,01; sin orientación añadida; *lead* repetido: 2 palabras («Especificado (DS-14);»). Celda de historial: original 83 palabras, reescritura 83 palabras, razón 1,00; sin orientación añadida; nada repetido. Señales de celda: fuera del grupo que M4 mantiene junto, ninguna oración pasa de unas 35 palabras; ninguna celda crece más de un 15 %; la celda de historial solo cambió la puntuación, porque su único cambio de orden espera a Q2.

Estado: profundidad `restructure`, modo celda, con el hecho del propietario F1; comprobado por el autor de la reescritura con las reglas P, C, L y M1 a M6 de Español Técnico Preciso; contenido protegido comparado con `integrity.py` en las dos celdas (correcto, sin avisos: 5 referencias, 1 fragmento de código y 13 números, presentes y sin cambios; DS-14 se repite una vez); comprobación independiente (M7) y lectura en frío aún no hechas. Texto asistido por IA: una persona que conozca el tema debe revisarlo antes de usarlo.

---

## Passage F: a second pass with the owner's facts

One cell of the services register of a city council, row «Cita previa», column «Estado y notas», at `restructure` depth in cell mode. «Construido», «en producción», and «previsto» are status words of the house rules. The owner gave access to the decision records, the roadmap, and the changelog.

### Original (56 words)

> Construido; en producción desde el 2026-01-19: cita previa en la sede electrónica, que sustituyó a la cita por correo electrónico; recordatorio por SMS. Previsto: cita previa desde la aplicación móvil, después de la migración a la PAU. La cita telefónica se mantiene para el servicio de padrón hasta que el centro de llamadas termine su migración.

### First pass

The cell is already in the order of its kind, and each statement has its subject, so the first pass changed no word. The two items under «Construido; en producción desde el 2026-01-19:» are parallel noun phrases under one lead: one statement with an enumeration, which stays a list. «Su» has three possible owners in its sentence, and agreement selects none of them, because «su» agrees with the thing owned, not with the owner (P3). The writer recorded two questions:

1. **Q1 (major, ambiguity).** Fila «Cita previa», columna «Estado y notas»: «hasta que el centro de llamadas termine su migración». Lectura A: «su migración» es la migración del centro de llamadas. Lectura B: «su migración» es la migración del servicio de padrón. Lectura C: «su migración» es la migración de la cita telefónica. Depende de la respuesta: qué hecho pone fin a la cita telefónica del padrón. Redacción para A: «hasta que el centro de llamadas termine la migración del centro de llamadas». Redacción para B: «hasta que el centro de llamadas termine la migración del servicio de padrón». Redacción para C: «hasta que el centro de llamadas termine la migración de la cita telefónica».
2. **Q2 (major, term question).** Fila «Cita previa», columna «Estado y notas»: «PAU» y «la migración a la PAU». ¿Qué significa «PAU», y qué elemento de la hoja de ruta es «la migración a la PAU»? Entradas del glosario: «PAU: [expansión]»; «migración a la PAU: [elemento de la hoja de ruta]».

### The facts file

Before the questions went to the owner, the writer searched the owner's sources.

| # | Responde a | Unidad | Tipo | Hecho | Fuente |
|---|---|---|---|---|---|
| F1 | Q1 | Fila «Cita previa», columna «Estado y notas» | reading | «Su migración» es la migración del servicio de padrón. | `decisiones/DR-44.md`: «La cita telefónica del servicio de padrón se mantiene hasta que el centro de llamadas termine la migración del servicio de padrón a la nueva agenda.» |
| F2 | Q2 | La misma celda | term | «PAU» significa «plataforma de autenticación unificada». «La migración a la PAU» de esta celda es el elemento RM-71 de la hoja de ruta. | `hoja-de-ruta/RM-71.md`: «RM-71: migración a la plataforma de autenticación unificada (PAU). La cita previa desde la aplicación móvil empieza después de RM-71.» |
| F3 | — (hallado al buscar la respuesta a Q1) | La misma celda | correction | La última oración no está al día: la migración del servicio de padrón terminó el 2026-09-30, y la cita telefónica del padrón se retiró el 2026-10-05. | `CHANGELOG.md`: «2026-10-05: retirada la cita telefónica del padrón; migración del servicio de padrón terminada el 2026-09-30.» |

### Second pass (65 words)

> Construido; en producción desde el 2026-01-19: cita previa en la sede electrónica, que sustituyó a la cita por correo electrónico; recordatorio por SMS. Previsto: cita previa desde la aplicación móvil, después de la migración (RM-71) a la PAU (plataforma de autenticación unificada). La cita telefónica se mantiene para el servicio de padrón hasta que el centro de llamadas termine la migración del servicio de padrón.

- **F1, a reading,** is applied by repeating the noun that the fact names. The change settles that one point and no other: «hasta que … termine» keeps its subjunctive, the sentence keeps its «se» form, and the destination that DR-44 names («a la nueva agenda») stays out.
- **F2, a term,** gives two glosses at the first use in the cell, in the words of the fact: «(RM-71)» after «la migración», the item that the fact names, and «(plataforma de autenticación unificada)» after «PAU». Each gloss stands next to the name that it glosses, so the reference cannot be read as the identifier of the platform. The source of F2 states that the booking from the mobile app starts after RM-71, so the reference adds no statement: the cell already says that the booking comes after the migration. The glosses bring in no term that is not defined. «La PAU» keeps its feminine article, the gender of «plataforma».
- **F3, a correction,** is not applied: the cell still says «se mantiene». The delivery lists it for the owner, who changes the register.
- **The `--expected` file** authorizes the reference that F2 brings into the cell:

```
# F2: la migración a la PAU de la que depende la cita previa desde la aplicación móvil es RM-71
+ RM-71
```

Without the file, `integrity.py` fails on the added reference RM-71. With it, the script reports RM-71 as authorized and passes with one warning, the document length (ratio 1.16, above 1.10), which the length line explains. `sweep.py --with-logic` lists no candidate. The independent check reads the change at «su» against F1 and the glosses against F2, and confirms that the last sentence was not updated (F3).

### Hallazgos y correcciones

| # | Regla | Gravedad | Original | Problema | Reescritura o resolución |
|---|---|---|---|---|---|
| 1 | P3 | major | «hasta que el centro de llamadas termine su migración» | «Su» tiene tres candidatos | «hasta que el centro de llamadas termine la migración del servicio de padrón» (F1) |
| 2 | P6, C2 | major | «después de la migración a la PAU» | Una sigla y un nombre sin presentar | «después de la migración (RM-71) a la PAU (plataforma de autenticación unificada)» (F2) |
| 3 | P4, P8 | major | «La cita telefónica se mantiene para el servicio de padrón hasta que …» | Un estado que no está al día (F3) | Se mantiene; corrección F3 |

### Adiciones al glosario y preguntas de término

- «PAU»: plataforma de autenticación unificada (F2).
- «migración a la PAU»: elemento RM-71 de la hoja de ruta (F2).

Preguntas abiertas para el propietario: ninguna; F1 y F2 responden a Q1 y Q2.

### Correcciones para el propietario

- **F3.** Última oración: «La cita telefónica se mantiene para el servicio de padrón hasta que el centro de llamadas termine su migración». El registro de cambios dice que la cita telefónica del padrón se retiró el 2026-10-05. Redacción lista: «La cita telefónica del servicio de padrón se retiró el 2026-10-05; la migración del servicio de padrón terminó el 2026-09-30».

Longitud: original 56 palabras, reescritura 65 palabras, razón 1,16; sin las glosas (5 palabras), 60 palabras, razón 1,07; nombre repetido: 4 palabras («la migración del servicio de padrón» por «su migración»). Señales de celda: la celda crece más de un 15 %, y las causas son las glosas y el nombre repetido.

Estado: profundidad `restructure`, modo celda, segunda pasada con los hechos del propietario F1 a F3 (F1 y F2 aplicados; F3, una corrección, no aplicado); comprobado por el autor de la reescritura con las reglas P, C, L y M1 a M6 de Español Técnico Preciso; contenido protegido comparado con `integrity.py` y el archivo `--expected` (correcto, con un aviso de longitud que explica la línea de longitud; RM-71, autorizado por F2); comprobación independiente (M7) y lectura en frío aún no hechas. Texto asistido por IA: una persona que conozca el tema debe revisarlo antes de usarlo.

---

## What to take from this example

- **A precise rewrite is not always a long one.** Passage A kept its length (ratio 0.98), and its value is in the seven open questions that the original hid; four of them come from Spanish forms: a lowercase «puede», a «no puede», a «su», and a «se» form.
- **The over-corrected versions changed the meaning, longer or shorter.** Passage A's version grew by 17% and broke M2 to M5; passage B's version is 19% shorter and lost the argument, the scope of the claim, and a limit.
- **A rewrite applies a term and lists a correction.** Passage B replaces three figures of speech with the owner's plain wording (term facts), and keeps the three claims that the owner's other facts support or correct: those facts go to the owner as corrections, with the wording ready to apply, and each claim keeps its finding. Where the owner gave no plain wording («dejar de trabajar a ciegas»), the metaphor stays and becomes a question.
- **Growth needs a stated reason; the ratio is not a target.** Passage C grew by its orientation sentence, and passage F by its glosses and a repeated name; each length line states the cause, and a reviewer can check it.
- **The findings table holds what the owner must see.** Critical and major findings, changes from the owner's facts, corrections, and open questions are rows; the minor findings are counts with a representative row.
- **Depth decides what a rewrite can do for coherence.** At `edit` depth, passage C only gets findings with a proposed order; at `restructure` depth, the paragraph gets its thread, and the second length ratio shows that the content did not grow.
- **The inside of a protected cell is text.** Passage D keeps the table and becomes readable inside its cell: the status group stays in one sentence under its lead, and the other statements follow in the order of a status cell, with no label added; at `edit` depth, no lead is repeated.
- **One uncertain boundary does not hold back a cell.** In passage E, the one group whose scope has two readings stays as worded with its open question, and the rest of the status cell gets one statement in each sentence, in the order of its kind, for two repeated words.
- **A reorder that would pick a reading waits.** In the history cell of passage E, the plan stays at the start of the cell until the owner says which date «esa fecha» is, and the delivery states why the cell kept its order.
- **An open question is often answered in the owner's sources.** In passage F, two recorded facts settle two questions, each change cites the fact that it applies, and the third fact, a correction, goes to the owner, not into the text.
- **The scripts give evidence, not verdicts.** `integrity.py` passed on every pair, with an `--expected` file where a fact added an item, and each status line reports its warnings; each sweep candidate was read and explained; the readings of «puede», «no puede», «su», «esa fecha», the apposition, and the «se» forms came from reading, not from a script.
- **Nothing is called compliant.** Each delivery ends with what was checked and what was not.
