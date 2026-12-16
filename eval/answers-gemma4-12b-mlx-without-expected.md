# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `fallback` · **expected articles hidden (search and agent)**. Generated with `rgpd-rag eval-answers --without-expected`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 11 / 21 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 103 / 0 |
| **Expected article in the initial search (0)** | |
| · cites it | — |
| · “not enough” (false alarm) | — |
| **Expected article not in the initial search (32)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 66% |
| · answered without it (may mislead) | 11 |
| Agent used / found a rule | 24 / 3 |
| Total time, median / max | 20.7 s / 56.1 s |
| Context check, median | 10.5 s |
| Agent, median | 8.3 s |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: no · cited: no · **“not enough”** · 20.6 s

Agent:
- `buscar` consulta: definición de dato personal → RGPD-cons-26, RGPD-cons-2, RGPD-art-1, RGPD-cons-162, RGPD-art-5, RGPD-cons-19
- `buscar` consulta: definición de tratamiento de datos personales → RGPD-art-9, LOPDGDD-art-8, LOPDGDD-art-19, RGPD-cons-19, RGPD-cons-78, RGPD-cons-46
- `buscar` consulta: concepto de dato personal → RGPD-cons-2, RGPD-cons-26, RGPD-art-1, RGPD-cons-4, RGPD-art-5, RGPD-cons-78
- `buscar` consulta: definición de tratamiento de datos personales en la LOPDGDD → LOPDGDD-art-8, LOPDGDD-art-19, LOPDGDD-dt-4, LOPDGDD-art-24, LOPDGDD-art-10, LOPDGDD-art-22
- `buscar` consulta: definición de datos personales en la LOPDGDD → LOPDGDD-da-10, LOPDGDD-art-8, LOPDGDD-art-1, LOPDGDD-da-14, LOPDGDD-art-19, LOPDGDD-dt-4
- `leer` ids: ['LOPDGDD-art-1', 'RGPD-art-1'] → LOPDGDD-art-1, RGPD-art-1
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: no · cited: no · **“not enough”** · 11.5 s

Agent:
- `buscar` consulta: principios relativos al tratamiento de datos personales → RGPD-cons-2, RGPD-cons-39, RGPD-cons-78, RGPD-art-1, RGPD-cons-10, RGPD-cons-4
- `buscar` consulta: principios de protección de datos → RGPD-cons-2, RGPD-cons-26, RGPD-cons-78, RGPD-cons-4, RGPD-art-25, RGPD-art-1
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · **“not enough”** · 18.4 s

Agent:
- `buscar` consulta: bases de legitimación tratamiento de datos → RGPD-cons-40, RGPD-cons-47, LOPDGDD-art-8, LOPDGDD-art-19, LOPDGDD-art-9, RGPD-cons-46
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → LOPDGDD-art-8 (no encontrados: RGPD-art-6)
- `leer` ids: ['RGPD-art-6'] → nada nuevo (no encontrados: RGPD-art-6)
- `buscar` consulta: bases de legitimación RGPD → RGPD-art-42, RGPD-art-45, RGPD-art-57, RGPD-art-4, RGPD-art-47, RGPD-art-43
- `buscar` consulta: bases de legitimación tratamiento de datos personales → RGPD-cons-40, LOPDGDD-art-8, RGPD-cons-47, RGPD-cons-46, LOPDGDD-art-19, RGPD-art-9
- `terminar` articulos: ['RGPD-art-6', 'LOPDGDD-art-8'], falta: No se pudo acceder al texto del RGPD-art-6 para verificar todas las bases de legitimación (como el interés legítimo o la ejecución de un contrato), pero la LOPDGDD-art-8 confirma la obligación legal y el interés público., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se pudo acceder al texto del RGPD-art-6 para verificar todas las bases de legitimación (como el interés legítimo o la ejecución de un contrato), pero la LOPDGDD-art-8 confirma la obligación legal y el interés público. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: no · cited: no · **“not enough”** · 22.2 s

Agent:
- `buscar` consulta: retirada del consentimiento → RGPD-cons-42, RGPD-cons-32, RGPD-art-58, RGPD-cons-65, RGPD-cons-171, LOPDGDD-art-6
- `leer` ids: ['RGPD-art-7', 'LOPDGDD-art-6'] → LOPDGDD-art-6 (no encontrados: RGPD-art-7)
- `leer` ids: ['RGPD-art-6', 'RGPD-art-7'] → RGPD-art-6 (no encontrados: RGPD-art-7)
- `leer` ids: ['RGPD-art-7', 'LOPDGDD-art-6'] → nada nuevo (no encontrados: RGPD-art-7)
- `buscar` consulta: retirada del consentimiento → búsqueda repetida
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 19.5 s

Agent:
- `buscar` consulta: categorías especiales de datos salud → RGPD-cons-53, RGPD-cons-54, RGPD-cons-52, LOPDGDD-da-17, LOPDGDD-df-5, RGPD-cons-51
- `buscar` consulta: bases de legitimación tratamiento datos de salud → LOPDGDD-da-17, RGPD-cons-53, RGPD-cons-54, RGPD-cons-46, RGPD-cons-40, RGPD-art-6
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: no · cited: no · 32.6 s

> Cuando se obtienen datos personales de un interesado, se debe facilitar información sobre el tratamiento de sus datos en el momento de la obtención o, si provienen de otra fuente, en un plazo razonable según las circunstancias[RGPD-cons-61 §1]. El responsable debe informar sobre la existencia de la operación de tratamiento y sus fines, proporcionando información complementaria necesaria para garantizar un tratamiento leal y transparente según el contexto específico[RGPD-cons-60 §1].
> 
> Si los datos se obtienen directamente del interesado, también debe informarse si está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-cons-60 §1]. Además, se debe informar sobre la existencia de la elaboración de perfiles y las consecuencias de esta[RGPD-cons-60 §1]. Esta información puede incluirse mediante iconos normalizados que sean fácilmente visibles, inteligibles y legibles mecánicamente[RGPD-cons-60 §1].
> 
> En el caso de que los datos no se hayan obtenido del interesado, se debe facilitar información específica como la identidad y contacto del responsable y del delegado de protección de datos, los fines y la base jurídica del tratamiento, las categorías de datos, los destinatarios y la información sobre transferencias a terceros países[RGPD-art-14 §2][RGPD-art-14 §3][RGPD-art-14 §4][RGPD-art-14 §5][RGPD-art-14 §6][RGPD-art-14 §7]. También se debe informar sobre el plazo de conservación, los intereses legítimos (si aplica), los derechos de acceso, rectificación, supresión, oposición y portabilidad, el derecho a retirar el consentimiento, el derecho a reclamar ante una autoridad de control, la fuente de los datos y la existencia de decisiones automatizadas[RGPD-art-14 §9][RGPD-art-14 §10][RGPD-art-14 §11][RGPD-art-14 §12][RGPD-art-14 §13][RGPD-art-14 §14][RGPD-art-14 §15].
> 
> Esta información debe entregarse dentro de un plazo razonable, a más tardar en un mes tras la obtención de los datos[RGPD-art-14 §17]. Si los datos se usarán para comunicarse con el interesado, la información debe darse en el momento de la primera comunicación[RGPD-art-14 §18]. Si se prevé comunicarlos a otro destinatario, se debe informar en el momento de la primera comunicación[RGPD-art-14 §19]. Si se planea un tratamiento ulterior para un fin distinto al original, se debe informar sobre ese nuevo fin antes de que ocurra[RGPD-art-14 §20].
> 
> No es obligatorio informar en los casos en que el interesado ya disponga de la información, cuando la comunicación sea imposible o suponga un esfuerzo desproporcionado (como en fines de archivo o investigación), cuando la ley lo establezca expresamente con medidas de protección, o cuando los datos deban mantenerse en secreto profesional[RGPD-art-14 §21][RGPD-art-14 §22][RGPD-art-14 §23][RGPD-art-14 §24][RGPD-art-14 §25].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: no · cited: no · **“not enough”** · 26.7 s

Agent:
- `buscar` consulta: derecho de acceso plazo respuesta → LOPDGDD-art-13, LOPDGDD-art-64, RGPD-cons-59, RGPD-art-15, LOPDGDD-df-6, LOPDGDD-art-69
- `leer` ids: ['RGPD-art-15', 'LOPDGDD-art-13'] → RGPD-art-15, LOPDGDD-art-13
- `buscar` consulta: plazo de respuesta derecho de acceso → LOPDGDD-art-13, LOPDGDD-art-64, RGPD-cons-59, RGPD-art-15, LOPDGDD-art-65, LOPDGDD-df-6
- `buscar` consulta: plazo de respuesta ejercicio de derechos → RGPD-cons-59, LOPDGDD-art-64, LOPDGDD-art-69, RGPD-cons-137, LOPDGDD-art-12, LOPDGDD-art-65
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: no · cited: no · **“not enough”** · 19.1 s

Agent:
- `buscar` consulta: derecho de supresión → RGPD-cons-66, LOPDGDD-art-94, RGPD-cons-65, RGPD-cons-73, LOPDGDD-art-93, RGPD-art-18
- `buscar` consulta: derechos del interesado supresión → RGPD-cons-65, RGPD-cons-66, LOPDGDD-art-94, RGPD-art-18, RGPD-art-15, LOPDGDD-art-93
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: no · cited: no · **“not enough”** · 16.5 s

Agent:
- `buscar` consulta: derecho a la portabilidad de los datos → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-73, RGPD-cons-68, RGPD-art-45, RGPD-art-15
- `buscar` consulta: derecho a la portabilidad → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-73, RGPD-cons-68, RGPD-art-45, RGPD-art-15
- `buscar` consulta: derecho de portabilidad del interesado → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-68, RGPD-art-15, RGPD-art-80, RGPD-art-49
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: no · cited: no · **“not enough”** · 27.6 s

Agent:
- `buscar` consulta: decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-cons-127, RGPD-art-35, LOPDGDD-art-18, RGPD-art-45
- `buscar` consulta: perfilado y decisiones individuales automatizadas → RGPD-cons-71, RGPD-art-4, RGPD-cons-72, LOPDGDD-art-18, RGPD-cons-67, LOPDGDD-art-11
- `buscar` consulta: derecho a intervención humana decisiones automatizadas → RGPD-cons-71, LOPDGDD-art-18, RGPD-cons-73, RGPD-cons-63, RGPD-cons-67, RGPD-cons-142
- `buscar` consulta: procesamiento de datos personales para decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-art-35, LOPDGDD-art-23, RGPD-cons-29, RGPD-art-9
- `buscar` consulta: derechos del interesado decisiones individuales automatizadas → RGPD-cons-71, RGPD-art-15, RGPD-cons-63, LOPDGDD-art-18, RGPD-cons-68, RGPD-art-13
- `leer` ids: ['RGPD-art-15', 'RGPD-art-22'] → RGPD-art-15 (no encontrados: RGPD-art-22)
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: no · cited: no · **“not enough”** · 15.8 s

Agent:
- `buscar` consulta: privacidad desde el diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-58, RGPD-cons-2, RGPD-cons-38, RGPD-cons-28
- `buscar` consulta: principios de protección de datos diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-26, RGPD-cons-2, RGPD-art-5, RGPD-cons-58
- `leer` ids: ['RGPD-art-5'] → RGPD-art-5
- `buscar` consulta: privacidad por diseño y por defecto → RGPD-cons-78, RGPD-cons-75, RGPD-cons-4, RGPD-cons-73, RGPD-cons-38, RGPD-cons-50
- `buscar` consulta: obligaciones del responsable del tratamiento diseño y por defecto → RGPD-cons-146, LOPDGDD-art-28, RGPD-art-82, RGPD-cons-79, RGPD-cons-74, RGPD-art-24
- `leer` ids: ['RGPD-art-24', 'LOPDGDD-art-28'] → RGPD-art-24, LOPDGDD-art-28
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: no · cited: no · **“not enough”** · 17.5 s

Agent:
- `buscar` consulta: encargado del tratamiento contrato obligaciones → LOPDGDD-dt-5, RGPD-cons-81, RGPD-cons-95, RGPD-cons-80, LOPDGDD-art-28, RGPD-art-27
- `leer` ids: ['RGPD-art-28', 'LOPDGDD-art-28'] → LOPDGDD-art-28 (no encontrados: RGPD-art-28)
- `buscar` consulta: obligaciones contrato encargado tratamiento → RGPD-cons-81, LOPDGDD-dt-5, LOPDGDD-art-28, RGPD-cons-82, RGPD-cons-80, RGPD-art-26
- `leer` ids: ['RGPD-art-28'] → nada nuevo (no encontrados: RGPD-art-28)
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: no · cited: no · **“not enough”** · 18.9 s

Agent:
- `buscar` consulta: registro de actividades de tratamiento → RGPD-cons-82, LOPDGDD-da-12, LOPDGDD-art-10, RGPD-art-9, LOPDGDD-da-17, LOPDGDD-art-22
- `buscar` consulta: obligación de registro de actividades de tratamiento → RGPD-cons-82, RGPD-cons-89, LOPDGDD-art-28, LOPDGDD-art-22, RGPD-art-24, RGPD-art-9
- `buscar` consulta: registro de operaciones de tratamiento → RGPD-cons-82, LOPDGDD-art-22, LOPDGDD-art-21, LOPDGDD-art-10, LOPDGDD-da-12, LOPDGDD-art-27
- `buscar` consulta: obligación de mantener un registro de actividades de tratamiento → RGPD-cons-82, RGPD-cons-158, RGPD-cons-89, LOPDGDD-art-28, RGPD-art-24, LOPDGDD-art-27
- `leer` ids: ['RGPD-art-24', 'LOPDGDD-art-28'] → RGPD-art-24, LOPDGDD-art-28
- `buscar` consulta: obligación de mantener un registro de actividades de tratamiento de datos → RGPD-cons-82, RGPD-cons-89, RGPD-cons-158, LOPDGDD-art-27, LOPDGDD-art-28, RGPD-cons-22
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: no · cited: no · 28.9 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-cons-85 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del hecho[RGPD-cons-85 §1]. Si no es posible cumplir este plazo, se debe indicar el motivo de la demora y la información puede entregarse por fases[RGPD-cons-85 §1].
> 
> Además, si la violación de la seguridad de los datos personales puede suponer un alto riesgo para los derechos y libertades de las personas físicas, el responsable debe comunicárselo también al interesado sin dilación indebida[RGPD-art-34 §1][RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible y en cooperación con la autoridad de control[RGPD-cons-86 §1].
> 
> La notificación al interesado debe explicar de forma clara y sencilla qué ha ocurrido y qué medidas se han tomado para solucionar el problema[RGPD-art-34 §2][RGPD-cons-86 §1]. No será necesario avisar al interesado si se han aplicado medidas de seguridad eficaces como el cifrado, si se han tomado medidas posteriores que eliminen el riesgo o si la comunicación individual supone un esfuerzo desproporcionado, en cuyo caso se podrá optar por un aviso público[RGPD-art-34 §3][RGPD-art-34 §4][RGPD-art-34 §5][RGPD-art-34 §6].
> 
> Para determinar si se ha producido la violación y gestionar estas notificaciones, es necesario verificar que se han aplicado las medidas de protección tecnológica y organizativas adecuadas[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: no · cited: no · **“not enough”** · 17.7 s

Agent:
- `buscar` consulta: notificación a los interesados violación seguridad datos personales → RGPD-art-33, RGPD-cons-87, RGPD-cons-88, RGPD-cons-85, RGPD-cons-86, LOPDGDD-art-73
- `leer` ids: ['RGPD-art-33', 'RGPD-cons-87'] → RGPD-art-33, RGPD-cons-87
- `buscar` consulta: notificación a los interesados violación seguridad datos personales → búsqueda repetida
- `buscar` consulta: notificación a los interesados violación de seguridad → RGPD-art-33, RGPD-cons-87, RGPD-cons-88, RGPD-cons-86, RGPD-cons-85, LOPDGDD-da-9
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: no · cited: no · **“not enough”** · 11.2 s

Agent:
- `buscar` consulta: evaluación de impacto protección de datos → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-92, RGPD-cons-95, RGPD-cons-94
- `buscar` consulta: obligación de evaluación de impacto → RGPD-cons-90, RGPD-cons-84, RGPD-cons-95, RGPD-art-57, RGPD-cons-93, RGPD-cons-89
- `buscar` consulta: evaluación de impacto en protección de datos artículo → RGPD-cons-90, RGPD-cons-84, RGPD-cons-92, RGPD-cons-91, RGPD-cons-76, RGPD-cons-95
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: no · cited: no · **“not enough”** · 16.3 s

Agent:
- `buscar` consulta: designación de delegado de protección de datos → LOPDGDD-art-35, RGPD-art-39, LOPDGDD-art-36, RGPD-art-38, LOPDGDD-art-37, LOPDGDD-art-73
- `buscar` consulta: obligación de designar delegado de protección de datos → LOPDGDD-art-35, RGPD-art-39, LOPDGDD-art-36, RGPD-art-38, LOPDGDD-art-73, LOPDGDD-art-37
- `buscar` consulta: obligación de designación del delegado de protección de datos → LOPDGDD-art-35, RGPD-art-39, LOPDGDD-art-36, RGPD-art-38, LOPDGDD-art-37, LOPDGDD-art-73
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 15.2 s

Agent:
- `buscar` consulta: transferencia internacional de datos terceros países → RGPD-cons-101, LOPDGDD-da-13, RGPD-cons-102, RGPD-cons-115, LOPDGDD-art-40, RGPD-cons-103
- `leer` ids: ['RGPD-art-44', 'LOPDGDD-art-40'] → LOPDGDD-art-40 (no encontrados: RGPD-art-44)
- `buscar` consulta: transferencias internacionales de datos países terceros → LOPDGDD-da-13, RGPD-cons-101, RGPD-cons-115, RGPD-cons-102, LOPDGDD-art-40, LOPDGDD-art-42
- `buscar` consulta: transferencias internacionales de datos RGPD → LOPDGDD-art-40, RGPD-art-49, RGPD-cons-102, RGPD-art-96, RGPD-art-48, LOPDGDD-art-42
- `leer` ids: ['RGPD-art-44', 'RGPD-art-45', 'RGPD-art-46'] → nada nuevo (no encontrados: RGPD-art-44, RGPD-art-45, RGPD-art-46)
- `buscar` consulta: transferencias internacionales de datos países terceros RGPD → RGPD-cons-102, RGPD-cons-115, RGPD-art-48, RGPD-art-49, RGPD-cons-101, RGPD-art-96
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: no · cited: no · **“not enough”** · 20.8 s

Agent:
- `buscar` consulta: cuantía de las multas por infracciones de protección de datos → LOPDGDD-art-76, LOPDGDD-art-27, LOPDGDD-art-77, LOPDGDD-art-72, LOPDGDD-art-24, LOPDGDD-df-7
- `buscar` consulta: multas infracciones graves RGPD → RGPD-cons-148, RGPD-art-84, RGPD-cons-150, LOPDGDD-art-72, LOPDGDD-art-73, LOPDGDD-art-76
- `leer` ids: ['RGPD-art-83', 'RGPD-art-84'] → RGPD-art-84 (no encontrados: RGPD-art-83)
- `leer` ids: ['RGPD-art-83'] → nada nuevo (no encontrados: RGPD-art-83)
- `buscar` consulta: multas administrativas infracciones graves → RGPD-cons-150, RGPD-cons-148, LOPDGDD-art-72, RGPD-cons-152, LOPDGDD-art-73, LOPDGDD-art-27
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: no · cited: no · **“not enough”** · 16.8 s

Agent:
- `buscar` consulta: derecho a indemnización daños y perjuicios tratamiento de datos → RGPD-cons-146, RGPD-cons-75, RGPD-art-16, RGPD-art-15, RGPD-cons-142, RGPD-cons-65
- `buscar` consulta: responsabilidad del responsable del tratamiento daños y perjuicios → RGPD-cons-146, LOPDGDD-art-28, RGPD-cons-74, RGPD-art-62, RGPD-cons-79, RGPD-art-26
- `buscar` consulta: derecho a indemnización por daños y perjuicios protección de datos → RGPD-cons-142, RGPD-cons-146, RGPD-art-16, LOPDGDD-art-14, RGPD-art-15, RGPD-cons-75
- `buscar` consulta: responsabilidad civil daños y perjuicios protección de datos → RGPD-cons-146, RGPD-cons-85, RGPD-cons-75, RGPD-cons-108, RGPD-art-47, LOPDGDD-art-28
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: no · cited: no · **“not enough”** · 21.8 s

Agent:
- `buscar` consulta: consentimiento de menores de edad → RGPD-cons-32, RGPD-art-7, LOPDGDD-art-6, RGPD-cons-42, LOPDGDD-art-92, LOPDGDD-art-84
- `leer` ids: ['RGPD-art-8', 'LOPDGDD-art-92'] → LOPDGDD-art-92 (no encontrados: RGPD-art-8)
- `buscar` consulta: edad de consentimiento de los menores → LOPDGDD-art-84, LOPDGDD-art-12, LOPDGDD-art-92, LOPDGDD-da-19, LOPDGDD-art-73, RGPD-cons-38
- `buscar` consulta: edad de consentimiento para el tratamiento de datos de menores → RGPD-cons-38, LOPDGDD-art-92, LOPDGDD-art-84, LOPDGDD-art-73, LOPDGDD-art-6, RGPD-art-7
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: no · cited: no · **“not enough”** · 17.1 s

Agent:
- `buscar` consulta: tratamiento de comunicaciones electrónicas ámbito laboral → RGPD-art-88, LOPDGDD-art-19, RGPD-cons-155, LOPDGDD-art-90, RGPD-art-35, RGPD-cons-168
- `leer` ids: ['RGPD-art-88', 'LOPDGDD-art-90'] → RGPD-art-88, LOPDGDD-art-90
- `buscar` consulta: tratamiento de comunicaciones electrónicas trabajadores → RGPD-art-88, LOPDGDD-art-19, LOPDGDD-df-13, LOPDGDD-art-90, LOPDGDD-art-33, RGPD-cons-86
- `buscar` consulta: tratamiento de datos de comunicaciones electrónicas empleados → LOPDGDD-art-19, RGPD-art-88, RGPD-cons-155, LOPDGDD-art-24, LOPDGDD-da-9, RGPD-cons-24
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: no · cited: no · 27.4 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumpla con la finalidad de preservar la seguridad de las personas, de los bienes y de las instalaciones[LOPDGDD-art-22 §1]. El tratamiento de estos datos por parte del empleador se somete específicamente a lo dispuesto en el artículo 89 de la ley orgánica[LOPDGDD-art-22 §12].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, como la gestión del trabajo, la salud y seguridad, o la protección de bienes de empleados y clientes[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los intereses legítimos de los trabajadores, con especial atención a la transparencia[RGPD-art-88 §2].
> 
> La ley española concreta y adapta estas posibilidades permitiendo que el empleador acceda a los contenidos de los dispositivos digitales para controlar el cumplimiento de las obligaciones laborales y garantizar la integridad de los equipos[LOPDGDD-art-87 §2]. Sin embargo, el empleador debe establecer criterios de uso que respeten la intimidad de los trabajadores, contando con la participación de los representantes de los empleados en su elaboración[LOPDGDD-art-87 §3].
> 
> Si el dispositivo tiene un uso privado admitido, el empleador debe especificar con precisión qué usos están autorizados y establecer garantías para proteger la intimidad, como definir los periodos en que se puede usar para fines privados[LOPDGDD-art-87 §4]. Además, los trabajadores tienen derecho a la intimidad frente al uso de dispositivos de videovigilancia y geolocalización[LOPDGDD-df-13 §3].
> 
> Finalmente, el empleador tiene la obligación de informar de forma clara y expresa a los trabajadores sobre la existencia y características de los dispositivos de vigilancia[LOPDGDD-art-90 §2].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: no · cited: no · 31.7 s

Agent:
- `buscar` consulta: derecho a la desconexión laboral → LOPDGDD-df-13, RGPD-art-88, RGPD-cons-155, LOPDGDD-art-87, RGPD-art-17, LOPDGDD-art-13
- `leer` ids: ['LOPDGDD-df-13', 'RGPD-art-88', 'LOPDGDD-art-87'] → LOPDGDD-df-13, RGPD-art-88, LOPDGDD-art-87
- `terminar` articulos: ['LOPDGDD-df-13', 'RGPD-art-88', 'LOPDGDD-art-87'], regla: LOPDGDD-df-13.3 → regla: LOPDGDD-df-13.3

> Los trabajadores tienen derecho a la intimidad en el uso de los dispositivos digitales que les proporciona su empleador, así como al derecho de desconexión digital[LOPDGDD-df-13 §3][LOPDGDD-art-87 §1].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros creen normas más específicas para proteger los derechos y libertades de los trabajadores en el entorno laboral, especialmente para garantizar la dignidad humana y la transparencia en los sistemas de supervisión[RGPD-art-88 §1][RGPD-art-88 §2]. La ley española concreta esta posibilidad estableciendo que el empleador solo puede acceder a los contenidos de los dispositivos para controlar el cumplimiento de las obligaciones laborales o para asegurar que los equipos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Para garantizar estos derechos, la empresa debe fijar criterios de uso de los dispositivos que respeten la intimidad y los derechos fundamentales, y en la creación de estas normas deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3]. Además, si se permite el uso privado de los dispositivos, la empresa debe especificar qué usos están autorizados y establecer garantías para proteger la intimidad, como definir qué momentos se pueden usar para fines personales[LOPDGDD-art-87 §4]. Finalmente, es obligatorio que se te informe sobre estos criterios de utilización[LOPDGDD-art-87 §5].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: no · cited: no · 30.6 s

> Sí, puedes solicitar el acceso a los contenidos y decidir sobre su mantenimiento o eliminación, siempre que seas una persona vinculada al fallecido por razones familiares o de hecho, o seas su heredero[LOPDGDD-art-96 §2]. También puede ejercer estas facultades el albaceas testamentario o la persona o institución que el fallecido haya designado expresamente[LOPDGDD-art-96 §4]. Si el fallecido era menor de edad, estas facultades se extienden a sus representantes legales o al Ministerio Fiscal[LOPDGDD-art-96 §5]. En el caso de personas con discapacidad, también pueden ejercer estas funciones quienes hayan sido designados para funciones de apoyo[LOPDGDD-art-96 §6].
> 
> Sin embargo, existen límites a este derecho. No podrás acceder a los contenidos ni solicitar su modificación o eliminación si la persona fallecida lo prohibió expresamente o si una ley así lo establece[LOPDGDD-art-96 §3]. No obstante, esa prohibición no anula tu derecho como heredero a acceder a los contenidos que formen parte del caudal relicto[LOPDGDD-art-96 §3].
> 
> Si el fallecido dejó instrucciones específicas sobre qué hacer con sus datos, estas deben respetarse[LOPDGDD-art-96 §7]. Una vez que comuniques la solicitud de eliminación del perfil al responsable del servicio, este debe proceder a borrarlo sin demora[LOPDGDD-art-96 §8].
> 
> Es importante saber que, en comunidades autónomas con derecho civil, foral o especial propio, lo que se aplicará será lo establecido por dichas normas dentro de su ámbito de aplicación[LOPDGDD-art-96 §10]. Además, el Gobierno establecerá mediante real decreto los requisitos para acreditar la validez de estos mandatos e instrucciones[LOPDGDD-art-96 §9].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: no · cited: no · 29.5 s

Agent:
- `buscar` consulta: geolocalización empleados vehículo → LOPDGDD-art-89, LOPDGDD-df-13, LOPDGDD-df-14, LOPDGDD-art-87, RGPD-cons-30, LOPDGDD-art-88
- `leer` ids: ['LOPDGDD-art-87', 'LOPDGDD-df-13'] → LOPDGDD-art-87, LOPDGDD-df-13
- `buscar` consulta: geolocalización empleados → LOPDGDD-df-13, LOPDGDD-art-89, LOPDGDD-df-14, LOPDGDD-art-87, LOPDGDD-art-88, RGPD-art-88
- `leer` ids: ['RGPD-art-88'] → RGPD-art-88
- `terminar` articulos: ['LOPDGDD-df-13', 'RGPD-art-88'], falta: No se especifica una prohibición o autorización absoluta de la geolocalización por GPS en el texto, pero se establece el marco legal para su regulación., regla: LOPDGDD-df-13.3 → regla: LOPDGDD-df-13.3

> La legislación permite que la empresa establezca normas específicas para proteger tus derechos y libertades en el entorno laboral, especialmente en lo que respecta a la gestión, planificación y organización del trabajo[RGPD-art-88 §1]. Estas normas deben incluir medidas para proteger tu dignidad, tus intereses legítimos y tus derechos fundamentales, con especial atención a la transparencia y a los sistemas de supervisión en el lugar de trabajo[RGPD-art-88 §2].
> 
> En España, la LOPDGDD concreta y adapta estas posibilidades permitiendo que los trabajadores tengan derecho a la intimidad frente al uso de dispositivos de geolocalización, siempre que se cumpla con la legislación vigente en materia de protección de datos y garantía de derechos digitales[LOPDGDD-df-13 §3].
> 
> Los apartados proporcionados no indican si la empresa puede o no rastrear la furgoneta específicamente, ya que no detallan las condiciones exactas de la "legislación vigente" a la que se refiere el texto. Falta información sobre qué medidas concretas deben tomarse para que ese uso de geolocalización sea legal.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: no · cited: no · 36.7 s

Agent:
- `buscar` consulta: plazo de conservación videovigilancia → LOPDGDD-art-89, LOPDGDD-art-64, LOPDGDD-dt-5, RGPD-art-42, RGPD-cons-137, LOPDGDD-art-20
- `buscar` consulta: principios de limitación del plazo de conservación → RGPD-art-5, RGPD-art-18, RGPD-art-89, RGPD-art-23, LOPDGDD-art-16, RGPD-art-47
- `leer` ids: ['RGPD-art-5', 'LOPDGDD-art-89'] → RGPD-art-5, LOPDGDD-art-89
- `buscar` consulta: plazo de conservación de imágenes de videovigilancia → LOPDGDD-art-89, LOPDGDD-art-64, RGPD-art-42, RGPD-cons-137, LOPDGDD-dt-5, LOPDGDD-art-20
- `terminar` articulos: ['RGPD-art-5', 'LOPDGDD-art-89'], falta: No se especifica un número de días exacto en el texto de la ley (por ejemplo, 30 días), sino que se remite al principio de limitación del plazo de conservación., regla: RGPD-art-5.6 → regla: RGPD-art-5.6

> Los datos personales deben conservarse durante no más tiempo del necesario para los fines del tratamiento[RGPD-art-5 §6]. No obstante, se pueden mantener durante periodos más largos si se tratan exclusivamente con fines de archivo en interés público, investigación científica o histórica, o fines estadísticos[RGPD-art-5 §6].
> 
> En cuanto a la grabación de sonidos en el lugar de trabajo, la ley española establece que su supresión debe realizarse atendiendo a lo dispuesto en el apartado 3 del artículo 22 de la LOPDGDD[LOPDGDD-art-89 §4].
> 
> Los apartados proporcionados no indican un número de días o meses específicos para la conservación de las grabaciones de las cámaras de seguridad, ya que la normativa se basa en el principio de necesidad y finalidad. Falta información sobre el periodo de tiempo concreto que la autoridad de control o la normativa específica de seguridad privada determine para cada caso.

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: no · cited: no · 29.1 s

> Tienes derecho a oponerte en cualquier momento a que tus datos personales se utilicen para fines de mercadotecnia directa, lo que incluye la elaboración de perfiles relacionados con dicha publicidad[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho de oposición, la empresa está obligada a dejar de tratar tus datos para esos fines específicos[RGPD-art-21 §3].
> 
> Este derecho debe informarse claramente al usuario y de forma destacada en el momento de la primera comunicación[RGPD-art-21 §4][RGPD-cons-70 §1]. Además, puedes ejercer este derecho de manera gratuita y en cualquier momento[RGPD-cons-70 §1].
> 
> Si el tratamiento de tus datos ya no es necesario para los fines originales, si retiras tu consentimiento o si te opones al tratamiento según lo establecido en el artículo 21, tienes derecho a solicitar la supresión de tus datos[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3][RGPD-art-17 §4].
> 
> Si los datos han sido publicados y tienes derecho a su supresión, el responsable del tratamiento debe tomar medidas razonables para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces o copias de tu información[RGPD-art-17 §8].
> 
> No obstante, el derecho de supresión no se aplicará si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir con una obligación legal, para misiones de interés público o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §14].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: no · cited: no · **“not enough”** · 24.9 s

Agent:
- `buscar` consulta: tratamiento de datos canal denuncias internas → LOPDGDD-art-10, LOPDGDD-art-22, RGPD-art-10, LOPDGDD-art-38, LOPDGDD-art-23, LOPDGDD-art-27
- `leer` ids: ['RGPD-art-10', 'LOPDGDD-art-27'] → RGPD-art-10, LOPDGDD-art-27
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-78, RGPD-cons-75, RGPD-cons-19, RGPD-cons-116
- `buscar` consulta: tratamiento de datos denuncias protección de datos → LOPDGDD-art-10, RGPD-cons-19, RGPD-art-10, RGPD-cons-89, RGPD-cons-78, RGPD-cons-38
- `terminar` articulos: ['RGPD-art-10', 'LOPDGDD-art-27'], falta: No se encuentra una regla específica que regule el tratamiento de datos en canales de denuncias internas (whistleblowing) de forma directa, más allá de las restricciones generales para datos de naturaleza penal o infracciones administrativas., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se encuentra una regla específica que regule el tratamiento de datos en canales de denuncias internas (whistleblowing) de forma directa, más allá de las restricciones generales para datos de naturaleza penal o infracciones administrativas. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: no · cited: no · 56.1 s

> El plazo para sancionar una infracción depende del importe de la multa que se imponga, ya que la normativa española establece diferentes periodos de prescripción según la cuantía.
> 
> Si la sanción es de 40.000 euros o menos, el plazo es de un año[LOPDGDD-art-78 §2]. Para sanciones que se sitúen entre los 40.001 y 300.000 euros, el plazo es de dos años[LOPDGDD-art-78 §3]. En el caso de infracciones muy graves que superen los 300.000 euros, el plazo de prescripción es de tres años[LOPDGDD-art-78 §4].
> 
> Este tiempo empieza a contar desde el día siguiente a que la resolución sea ejecutable o se agote el plazo para recurrirla[LOPDGDD-art-78 §5]. Además, el plazo se interrumpe si se inicia el procedimiento de ejecución con conocimiento del interesado[LOPDGDD-art-78 §6].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: no · cited: no · 30.0 s

> Tienes derecho a que se supriman los datos personales que hayas facilitado para su publicación en servicios de redes sociales y servicios de la sociedad de la información equivalentes mediante una simple solicitud[LOPDGDD-art-94 §1].
> 
> Si los datos fueron proporcionados por terceros, también puedes solicitar su supresión cuando sean inadecuados, inexactos, no pertinentes, no actualizados o excesivos, o cuando hayan dejado de serlo por el paso del tiempo, teniendo en cuenta el propósito original del tratamiento, el tiempo transcurrido y el interés público de la información[LOPDGDD-art-94 §2]. Asimismo, puedes solicitar la supresión si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos por parte del servicio[LOPDGDD-art-94 §3].
> 
> El Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la conservación de esos datos infringe la normativa[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, aunque ya no seas menor[RGPD-cons-65 §1]. No obstante, la retención de los datos puede ser legal si es necesaria para la libertad de expresión e información, el cumplimiento de una obligación legal, misiones de interés público o fines de investigación y estadísticas[RGPD-cons-65 §1].
> 
> Si los datos fueron facilitados por ti o por terceros durante tu minoría de edad, el prestador debe suprimirlos sin demora tras tu solicitud, sin necesidad de cumplir con los requisitos de inexactitud o falta de relevancia que se aplican a los datos de adultos[LOPDGDD-art-94 §5].
> 
> Los textos proporcionados no mencionan específicamente el procedimiento para solicitar la eliminación de resultados de búsqueda en buscadores como Google, pero sí establecen los derechos de supresión y el derecho al olvido que fundamentan tu petición.

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 19.5 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se podrán destruir los datos si existe una obligación legal de conservarlos; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otra parte, el encargado del tratamiento tiene la posibilidad de conservar los datos, siempre que estén debidamente bloqueados, mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
