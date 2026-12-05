# Example: procedure rewrite

A worked review in mode 2. The source is a page from the maintenance manual of a fictional machine tool: one procedure with a warning and two notes, plus one descriptive paragraph. The user writes in Spanish, so the report is in Spanish. The headings of this file are in English for the reader of the skill.

Use it to calibrate three things: how fine the findings are, how the rewrite stays inside the facts of the source, and what goes to the author as a question.

---

## The request

> Revisa esta página del manual y pásala a español técnico simplificado. Usamos el infinitivo en las instrucciones. No tenemos glosario.

## The source text

```
SUSTITUCION DEL FILTRO DE LA BOMBA

Atención: antes de proceder a la realización de cualquier trabajo deberá
haberse desconectado la alimentación eléctrica del equipo, ya que existe
riesgo de descarga.

1. Una vez que se haya detenido la bomba, cerrar la válvula de entrada (V1)
   y esperar a que la presión haya bajado a cero; a continuación se retirarán
   los cuatro tornillos de la tapa del alojamiento del filtro de la bomba de
   refrigerante usando la llave de 10 mm.
2. Remover el cartucho y chequear el estado del alojamiento, limpiándolo si
   fuese necesario.
   Nota: el elemento filtrante usado es considerado residuo peligroso,
   debiendo ser desechado conforme a la normativa vigente.
3. Colocar junta nueva y montar tapa, apretando los tornillos a 12Nm.
   Nota: apretar los tornillos en cruz.
4. Abre la válvula y pon en marcha la bomba verificando que no existan
   pérdidas.

DESCRIPCION

La bomba de refrigerante, que es accionada por un motor eléctrico de 0.75 kW
y que se encuentra ubicada en la parte inferior del depósito, impulsa el
fluido refrigerante hacia el cabezal pasando por el filtro, siendo este el
encargado de la retención de las partículas metálicas que han sido generadas
durante el mecanizado, por lo que el elemento filtrante deberá ser sustituido
cada 500 horas o cuando el indicador de obstrucción se haya puesto en rojo.
```

---

## The report

### Ajustes

Forma de instrucción: infinitivo. Variedad: español neutro internacional. Signo decimal: coma. Glosario: no existe. Se entrega una lista de términos. Etiquetas de seguridad: ADVERTENCIA, PRECAUCIÓN, NOTA (esquema por defecto).

### Resumen

27 hallazgos. Por familia de la regla principal: palabras 4, grupos nominales 1, verbos 10, oraciones 1, procedimientos 4, texto descriptivo 2, mensajes de seguridad 3, puntuación y números 2.

### Hallazgos

| N.º | Regla | Original | Problema | Reescritura |
|---|---|---|---|---|
| 1 | 8.2 | «SUSTITUCION», «DESCRIPCION» | Faltan las tildes en las mayúsculas. | «Sustitución», «Descripción» |
| 2 | 7.1 | «Atención:» | «Atención» no pertenece al esquema de etiquetas del proyecto. El riesgo afecta a las personas. | «ADVERTENCIA:» |
| 3 | 7.2, 3.7, 3.2 | «antes de proceder a la realización de cualquier trabajo deberá haberse desconectado la alimentación» | La orden no está al principio. Verbo vacío, nominalización y tiempo compuesto. | «Desconectar la alimentación eléctrica del equipo antes de iniciar el trabajo.» |
| 4 | 7.3 | «ya que existe riesgo de descarga» | El mensaje nombra el riesgo, pero no su consecuencia. | «La descarga eléctrica puede causar lesiones graves o la muerte.» Ver la pregunta 1. |
| 5 | 5.1, 5.2, 8.1 | Paso 1 completo | 48 palabras, tres instrucciones, una condición y un punto y coma. El límite es de 25 palabras y una instrucción. | Pasos 1 a 4. |
| 6 | 3.4, 3.2 | «Una vez que se haya detenido la bomba» | Subjuntivo en tiempo compuesto. | «Comprobar que la bomba de refrigerante está detenida.» |
| 7 | 3.4, 3.2 | «esperar a que la presión haya bajado a cero» | Subjuntivo en tiempo compuesto. | «Esperar hasta que la presión baje a cero.» Subjuntivo presente tolerado. Ver la excepción 1. |
| 8 | 3.6 | «se retirarán los cuatro tornillos» | Instrucción disfrazada con «se» y futuro. | «Retirar los cuatro tornillos» |
| 9 | 2.1 | «los cuatro tornillos de la tapa del alojamiento del filtro de la bomba de refrigerante» | Grupo nominal con seis nombres. El límite es de tres. | «los cuatro tornillos de la tapa del filtro» |
| 10 | 3.5 | «usando la llave de 10 mm» | Gerundio de modo. Es correcto en español, pero este conjunto de reglas no admite gerundios. | «con la llave de 10 mm» |
| 11 | 1.5 | «Remover», «chequear» | Verbos distintos de los verbos preferentes. «Remover» no es un error: se elige «retirar» porque «remover» tiene un segundo significado. | «Retirar», «Inspeccionar» |
| 12 | 1.1 | «cartucho», «elemento filtrante», «filtro» | Tres nombres. El lector no sabe si son una pieza o dos. | «filtro» para el conjunto y «cartucho filtrante» para la pieza sustituible. Ver la pregunta 2. |
| 13 | 3.5, 3.4, 4.5 | «limpiándolo si fuese necesario» | Gerundio, subjuntivo imperfecto y pronombre sin referente claro. La condición no tiene criterio. | «Si el alojamiento del filtro está sucio, limpiar el alojamiento del filtro.» Ver la pregunta 3. |
| 14 | 5.6, 3.6, 3.5 | «Nota: el elemento filtrante usado es considerado residuo peligroso, debiendo ser desechado conforme a la normativa vigente.» | La nota contiene una instrucción. Pasiva y gerundio. | La instrucción pasa al paso 6. La nota conserva solo la información. |
| 15 | 4.2, 5.2 | «Colocar junta nueva y montar tapa» | Faltan los artículos. Dos instrucciones en una oración. | «Instalar una junta nueva.» «Instalar la tapa del filtro.» |
| 16 | 3.5, 8.4 | «apretando los tornillos a 12Nm» | Gerundio. Falta un espacio antes del símbolo de la unidad y un punto o un espacio entre «N» y «m». | «Apretar los cuatro tornillos en cruz a 12 N·m.» |
| 17 | 5.6 | «Nota: apretar los tornillos en cruz.» | La nota es una instrucción. | La instrucción pasa al paso 11. La nota desaparece. |
| 18 | 5.3, 3.8 | «Abre», «pon en marcha» | Tuteo. La forma de instrucción cambia dentro del procedimiento. | «Abrir», «Arrancar» |
| 19 | 3.5, 3.4, 1.5 | «verificando que no existan pérdidas» | Gerundio y subjuntivo. «Verificar» y «pérdidas» no son los términos elegidos. | «Comprobar que no hay fugas.» |
| 20 | 6.1 | Párrafo descriptivo completo | Una sola oración de 76 palabras. El límite es de 30. | Cinco oraciones. La más larga tiene 11 palabras. |
| 21 | 3.6 | «es accionada por un motor eléctrico» | Pasiva con agente. | «Un motor eléctrico de 0,75 kW acciona la bomba de refrigerante.» |
| 22 | 8.4 | «0.75 kW» | El signo decimal no es el del proyecto. | «0,75 kW» |
| 23 | 1.4 | «se encuentra ubicada en» | Expresión larga. | «está en» |
| 24 | 1.1 | «fluido refrigerante», «refrigerante» | Dos nombres para una cosa. | «refrigerante» |
| 25 | 3.5 | «pasando por el filtro», «siendo este el encargado de» | Dos gerundios. El segundo solo enlaza oraciones, y la Guía panhispánica desaconseja este uso. | «El refrigerante pasa por el filtro antes de llegar al cabezal.» |
| 26 | 3.7, 3.2 | «la retención de las partículas metálicas que han sido generadas durante el mecanizado» | Nominalización. Pasiva en tiempo compuesto. | «El filtro retiene las partículas metálicas que produce el mecanizado.» |
| 27 | 6.5, 3.6, 3.4 | «deberá ser sustituido cada 500 horas o cuando el indicador de obstrucción se haya puesto en rojo» | Instrucción de mantenimiento dentro del texto descriptivo. Pasiva. Subjuntivo en tiempo compuesto. | Sale de la descripción y pasa al plan de mantenimiento: «Sustituir el cartucho filtrante cada 500 horas.» «Si el indicador de obstrucción está en rojo, sustituir el cartucho filtrante.» Ver la pregunta 7. |

### Texto reescrito

```
Sustitución del filtro de la bomba de refrigerante

ADVERTENCIA: Desconectar la alimentación eléctrica del equipo antes de
iniciar el trabajo. La descarga eléctrica puede causar lesiones graves o
la muerte.

1. Comprobar que la bomba de refrigerante está detenida.
2. Cerrar la válvula de entrada (V1).
3. Esperar hasta que la presión baje a cero.
4. Retirar los cuatro tornillos de la tapa del filtro con la llave de 10 mm.
5. Retirar el cartucho filtrante.

NOTA: El cartucho filtrante usado es un residuo peligroso.

6. Desechar el cartucho filtrante según la normativa vigente.
7. Inspeccionar el alojamiento del filtro.
8. Si el alojamiento del filtro está sucio, limpiar el alojamiento del
   filtro.
9. Instalar una junta nueva.
10. Instalar la tapa del filtro.
11. Apretar los cuatro tornillos en cruz a 12 N·m.
12. Abrir la válvula de entrada (V1).
13. Arrancar la bomba de refrigerante.
14. Comprobar que no hay fugas.

Descripción

La bomba de refrigerante impulsa el refrigerante hacia el cabezal. La bomba
de refrigerante está en la parte inferior del depósito. Un motor eléctrico
de 0,75 kW acciona la bomba de refrigerante. El refrigerante pasa por el
filtro antes de llegar al cabezal. El filtro retiene las partículas
metálicas que produce el mecanizado.
```

### Texto para el plan de mantenimiento

El criterio de sustitución es una instrucción. No forma parte de la descripción (regla 6.5). Va en el plan de mantenimiento:

```
Sustituir el cartucho filtrante cada 500 horas.
Si el indicador de obstrucción está en rojo, sustituir el cartucho filtrante.
```

### Lista de términos

| Término | Tipo | Significado | Sustituye a |
|---|---|---|---|
| bomba de refrigerante | Nombre técnico | Bomba que impulsa el refrigerante hacia el cabezal | bomba |
| refrigerante | Nombre técnico | Líquido que la bomba impulsa | fluido refrigerante |
| filtro | Nombre técnico | Conjunto que retiene las partículas metálicas | (ninguno) |
| cartucho filtrante | Nombre técnico | Pieza sustituible del filtro | cartucho, elemento filtrante |
| alojamiento del filtro | Nombre técnico | Parte del filtro que contiene el cartucho filtrante | alojamiento |
| tapa del filtro | Nombre técnico | Tapa que cierra el alojamiento del filtro | tapa del alojamiento del filtro |
| fuga | Nombre técnico | Salida de refrigerante por un punto no previsto | pérdida |
| retirar | Verbo | Separar una pieza del lugar donde está instalada | remover |
| instalar | Verbo | Situar una pieza en su posición de trabajo | colocar, montar (para la junta y la tapa) |
| comprobar | Verbo | Confirmar que una condición es cierta | verificar |
| inspeccionar | Verbo | Observar una pieza para encontrar daños o suciedad | chequear el estado de |
| arrancar | Verbo | Hacer que una máquina empiece a funcionar | poner en marcha |

### Excepciones (regla 9.4)

1. Regla 3.4, paso 3: «hasta que la presión baje a cero». Subjuntivo presente tolerado. La gramática lo exige después de «hasta que», y la reescritura «Comprobar que la presión es cero» elimina la espera. Ver la pregunta 4.

### Preguntas para el autor

1. Advertencia: el original solo dice «riesgo de descarga». La consecuencia «lesiones graves o la muerte» necesita confirmación. Si es posible, indicar la tensión del equipo.
2. ¿«Cartucho» y «elemento filtrante» son la misma pieza? El texto las une en «cartucho filtrante». ¿El término «tapa del filtro» es correcto para la «tapa del alojamiento del filtro»?
3. Paso 8: «si fuese necesario» no da un criterio. El texto usa «está sucio». ¿Cuál es el criterio real?
4. Paso 3: el original no dice dónde se lee la presión. Con un instrumento, el paso puede ser «Comprobar en el manómetro que la presión es cero», sin subjuntivo.
5. El original no indica cuándo se retira la tapa del filtro ni cuándo se conecta de nuevo la alimentación antes del paso 13. No se han añadido pasos.
6. Paso 6: «la normativa vigente» no identifica la norma. Indicar cuál se aplica.
7. La descripción ya no nombra el indicador de obstrucción, porque el original no dice qué significa el color rojo. Si el autor lo confirma, la descripción puede añadir: «El indicador de obstrucción se pone en rojo cuando el cartucho filtrante está obstruido.» Confirmar también en qué documento va el criterio de sustitución.

### Estado

Texto asistido por IA según un conjunto de reglas propio, inspirado en ASD-STE100. No es una norma oficial ni una verificación de conformidad. Una persona cualificada debe revisarlo antes de su uso.

---

## What the example shows

- **The safety message changed label, order, and content.** "Atención" became ADVERTENCIA because the project uses the default scheme and the risk is to people. The command moved to the front. The consequence was made explicit and sent to the author for confirmation.
- **One step became four.** The source step had 48 words, three instructions, and a condition. Each rewritten step has one instruction. The longest has 14 words.
- **Both notes held instructions.** One instruction moved into step 11 and the note disappeared. The other note was split: the action became step 6, and the information stayed as a NOTA placed before that step.
- **One subjunctive survived, on record.** Step 3 keeps "hasta que la presión baje". The exception names the reason and the question that can remove it.
- **"Remover" was reported as a term choice, not as an error.** The DPD position in the word choice guide says it is not censured in this sense. That position comes from a summary, so check the entry before you quote it.
- **The gerunds were reported under rule 3.5.** Finding 10 says that the gerund is correct Spanish. Only the rule set excludes it.
- **The delivery ends with the status line.** It says what the text is and who must review it.
- **The replacement criterion left the description.** The source hid a maintenance instruction in the descriptive paragraph. A rewrite as "Se sustituye cada 500 horas" would have no agent, but it would still be an instruction disguised with "se", so rules 3.6 and 6.5 reject it. The review delivers two instructions for the maintenance schedule instead.
- **No fact was added.** The source skips the removal of the cover and the reconnection of power. The source does not say what the red indicator means. The review asks. It does not write the missing steps or the missing meaning.
- **The paragraph went from 1 sentence to 5.** Topic sentence first, one idea per sentence, the key terms repeated.
