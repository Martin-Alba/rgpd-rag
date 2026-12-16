# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `fallback` · **expected articles hidden (search and agent)**. Generated with `rgpd-rag eval-answers --without-expected`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 10 / 22 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 102 / 0 |
| **Expected article in the initial search (0)** | |
| · cites it | — |
| · “not enough” (false alarm) | — |
| **Expected article not in the initial search (32)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 69% |
| · answered without it (may mislead) | 10 |
| Agent used / found a rule | 24 / 2 |
| Total time, median / max | 27.1 s / 57.3 s |
| Context check, median | 10.8 s |
| Agent, median | 11.8 s |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: no · cited: no · **“not enough”** · 20.3 s

Agent:
- `buscar` consulta: definición de dato personal → RGPD-cons-26, RGPD-cons-2, RGPD-art-1, RGPD-cons-162, RGPD-art-5, RGPD-cons-19
- `buscar` consulta: definición de tratamiento de datos personales → RGPD-art-9, LOPDGDD-art-8, LOPDGDD-art-19, RGPD-cons-19, RGPD-cons-78, RGPD-cons-46
- `buscar` consulta: concepto de dato personal → RGPD-cons-2, RGPD-cons-26, RGPD-art-1, RGPD-cons-4, RGPD-art-5, RGPD-cons-78
- `buscar` consulta: definición de tratamiento de datos personales en la LOPDGDD → LOPDGDD-art-8, LOPDGDD-art-19, LOPDGDD-dt-4, LOPDGDD-art-24, LOPDGDD-art-10, LOPDGDD-art-22
- `buscar` consulta: definición de dato personal en la LOPDGDD → LOPDGDD-da-10, LOPDGDD-art-8, LOPDGDD-da-14, LOPDGDD-art-1, LOPDGDD-art-19, LOPDGDD-df-5
- `leer` ids: ['RGPD-art-1', 'LOPDGDD-art-1'] → RGPD-art-1, LOPDGDD-art-1
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: no · cited: no · **“not enough”** · 16.5 s

Agent:
- `buscar` consulta: principios relativos al tratamiento de datos → RGPD-cons-78, RGPD-cons-39, RGPD-art-25, RGPD-cons-4, RGPD-cons-10, RGPD-cons-2
- `buscar` consulta: principios de tratamiento de datos → RGPD-cons-39, RGPD-cons-78, RGPD-art-25, RGPD-cons-4, RGPD-cons-26, LOPDGDD-art-8
- `buscar` consulta: principios de protección de datos → RGPD-cons-2, RGPD-cons-26, RGPD-cons-78, RGPD-cons-4, RGPD-art-25, RGPD-art-1
- `buscar` consulta: principios de tratamiento de datos RGPD → RGPD-art-25, RGPD-cons-78, RGPD-art-1, RGPD-cons-10, RGPD-cons-4, RGPD-cons-2
- `buscar` consulta: principios de protección de datos RGPD artículo → RGPD-art-1, RGPD-cons-2, RGPD-art-25, RGPD-cons-1, RGPD-cons-4, RGPD-art-47
- `leer` ids: ['RGPD-art-1'] → RGPD-art-1
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · **“not enough”** · 35.0 s

Initial answer discarded: it only cited recitals.

Agent:
- `buscar` consulta: bases de legitimación tratamiento de datos → RGPD-cons-40, RGPD-cons-47, LOPDGDD-art-8, LOPDGDD-art-19, LOPDGDD-art-9, RGPD-cons-46
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → LOPDGDD-art-8 (no encontrados: RGPD-art-6)
- `leer` ids: ['RGPD-art-6'] → nada nuevo (no encontrados: RGPD-art-6)
- `buscar` consulta: bases de legitimación tratamiento de datos personales → RGPD-cons-40, LOPDGDD-art-8, RGPD-cons-47, RGPD-cons-46, LOPDGDD-art-19, RGPD-art-9
- `buscar` consulta: bases de legitimación tratamiento de datos sin consentimiento → RGPD-cons-43, LOPDGDD-art-6, RGPD-cons-40, LOPDGDD-art-9, RGPD-cons-50, RGPD-cons-42
- `buscar` consulta: bases de legitimación tratamiento de datos personales RGPD artículo 6 → LOPDGDD-art-8, RGPD-art-9, LOPDGDD-art-6, RGPD-cons-40, RGPD-art-5, RGPD-art-1
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: no · cited: no · **“not enough”** · 24.3 s

Agent:
- `buscar` consulta: retirada del consentimiento → RGPD-cons-42, RGPD-cons-32, RGPD-art-58, RGPD-cons-65, RGPD-cons-171, LOPDGDD-art-6
- `leer` ids: ['RGPD-art-7', 'LOPDGDD-art-6'] → LOPDGDD-art-6 (no encontrados: RGPD-art-7)
- `leer` ids: ['RGPD-art-6', 'RGPD-art-7'] → RGPD-art-6 (no encontrados: RGPD-art-7)
- `leer` ids: ['RGPD-art-7', 'LOPDGDD-art-6'] → nada nuevo (no encontrados: RGPD-art-7)
- `buscar` consulta: retirar consentimiento → RGPD-cons-32, RGPD-cons-42, RGPD-art-58, RGPD-cons-65, LOPDGDD-art-6, RGPD-cons-171
- `leer` ids: ['RGPD-art-7'] → nada nuevo (no encontrados: RGPD-art-7)
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 31.9 s

Agent:
- `buscar` consulta: categorías especiales de datos salud → RGPD-cons-53, RGPD-cons-54, RGPD-cons-52, LOPDGDD-da-17, LOPDGDD-df-5, RGPD-cons-51
- `buscar` consulta: bases de licitud tratamiento datos de salud → LOPDGDD-da-17, RGPD-cons-54, RGPD-cons-53, RGPD-art-6, LOPDGDD-art-19, RGPD-cons-46
- `leer` ids: ['RGPD-art-9', 'LOPDGDD-da-17'] → LOPDGDD-da-17 (no encontrados: RGPD-art-9)
- `leer` ids: ['RGPD-art-9'] → nada nuevo (no encontrados: RGPD-art-9)
- `buscar` consulta: tratamiento de datos de salud categorías especiales → RGPD-cons-53, RGPD-cons-54, RGPD-cons-52, LOPDGDD-da-17, RGPD-cons-51, LOPDGDD-art-28
- `leer` ids: ['RGPD-art-9'] → nada nuevo (no encontrados: RGPD-art-9)
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: no · cited: no · 31.6 s

> Si los datos se obtienen directamente del interesado, debe informarle de la existencia de la operación de tratamiento y sus fines[RGPD-cons-60 §1]. También debe indicarle si está obligado a facilitar esos datos y qué consecuencias tendría si no lo hace[RGPD-cons-60 §1].
> 
> Si los datos se obtienen de otra fuente, debe facilitar la información en un plazo razonable, dependiendo de las circunstancias[RGPD-cons-61 §1]. En este caso, la información debe incluir la identidad y datos de contacto del responsable y, si existe, del delegado de protección de datos[RGPD-art-14 §2][RGPD-art-14 §3], los fines del tratamiento y su base jurídica[RGPD-art-14 §4], las categorías de datos[RGPD-art-14 §5] y los destinatarios o categorías de destinatarios[RGPD-art-14 §6]. Además, debe informar sobre la fuente de los datos y si provienen de fuentes de acceso público[RGPD-art-14 §14].
> 
> Para garantizar un tratamiento leal y transparente, debe proporcionar información complementaria según el contexto[RGPD-cons-60 §1]. Esto incluye el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-14 §9], los intereses legítimos si el tratamiento se basa en ellos[RGPD-art-14 §10], y la existencia de decisiones automatizadas o elaboración de perfiles, explicando la lógica aplicada y las consecuencias previstas[RGPD-art-14 §15]. También debe informar sobre la existencia de la elaboración de perfiles y sus consecuencias[RGPD-cons-60 §1].
> 
> Es obligatorio informar sobre los derechos del interesado, como el acceso, rectificación, supresión, limitación, oposición y portabilidad[RGPD-art-14 §11], así como el derecho a retirar el consentimiento si este es la base legal[RGPD-art-14 §12] y el derecho a presentar una reclamación ante una autoridad de control[RGPD-art-14 §13]. Si los datos se van a comunicar a un destinatario, debe informar sobre ello en el momento de la primera comunicación[RGPD-cons-61 §1][RGPD-art-14 §19]. Si se prevé un tratamiento ulterior para un fin distinto, debe informar sobre ese nuevo fin antes de que ocurra[RGPD-cons-61 §1][RGPD-art-14 §20].
> 
> Esta información puede transmitirse mediante iconos normalizados que sean fácilmente visibles, inteligibles y legibles mecánicamente[RGPD-cons-60 §1]. No obstante, no está obligado a proporcionar información adicional si los datos no permiten identificar a una persona física, aunque no debe negarse a recibir información que el interesado facilite para ejercer sus derechos[RGPD-cons-57 §1].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: no · cited: no · **“not enough”** · 32.1 s

Agent:
- `buscar` consulta: derecho de acceso plazo respuesta → LOPDGDD-art-13, LOPDGDD-art-64, RGPD-cons-59, RGPD-art-15, LOPDGDD-df-6, LOPDGDD-art-69
- `leer` ids: ['RGPD-art-15', 'LOPDGDD-art-13'] → RGPD-art-15, LOPDGDD-art-13
- `buscar` consulta: plazo de respuesta derecho de acceso → LOPDGDD-art-13, LOPDGDD-art-64, RGPD-cons-59, RGPD-art-15, LOPDGDD-art-65, LOPDGDD-df-6
- `buscar` consulta: plazo de respuesta ejercicio de derechos → RGPD-cons-59, LOPDGDD-art-64, LOPDGDD-art-69, RGPD-cons-137, LOPDGDD-art-12, LOPDGDD-art-65
- `leer` ids: ['LOPDGDD-art-12', 'RGPD-art-12'] → LOPDGDD-art-12 (no encontrados: RGPD-art-12)
- `leer` ids: ['RGPD-art-12'] → nada nuevo (no encontrados: RGPD-art-12)
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: no · cited: no · **“not enough”** · 24.5 s

Agent:
- `buscar` consulta: derecho de supresión → RGPD-cons-66, LOPDGDD-art-94, RGPD-cons-65, RGPD-cons-73, LOPDGDD-art-93, RGPD-art-18
- `buscar` consulta: derecho de supresión RGPD → RGPD-cons-65, RGPD-cons-66, LOPDGDD-art-94, RGPD-cons-73, RGPD-art-16, RGPD-art-58
- `buscar` consulta: derecho de supresión de datos personales → LOPDGDD-art-94, RGPD-cons-65, RGPD-cons-66, RGPD-cons-73, RGPD-art-21, RGPD-art-18
- `buscar` consulta: derecho de supresión de datos personales RGPD artículo 17 → RGPD-cons-65, RGPD-art-16, LOPDGDD-art-94, RGPD-art-19, RGPD-art-21, RGPD-art-18
- `buscar` consulta: derecho de supresión de datos personales RGPD → RGPD-cons-65, RGPD-cons-66, LOPDGDD-art-94, RGPD-cons-73, RGPD-art-16, RGPD-art-21
- `terminar` articulos: ['RGPD-art-17'], falta: No se ha podido localizar el artículo 17 del RGPD en los resultados de búsqueda proporcionados por la herramienta., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se ha podido localizar el artículo 17 del RGPD en los resultados de búsqueda proporcionados por la herramienta. Revisa los artículos recuperados o reformula la pregunta.

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: no · cited: no · **“not enough”** · 22.9 s

Agent:
- `buscar` consulta: derecho a la portabilidad de los datos → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-73, RGPD-cons-68, RGPD-art-45, RGPD-art-15
- `buscar` consulta: derecho a la portabilidad del tratamiento → LOPDGDD-art-4, LOPDGDD-art-95, RGPD-cons-68, RGPD-cons-63, RGPD-art-28, LOPDGDD-da-17
- `buscar` consulta: derecho de portabilidad RGPD → LOPDGDD-art-4, LOPDGDD-art-95, RGPD-cons-73, RGPD-cons-68, RGPD-art-15, RGPD-art-45
- `buscar` consulta: derecho de portabilidad del interesado → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-68, RGPD-art-15, RGPD-art-80, RGPD-art-49
- `buscar` consulta: derecho de portabilidad RGPD artículo → LOPDGDD-art-4, LOPDGDD-art-95, RGPD-art-15, RGPD-art-23, RGPD-art-17, RGPD-art-27
- `buscar` consulta: derecho de portabilidad RGPD → búsqueda repetida
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: no · cited: no · **“not enough”** · 27.9 s

Agent:
- `buscar` consulta: decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-cons-127, RGPD-art-35, LOPDGDD-art-18, RGPD-art-45
- `buscar` consulta: perfilado y decisiones individuales automatizadas → RGPD-cons-71, RGPD-art-4, RGPD-cons-72, LOPDGDD-art-18, RGPD-cons-67, LOPDGDD-art-11
- `buscar` consulta: derecho a intervención humana decisiones automatizadas → RGPD-cons-71, LOPDGDD-art-18, RGPD-cons-73, RGPD-cons-63, RGPD-cons-67, RGPD-cons-142
- `buscar` consulta: procesamiento de datos personales para decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-art-35, LOPDGDD-art-23, RGPD-cons-29, RGPD-art-9
- `buscar` consulta: derechos del interesado decisiones individuales automatizadas → RGPD-cons-71, RGPD-art-15, RGPD-cons-63, LOPDGDD-art-18, RGPD-cons-68, RGPD-art-13
- `buscar` consulta: procesamiento de datos personales para la toma de decisiones individuales automatizadas incluyendo la elaboración de perfiles → RGPD-cons-71, RGPD-art-4, RGPD-cons-72, RGPD-cons-67, RGPD-art-9, RGPD-cons-162
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: no · cited: no · **“not enough”** · 15.9 s

Agent:
- `buscar` consulta: privacidad desde el diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-58, RGPD-cons-2, RGPD-cons-38, RGPD-cons-28
- `buscar` consulta: principios de protección de datos diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-26, RGPD-cons-2, RGPD-art-5, RGPD-cons-58
- `leer` ids: ['RGPD-art-5'] → RGPD-art-5
- `buscar` consulta: privacidad por diseño y por defecto → RGPD-cons-78, RGPD-cons-75, RGPD-cons-4, RGPD-cons-73, RGPD-cons-38, RGPD-cons-50
- `buscar` consulta: obligaciones del responsable diseño y por defecto → RGPD-art-82, RGPD-cons-146, LOPDGDD-art-28, RGPD-cons-74, RGPD-cons-79, RGPD-art-47
- `buscar` consulta: obligaciones de protección de datos por diseño y por defecto → RGPD-cons-78, RGPD-cons-108, LOPDGDD-art-34, RGPD-cons-73, RGPD-cons-109, LOPDGDD-art-28
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: no · cited: no · **“not enough”** · 23.3 s

Agent:
- `buscar` consulta: obligaciones contractuales encargado tratamiento → RGPD-cons-81, LOPDGDD-dt-5, RGPD-art-26, LOPDGDD-art-28, RGPD-cons-146, LOPDGDD-art-29
- `leer` ids: ['RGPD-art-28', 'LOPDGDD-art-28'] → LOPDGDD-art-28 (no encontrados: RGPD-art-28)
- `buscar` consulta: contrato encargado tratamiento obligaciones → LOPDGDD-dt-5, RGPD-cons-81, RGPD-cons-80, LOPDGDD-art-77, LOPDGDD-art-73, RGPD-cons-95
- `leer` ids: ['RGPD-cons-80', 'RGPD-cons-81', 'LOPDGDD-dt-5'] → RGPD-cons-80, RGPD-cons-81, LOPDGDD-dt-5
- `buscar` consulta: obligaciones contrato encargado tratamiento RGPD → RGPD-cons-81, RGPD-art-26, RGPD-art-24, RGPD-art-27, RGPD-cons-80, RGPD-cons-82
- `buscar` consulta: obligaciones del encargado del tratamiento contrato → RGPD-cons-81, LOPDGDD-dt-5, LOPDGDD-art-28, RGPD-cons-82, RGPD-cons-95, RGPD-cons-80
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: no · cited: no · **“not enough”** · 25.4 s

Agent:
- `buscar` consulta: registro de actividades de tratamiento → RGPD-cons-82, LOPDGDD-da-12, LOPDGDD-art-10, RGPD-art-9, LOPDGDD-da-17, LOPDGDD-art-22
- `buscar` consulta: obligación de registro de actividades de tratamiento → RGPD-cons-82, RGPD-cons-89, LOPDGDD-art-28, LOPDGDD-art-22, RGPD-art-24, RGPD-art-9
- `buscar` consulta: obligaciones del responsable del tratamiento registro de actividades → RGPD-cons-82, RGPD-art-24, RGPD-cons-74, LOPDGDD-art-28, RGPD-art-28, RGPD-art-57
- `leer` ids: ['RGPD-art-24', 'RGPD-art-28', 'LOPDGDD-art-28'] → RGPD-art-24, RGPD-art-28, LOPDGDD-art-28
- `buscar` consulta: obligación de registro de actividades de tratamiento artículo → RGPD-cons-82, LOPDGDD-art-28, LOPDGDD-art-22, RGPD-art-24, RGPD-cons-89, LOPDGDD-art-19
- `terminar` articulos: ['RGPD-art-24', 'RGPD-art-28', 'LOPDGDD-art-28'], falta: No se ha encontrado un artículo que establezca explícitamente la obligación de llevar un registro de actividades de tratamiento (el "registro de actividades" suele estar en el artículo 30 del RGPD, pero no apareció en las búsquedas ni en los resultados de lectura de los artículos analizados)., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se ha encontrado un artículo que establezca explícitamente la obligación de llevar un registro de actividades de tratamiento (el "registro de actividades" suele estar en el artículo 30 del RGPD, pero no apareció en las búsquedas ni en los resultados de lectura de los artículos analizados). Revisa los artículos recuperados o reformula la pregunta.

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: no · cited: no · 29.1 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-cons-85 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del incidente[RGPD-cons-85 §1]. Si no es posible cumplir con este plazo, se debe indicar el motivo de la demora y la información puede entregarse por fases[RGPD-cons-85 §1].
> 
> Además, si la violación de la seguridad de los datos personales puede suponer un alto riesgo para los derechos y libertades de las personas físicas, el responsable debe comunicarlo también al interesado sin dilación indebida[RGPD-art-34 §1][RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible y en cooperación con la autoridad de control[RGPD-cons-86 §1].
> 
> La notificación al interesado debe explicar de forma clara y sencilla qué ha ocurrido y qué medidas se están tomando para solucionar el problema[RGPD-art-34 §2][RGPD-cons-86 §1]. No será necesario avisar al interesado si se han aplicado medidas de protección adecuadas como el cifrado, si se han tomado medidas posteriores que eliminen el riesgo o si la comunicación individual supone un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública[RGPD-art-34 §3][RGPD-art-34 §4][RGPD-art-34 §5][RGPD-art-34 §6].
> 
> Para determinar si se ha producido la violación y gestionar estas notificaciones, es necesario verificar que se han aplicado las medidas de seguridad tecnológicas y organizativas adecuadas[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: no · cited: no · **“not enough”** · 23.7 s

Agent:
- `buscar` consulta: notificación comunicación comunicación de violación de seguridad de datos a los interesados → RGPD-cons-86, RGPD-art-33, RGPD-cons-87, RGPD-cons-88, RGPD-cons-85, LOPDGDD-art-73
- `leer` ids: ['RGPD-art-33'] → RGPD-art-33
- `buscar` consulta: comunicación de violación de la seguridad de los datos personales a los interesados → RGPD-cons-86, RGPD-art-33, RGPD-cons-85, RGPD-cons-88, RGPD-cons-87, LOPDGDD-art-73
- `buscar` consulta: comunicación de violación de seguridad a los interesados riesgo alto → RGPD-cons-86, RGPD-cons-88, RGPD-art-33, RGPD-cons-87, RGPD-cons-85, LOPDGDD-art-74
- `buscar` consulta: comunicación de violación de seguridad a los interesados riesgo para los derechos y libertades → RGPD-cons-86, RGPD-cons-85, RGPD-cons-88, RGPD-art-33, RGPD-cons-87, RGPD-cons-75
- `buscar` consulta: comunicación de violación de seguridad a los interesados riesgo alto comunicación inmediata → RGPD-cons-86, RGPD-cons-87, RGPD-art-33, RGPD-cons-88, RGPD-cons-85, LOPDGDD-da-9
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: no · cited: no · **“not enough”** · 15.8 s

Agent:
- `buscar` consulta: evaluación de impacto protección de datos → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-92, RGPD-cons-95, RGPD-cons-94
- `buscar` consulta: obligación de evaluación de impacto → RGPD-cons-90, RGPD-cons-84, RGPD-cons-95, RGPD-art-57, RGPD-cons-93, RGPD-cons-89
- `buscar` consulta: evaluación de impacto protección de datos artículo → RGPD-cons-90, RGPD-cons-84, RGPD-cons-92, RGPD-cons-91, RGPD-cons-95, RGPD-art-36
- `buscar` consulta: evaluación de impacto tratamiento de datos → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-92, RGPD-cons-95, RGPD-cons-94
- `buscar` consulta: evaluación de impacto protección de datos obligación → RGPD-cons-90, RGPD-cons-84, RGPD-cons-95, RGPD-cons-92, RGPD-art-57, RGPD-cons-91
- `buscar` consulta: evaluación de impacto protección de datos artículo obligatorio → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-95, LOPDGDD-art-28, RGPD-cons-92
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: no · cited: no · **“not enough”** · 24.7 s

Agent:
- `buscar` consulta: designación del delegado de protección de datos → LOPDGDD-art-35, LOPDGDD-art-36, RGPD-art-39, RGPD-art-38, LOPDGDD-art-37, LOPDGDD-art-49
- `buscar` consulta: obligación de designar delegado de protección de datos → LOPDGDD-art-35, RGPD-art-39, LOPDGDD-art-36, RGPD-art-38, LOPDGDD-art-73, LOPDGDD-art-37
- `buscar` consulta: obligación de designación de delegado de protección de datos → LOPDGDD-art-35, RGPD-art-39, LOPDGDD-art-36, RGPD-art-38, LOPDGDD-art-73, LOPDGDD-art-37
- `buscar` consulta: obligación de designar delegado de protección de datos por actividad de tratamiento → RGPD-art-39, LOPDGDD-art-35, RGPD-art-38, LOPDGDD-art-36, RGPD-cons-80, LOPDGDD-art-73
- `leer` ids: ['RGPD-art-37', 'RGPD-art-38', 'RGPD-art-39', 'LOPDGDD-art-35'] → RGPD-art-38, RGPD-art-39, LOPDGDD-art-35 (no encontrados: RGPD-art-37)
- `buscar` consulta: obligación de designar delegado de protección de datos → búsqueda repetida
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 14.7 s

Agent:
- `buscar` consulta: transferencia internacional de datos terceros países → RGPD-cons-101, LOPDGDD-da-13, RGPD-cons-102, RGPD-cons-115, LOPDGDD-art-40, RGPD-cons-103
- `leer` ids: ['RGPD-art-44', 'RGPD-art-45', 'LOPDGDD-art-40'] → LOPDGDD-art-40 (no encontrados: RGPD-art-44, RGPD-art-45)
- `buscar` consulta: transferencias internacionales de datos decisiones de adecuación → RGPD-art-49, LOPDGDD-da-5, LOPDGDD-art-42, LOPDGDD-art-40, RGPD-cons-108, RGPD-cons-103
- `buscar` consulta: transferencias internacionales de datos decisiones de adecuación → búsqueda repetida
- `buscar` consulta: transferencias internacionales de datos decisiones de adecuación → búsqueda repetida
- `buscar` consulta: transferencias internacionales de datos decisiones de adecuación → búsqueda repetida
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: no · cited: no · **“not enough”** · 27.7 s

Agent:
- `buscar` consulta: cuantías de las multas infracciones graves → LOPDGDD-art-73, LOPDGDD-art-72, LOPDGDD-art-78, RGPD-cons-148, RGPD-cons-150, LOPDGDD-art-76
- `leer` ids: ['RGPD-art-83', 'LOPDGDD-art-72'] → LOPDGDD-art-72 (no encontrados: RGPD-art-83)
- `buscar` consulta: multas infracciones graves y muy graves RGPD → LOPDGDD-art-72, RGPD-cons-148, RGPD-art-84, LOPDGDD-art-73, RGPD-cons-150, LOPDGDD-art-76
- `leer` ids: ['RGPD-art-83', 'RGPD-art-84'] → RGPD-art-84 (no encontrados: RGPD-art-83)
- `buscar` consulta: multas administrativas infracciones graves y muy graves RGPD artículo 83 → RGPD-cons-148, RGPD-cons-150, LOPDGDD-art-72, LOPDGDD-art-73, RGPD-art-84, RGPD-cons-152
- `buscar` consulta: artículo 83 RGPD multas → RGPD-art-84, RGPD-cons-148, RGPD-cons-150, LOPDGDD-art-76, RGPD-art-58, RGPD-cons-149
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: no · cited: no · **“not enough”** · 20.6 s

Agent:
- `buscar` consulta: derecho a indemnización daños y perjuicios tratamiento de datos → RGPD-cons-146, RGPD-cons-75, RGPD-art-16, RGPD-art-15, RGPD-cons-142, RGPD-cons-65
- `buscar` consulta: responsabilidad del responsable del tratamiento daños y perjuicios → RGPD-cons-146, LOPDGDD-art-28, RGPD-cons-74, RGPD-art-62, RGPD-cons-79, RGPD-art-26
- `buscar` consulta: derecho a indemnización por daños y perjuicios protección de datos → RGPD-cons-142, RGPD-cons-146, RGPD-art-16, LOPDGDD-art-14, RGPD-art-15, RGPD-cons-75
- `buscar` consulta: derecho a indemnización daños materiales e inmateriales protección de datos → RGPD-art-16, RGPD-art-15, LOPDGDD-art-94, RGPD-cons-75, RGPD-cons-85, RGPD-art-17
- `buscar` consulta: derecho a indemnización daños y perjuicios responsabilidad responsable tratamiento → RGPD-cons-146, RGPD-cons-79, RGPD-art-26, RGPD-art-79, LOPDGDD-art-28, RGPD-cons-74
- `leer` ids: ['RGPD-art-79', 'LOPDGDD-art-28'] → RGPD-art-79, LOPDGDD-art-28
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: no · cited: no · **“not enough”** · 27.9 s

Agent:
- `buscar` consulta: consentimiento de menores de edad → RGPD-cons-32, RGPD-art-7, LOPDGDD-art-6, RGPD-cons-42, LOPDGDD-art-92, LOPDGDD-art-84
- `leer` ids: ['RGPD-art-8', 'LOPDGDD-art-92'] → LOPDGDD-art-92 (no encontrados: RGPD-art-8)
- `buscar` consulta: edad consentimiento menor → RGPD-art-7, LOPDGDD-art-84, RGPD-cons-32, LOPDGDD-art-6, LOPDGDD-art-73, LOPDGDD-art-12
- `leer` ids: ['RGPD-art-8', 'LOPDGDD-art-84'] → LOPDGDD-art-84 (no encontrados: RGPD-art-8)
- `buscar` consulta: edad consentimiento tratamiento datos menores → RGPD-cons-38, LOPDGDD-art-92, LOPDGDD-art-84, LOPDGDD-art-6, LOPDGDD-art-73, RGPD-art-7
- `leer` ids: ['RGPD-art-8', 'LOPDGDD-art-6'] → LOPDGDD-art-6 (no encontrados: RGPD-art-8)
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: no · cited: no · **“not enough”** · 21.6 s

Agent:
- `buscar` consulta: tratamiento de comunicaciones electrónicas ámbito laboral → RGPD-art-88, LOPDGDD-art-19, RGPD-cons-155, LOPDGDD-art-90, RGPD-art-35, RGPD-cons-168
- `leer` ids: ['RGPD-art-88', 'LOPDGDD-art-90'] → RGPD-art-88, LOPDGDD-art-90
- `buscar` consulta: tratamiento de comunicaciones electrónicas trabajadores → RGPD-art-88, LOPDGDD-art-19, LOPDGDD-df-13, LOPDGDD-art-90, LOPDGDD-art-33, RGPD-cons-86
- `buscar` consulta: tratamiento de comunicaciones electrónicas empleados → LOPDGDD-art-19, RGPD-art-88, LOPDGDD-da-9, LOPDGDD-art-33, RGPD-cons-168, LOPDGDD-da-17
- `buscar` consulta: tratamiento de comunicaciones electrónicas de los trabajadores → RGPD-art-88, LOPDGDD-art-19, LOPDGDD-df-13, LOPDGDD-art-90, LOPDGDD-art-24, LOPDGDD-art-88
- `leer` ids: ['LOPDGDD-df-13', 'RGPD-art-88'] → LOPDGDD-df-13
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: no · cited: no · 28.5 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumpla con la finalidad de preservar la seguridad de las personas, de los bienes y de las instalaciones[LOPDGDD-art-22 §1]. El tratamiento de estos datos por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la ley orgánica[LOPDGDD-art-22 §12].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, como la gestión del trabajo, la salud y seguridad, o la protección de bienes de empleados y clientes[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los derechos fundamentales, con especial atención a la transparencia[RGPD-art-88 §2].
> 
> La ley española concreta y adapta estas posibilidades permitiendo que el empleador acceda a contenidos de dispositivos digitales para controlar el cumplimiento de las obligaciones laborales o estatutarias y garantizar la integridad de los dispositivos[LOPDGDD-art-87 §2]. Para ello, el empleador debe establecer criterios de uso que respeten la intimidad y en cuya elaboración participen los representantes de los trabajadores[LOPDGDD-art-87 §3]. Además, si se permite el uso privado de dispositivos, deben especificarse con precisión los usos autorizados y las garantías para preservar la intimidad[LOPDGDD-art-87 §4].
> 
> Los trabajadores tienen derecho a la protección de su intimidad en el uso de dispositivos digitales y a la desconexión[LOPDGDD-art-87 §1][LOPDGDD-df-13 §3]. El empleador debe informar de forma expresa, clara e inequívoca a los trabajadores sobre la existencia y características de los dispositivos de vigilancia[LOPDGDD-art-90 §2].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: no · cited: no · 32.3 s

Agent:
- `buscar` consulta: derecho a la desconexión laboral → LOPDGDD-df-13, RGPD-art-88, RGPD-cons-155, LOPDGDD-art-87, RGPD-art-17, LOPDGDD-art-13
- `leer` ids: ['LOPDGDD-df-13', 'RGPD-art-88', 'LOPDGDD-art-87'] → LOPDGDD-df-13, RGPD-art-88, LOPDGDD-art-87
- `terminar` articulos: ['LOPDGDD-df-13', 'RGPD-art-88', 'LOPDGDD-art-87'], regla: LOPDGDD-df-13.3 → regla: LOPDGDD-df-13.3

> Los trabajadores tienen derecho a la intimidad en el uso de los dispositivos digitales que les proporciona su empleador, así como al derecho de desconexión digital[LOPDGDD-df-13 §3][LOPDGDD-art-87 §1].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros creen normas más específicas para proteger los derechos y libertades de los trabajadores en el entorno laboral, especialmente para garantizar la dignidad humana y la transparencia en los sistemas de supervisión[RGPD-art-88 §1][RGPD-art-88 §2]. La ley española concreta esta posibilidad estableciendo que el empleador solo puede acceder a los contenidos de los dispositivos para controlar el cumplimiento de las obligaciones laborales o para asegurar que los equipos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Para garantizar estos derechos, la empresa debe fijar reglas de uso de los dispositivos que respeten la intimidad y los derechos legales, y en la creación de estas normas deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3]. Además, si se permite el uso privado de los dispositivos, la empresa debe especificar qué usos están autorizados y establecer garantías para proteger la privacidad, como definir qué horarios se pueden usar para fines personales[LOPDGDD-art-87 §4]. Finalmente, es obligatorio que se te informe sobre estos criterios de uso[LOPDGDD-art-87 §5].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: no · cited: no · 29.9 s

> Sí, puedes solicitar el acceso a los contenidos y decidir sobre su mantenimiento o eliminación si eres una de las personas vinculadas al fallecido por razones familiares o de hecho, o si eres su heredero[LOPDGDD-art-96 §2]. También puedes solicitar el acceso para cumplir con las instrucciones recibidas si eres el albaceas testamentario o la persona designada expresamente por el fallecido[LOPDGDD-art-96 §4]. En el caso de que el fallecido fuera menor de edad, estas facultades también pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-96 §5]. Si el fallecido tenía una discapacidad, estas facultades se extienden a quienes hayan sido designados para funciones de apoyo[LOPDGDD-art-96 §6].
> 
> Sin embargo, no podrás acceder a los contenidos ni solicitar su modificación o eliminación si la persona fallecida lo prohibió expresamente o si una ley así lo establece[LOPDGDD-art-96 §3]. No obstante, esta prohibición no anula tu derecho como heredero a acceder a los contenidos que formen parte del caudal relicto[LOPDGDD-art-96 §3].
> 
> Si tienes la legitimación para decidir sobre el perfil, el prestador del servicio debe borrarlo sin demora cuando recibas la solicitud de eliminación[LOPDGDD-art-96 §7][LOPDGDD-art-96 §8]. Para que esto sea válido, se aplicarán los requisitos y condiciones que se establezcan mediante real decreto para acreditar la validez de los mandatos e instrucciones[LOPDGDD-art-96 §9]. Si la comunidad autónoma donde ocurrió el fallecimiento tiene derecho civil, foral o especial propio, se aplicará lo que esta establezca en su ámbito de aplicación[LOPDGDD-art-96 §10].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: no · cited: no · 34.6 s

Agent:
- `buscar` consulta: geolocalización empleados vehículo → LOPDGDD-art-89, LOPDGDD-df-13, LOPDGDD-df-14, LOPDGDD-art-87, RGPD-cons-30, LOPDGDD-art-88
- `leer` ids: ['LOPDGDD-art-87', 'LOPDGDD-df-13'] → LOPDGDD-art-87, LOPDGDD-df-13
- `buscar` consulta: geolocalización empleados → LOPDGDD-df-13, LOPDGDD-art-89, LOPDGDD-df-14, LOPDGDD-art-87, LOPDGDD-art-88, RGPD-art-88
- `leer` ids: ['RGPD-art-88'] → RGPD-art-88
- `buscar` consulta: geolocalización empleados condiciones de uso → LOPDGDD-df-14, LOPDGDD-art-87, LOPDGDD-art-89, LOPDGDD-df-13, RGPD-art-88, RGPD-cons-155
- `terminar` articulos: ['LOPDGDD-art-87', 'LOPDGDD-df-13', 'RGPD-art-88'], falta: No se especifica una prohibición absoluta de la geolocalización, pero se establece que el trabajador tiene derecho a la intimidad frente al uso de dispositivos de geolocalización en los términos establecidos en la legislación de protección de datos., regla: LOPDGDD-df-13.3 → regla: LOPDGDD-df-13.3

> Los trabajadores tienen derecho a la intimidad en el uso de dispositivos digitales y frente al uso de sistemas de geolocalización, según lo establece la legislación vigente en materia de protección de datos y derechos digitales[LOPDGDD-df-13 §3].
> 
> El empleador puede acceder a los contenidos de los medios digitales facilitados a los trabajadores para controlar el cumplimiento de las obligaciones laborales o estatutarias y para garantizar la integridad de los dispositivos[LOPDGDD-art-87 §2].
> 
> Sin embargo, la ley permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, especialmente en lo que respecta a la gestión, planificación y organización del trabajo, así como a la protección de los bienes de empleados o clientes[RGPD-art-88 §1].
> 
> La normativa española concreta lo que permite el RGPD al establecer que los empleadores deben fijar criterios de uso de dispositivos que respeten los estándares mínimos de protección de la intimidad[LOPDGDD-art-87 §3]. Estos criterios deben contar con la participación de los representantes de los trabajadores y los trabajadores deben ser informados de ellos[LOPDGDD-art-87 §3][LOPDGDD-art-87 §5].
> 
> Los apartados proporcionados no especifican si el seguimiento por GPS de una furgoneta de empresa está permitido para fines de seguridad o gestión de flota, pero indican que cualquier acceso debe respetar la dignidad humana y los intereses legítimos del trabajador[RGPD-art-88 §2]. Falta información específica sobre si el uso de la furgoneta para fines privados requiere garantías adicionales de privacidad[LOPDGDD-art-87 §4].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: no · cited: no · **“not enough”** · 29.2 s

Agent:
- `buscar` consulta: plazo de conservación videovigilancia → LOPDGDD-art-89, LOPDGDD-art-64, LOPDGDD-dt-5, RGPD-art-42, RGPD-cons-137, LOPDGDD-art-20
- `buscar` consulta: principios de limitación del plazo de conservación → RGPD-art-5, RGPD-art-18, RGPD-art-89, RGPD-art-23, LOPDGDD-art-16, RGPD-art-47
- `buscar` consulta: principios de minimización y limitación de la conservación → RGPD-art-89, RGPD-art-18, RGPD-cons-156, RGPD-art-25, LOPDGDD-art-16, RGPD-art-23
- `leer` ids: ['RGPD-art-5', 'RGPD-art-25'] → RGPD-art-5, RGPD-art-25
- `buscar` consulta: plazo de conservación videovigilancia seguridad pública o privada → LOPDGDD-art-89, LOPDGDD-dt-5, RGPD-art-42, RGPD-cons-137, LOPDGDD-art-64, RGPD-cons-85
- `leer` ids: ['LOPDGDD-art-89'] → LOPDGDD-art-89
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: no · cited: no · 30.9 s

> Usted tiene derecho a oponerse en cualquier momento a que sus datos personales sean tratados para fines de mercadotecnia directa, lo que incluye la elaboración de perfiles relacionados con dicha publicidad[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando usted ejerza este derecho de oposición, la empresa está obligada a dejar de tratar sus datos para esos fines específicos[RGPD-art-21 §3].
> 
> Este derecho de oposición debe serle comunicado de forma clara y específica en el momento de la primera comunicación con usted, y debe presentarse de manera visible y separada de cualquier otra información[RGPD-art-21 §4][RGPD-cons-70 §1]. Además, el ejercicio de este derecho no debe tener ningún coste para usted[RGPD-cons-70 §1].
> 
> Si los datos ya no son necesarios para los fines para los que fueron recogidos, o si usted retira el consentimiento que permitía su uso, usted tiene derecho a solicitar la supresión de sus datos[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3]. Esto incluye el derecho a que se supriman los datos si el tratamiento es ilícito o si usted se opone al tratamiento según lo establecido en el artículo 21[RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Si los datos ya han sido publicados en internet, el responsable del tratamiento debe adoptar medidas razonables para informar a otros responsables que traten esos datos sobre su solicitud de supresión[RGPD-art-17 §8]. En el caso específico de los motores de búsqueda, usted tiene derecho a que se eliminen de los resultados de búsqueda los enlaces que contengan información suya cuando esta sea inadecuada, inexacta, no pertinente, excesiva o haya dejado de serlo por el paso del tiempo[LOPDGDD-art-93 §1].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: no · cited: no · **“not enough”** · 26.5 s

Agent:
- `buscar` consulta: tratamiento de datos canales de denuncia denunciantes → LOPDGDD-art-38, LOPDGDD-art-27, RGPD-art-77, LOPDGDD-art-10, RGPD-cons-145, RGPD-cons-24
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-78, RGPD-cons-75, RGPD-cons-19, RGPD-cons-116
- `leer` ids: ['RGPD-art-10', 'LOPDGDD-art-10'] → RGPD-art-10, LOPDGDD-art-10
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos denunciantes → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-78, RGPD-cons-19, RGPD-cons-38, RGPD-cons-11
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos denunciantes → búsqueda repetida
- `terminar` articulos: ['RGPD-art-10', 'LOPDGDD-art-10'], falta: No se ha encontrado una regla específica que regule el tratamiento de datos en los canales de denuncias internas (whistleblowing) de forma directa, aunque el artículo 10 regula los datos de naturaleza penal., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se ha encontrado una regla específica que regule el tratamiento de datos en los canales de denuncias internas (whistleblowing) de forma directa, aunque el artículo 10 regula los datos de naturaleza penal. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: no · cited: no · 57.3 s

> Para determinar el plazo de prescripción de las sanciones, es necesario distinguir entre el tipo de infracción y la cuantía de la multa, ya que la normativa no establece un único plazo para todas las infracciones graves.
> 
> Las infracciones que supongan una vulneración sustancial de los artículos mencionados en el artículo 83.4 del Reglamento (UE) 2016/679 se consideran graves y prescribirán a los dos años[LOPDGDD-art-73 §1].
> 
> Sin embargo, la LOPDGDD establece un régimen de prescripción basado en el importe de la sanción impuesta: las sanciones de hasta 40.000 euros prescriben en un año[LOPDGDD-art-78 §2], las que están entre 40.001 y 300.000 euros prescriben a los dos años[LOPDGDD-art-78 §3] y las que superen los 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].
> 
> El plazo de prescripción comenzará a contar desde el día siguiente a que la resolución sea ejecutable o haya pasado el plazo para recurrirla[LOPDGDD-art-78 §5]. Además, este plazo se interrumpirá si se inicia el procedimiento de ejecución con conocimiento del interesado[LOPDGDD-art-78 §6].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: no · cited: no · 30.0 s

> Tienes derecho a que se supriman los datos personales que hayas facilitado para su publicación en servicios de redes sociales y servicios de la sociedad de la información equivalentes mediante una simple solicitud[LOPDGDD-art-94 §1].
> 
> Si los datos fueron proporcionados por terceros, también puedes solicitar su supresión si son inadecuados, inexactos, no pertinentes, no actualizados o excesivos, o si han pasado a serlo por el paso del tiempo, teniendo en cuenta el propósito del tratamiento y el interés público[LOPDGDD-art-94 §2]. En estos casos, se valorará si tus derechos prevalecen sobre el mantenimiento de los datos por el servicio[LOPDGDD-art-94 §3].
> 
> Es importante saber que este derecho no se aplica a los datos facilitados por personas físicas en el ejercicio de actividades personales o domésticas[LOPDGDD-art-94 §4]. Además, si los datos fueron facilitados durante tu minoría de edad, el prestador debe suprimirlos sin demora tras tu solicitud, sin necesidad de cumplir con los requisitos de los datos facilitados por terceros[LOPDGDD-art-94 §5].
> 
> Por su parte, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" cuando la conservación de los datos infrinja la normativa[RGPD-cons-65 §1]. Este derecho incluye la supresión si ya no son necesarios para los fines originales, si retiras el consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. No obstante, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de archivo y estadísticas[RGPD-cons-65 §1].
> 
> Los apartados proporcionados no especifican el procedimiento exacto para solicitar la retirada de resultados de búsqueda en buscadores como Google, pero sí confirman la existencia del derecho a la supresión de datos en servicios de la sociedad de la información.

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 19.3 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No es obligatorio destruir los datos si existe una previsión legal que obligue a su conservación; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por su parte, el encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
