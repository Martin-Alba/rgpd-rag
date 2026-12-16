# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `fallback` · **expected articles hidden (search and agent)**. Generated with `rgpd-rag eval-answers --without-expected`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Refused by the model | 0 |
| Answered / “not enough” | 8 / 24 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 74 / 0 |
| **Expected article in the initial search (0)** | |
| · cites it | — |
| · “not enough” (false alarm) | — |
| **Expected article not in the initial search (32)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 75% |
| · answered without it (may mislead) | 8 |
| Agent used / found a rule | 25 / 1 |
| Total time, median / max | 22.8 s / 56.0 s |
| Context check, median | 10.5 s |
| Agent, median | 9.2 s |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: no · cited: no · **“not enough”** · 20.2 s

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

Expected: RGPD-art-5 · in the search: no · cited: no · **“not enough”** · 14.6 s

Agent:
- `buscar` consulta: principios relativos al tratamiento de datos personales → RGPD-cons-2, RGPD-cons-39, RGPD-cons-78, RGPD-art-1, RGPD-cons-10, RGPD-cons-4
- `buscar` consulta: principios de tratamiento de datos → RGPD-cons-39, RGPD-cons-78, RGPD-art-25, RGPD-cons-4, RGPD-cons-26, LOPDGDD-art-8
- `buscar` consulta: principios de protección de datos → RGPD-cons-2, RGPD-cons-26, RGPD-cons-78, RGPD-cons-4, RGPD-art-25, RGPD-art-1
- `buscar` consulta: principios de tratamiento de datos personales RGPD → RGPD-art-1, RGPD-cons-78, RGPD-cons-2, RGPD-cons-10, RGPD-cons-4, RGPD-art-25
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · **“not enough”** · 17.9 s

Agent:
- `buscar` consulta: bases de legitimación tratamiento de datos → RGPD-cons-40, RGPD-cons-47, LOPDGDD-art-8, LOPDGDD-art-19, LOPDGDD-art-9, RGPD-cons-46
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → LOPDGDD-art-8 (no encontrados: RGPD-art-6)
- `leer` ids: ['RGPD-art-6'] → nada nuevo (no encontrados: RGPD-art-6)
- `buscar` consulta: bases de legitimación RGPD → RGPD-art-42, RGPD-art-45, RGPD-art-57, RGPD-art-4, RGPD-art-47, RGPD-art-43
- `buscar` consulta: bases de legitimación tratamiento de datos personales → RGPD-cons-40, LOPDGDD-art-8, RGPD-cons-47, RGPD-cons-46, LOPDGDD-art-19, RGPD-art-9
- `terminar` articulos: ['RGPD-art-6', 'LOPDGDD-art-8'], falta: No se pudo acceder al texto del RGPD-art-6 para confirmar todas las bases de legitimación (como el interés legítimo o la ejecución de un contrato), pero la LOPDGDD-art-8 confirma la obligación legal y el interés público., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se pudo acceder al texto del RGPD-art-6 para confirmar todas las bases de legitimación (como el interés legítimo o la ejecución de un contrato), pero la LOPDGDD-art-8 confirma la obligación legal y el interés público. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: no · cited: no · **“not enough”** · 17.9 s

Agent:
- `buscar` consulta: retirada del consentimiento → RGPD-cons-42, RGPD-cons-32, RGPD-art-58, RGPD-cons-65, RGPD-cons-171, LOPDGDD-art-6
- `leer` ids: ['RGPD-art-7', 'LOPDGDD-art-6'] → LOPDGDD-art-6 (no encontrados: RGPD-art-7)
- `leer` ids: ['RGPD-art-7'] → nada nuevo (no encontrados: RGPD-art-7)
- `buscar` consulta: retirar consentimiento → RGPD-cons-32, RGPD-cons-42, RGPD-art-58, RGPD-cons-65, LOPDGDD-art-6, RGPD-cons-171
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 18.8 s

Agent:
- `buscar` consulta: categorías especiales de datos salud → RGPD-cons-53, RGPD-cons-54, RGPD-cons-52, LOPDGDD-da-17, LOPDGDD-df-5, RGPD-cons-51
- `buscar` consulta: bases de legitimación tratamiento datos de salud → LOPDGDD-da-17, RGPD-cons-53, RGPD-cons-54, RGPD-cons-46, RGPD-cons-40, RGPD-art-6
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: no · cited: no · **“not enough”** · 26.3 s

Agent:
- `buscar` consulta: deber de información al interesado recogida de datos → RGPD-art-15, RGPD-art-14, RGPD-cons-61, RGPD-cons-63, RGPD-cons-59, RGPD-cons-57
- `leer` ids: ['RGPD-art-13', 'RGPD-art-14'] → RGPD-art-14 (no encontrados: RGPD-art-13)
- `buscar` consulta: deber de información al interesado recogida de datos directamente del interesado → RGPD-art-15, RGPD-cons-61, RGPD-cons-63, RGPD-art-14, RGPD-cons-59, RGPD-art-12
- `leer` ids: ['RGPD-art-13', 'RGPD-art-12'] → RGPD-art-12 (no encontrados: RGPD-art-13)
- `buscar` consulta: deber de información al interesado recogida de datos directamente del interesado artículo 13 → LOPDGDD-art-13, RGPD-art-15, RGPD-art-12, RGPD-art-14, LOPDGDD-da-10, LOPDGDD-da-2
- `leer` ids: ['RGPD-art-13'] → nada nuevo (no encontrados: RGPD-art-13)
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: no · cited: no · **“not enough”** · 26.4 s

Agent:
- `buscar` consulta: derecho de acceso plazos respuesta → LOPDGDD-art-13, RGPD-cons-59, RGPD-art-15, LOPDGDD-art-64, LOPDGDD-art-69, LOPDGDD-df-6
- `leer` ids: ['RGPD-art-15', 'LOPDGDD-art-13'] → RGPD-art-15, LOPDGDD-art-13
- `buscar` consulta: plazo de respuesta derecho de acceso → LOPDGDD-art-13, LOPDGDD-art-64, RGPD-cons-59, RGPD-art-15, LOPDGDD-art-65, LOPDGDD-df-6
- `buscar` consulta: plazo de respuesta ejercicio de derechos → RGPD-cons-59, LOPDGDD-art-64, LOPDGDD-art-69, RGPD-cons-137, LOPDGDD-art-12, LOPDGDD-art-65
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: no · cited: no · **“not enough”** · 19.1 s

Agent:
- `buscar` consulta: derecho de supresión → RGPD-cons-66, LOPDGDD-art-94, RGPD-cons-65, RGPD-cons-73, LOPDGDD-art-93, RGPD-art-18
- `buscar` consulta: derecho de supresión de datos → LOPDGDD-art-94, RGPD-cons-66, RGPD-cons-65, LOPDGDD-art-93, RGPD-cons-73, RGPD-art-18
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: no · cited: no · **“not enough”** · 16.5 s

Agent:
- `buscar` consulta: derecho a la portabilidad de los datos → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-73, RGPD-cons-68, RGPD-art-45, RGPD-art-15
- `buscar` consulta: derecho a la portabilidad del tratamiento → LOPDGDD-art-4, LOPDGDD-art-95, RGPD-cons-68, RGPD-cons-63, RGPD-art-28, LOPDGDD-da-17
- `buscar` consulta: derecho de portabilidad del interesado → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-68, RGPD-art-15, RGPD-art-80, RGPD-art-49
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: no · cited: no · **“not enough”** · 27.6 s

Agent:
- `buscar` consulta: decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-cons-127, RGPD-art-35, LOPDGDD-art-18, RGPD-art-45
- `buscar` consulta: perfilado y decisiones individuales automatizadas → RGPD-cons-71, RGPD-art-4, RGPD-cons-72, LOPDGDD-art-18, RGPD-cons-67, LOPDGDD-art-11
- `buscar` consulta: procesamiento de datos personales para la toma de decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-cons-29, RGPD-art-9, RGPD-art-35, LOPDGDD-art-23
- `buscar` consulta: derecho a no ser objeto de una decisión basada únicamente en el tratamiento automatizado de datos personales → RGPD-cons-71, RGPD-art-21, RGPD-cons-70, RGPD-art-18, LOPDGDD-art-23, RGPD-cons-67
- `leer` ids: ['RGPD-art-21', 'RGPD-art-22'] → RGPD-art-21 (no encontrados: RGPD-art-22)
- `buscar` consulta: decisiones individuales automatizadas derecho a intervención humana → RGPD-cons-71, LOPDGDD-art-18, RGPD-cons-63, RGPD-cons-67, RGPD-cons-73, RGPD-art-15
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: no · cited: no · **“not enough”** · 15.8 s

Agent:
- `buscar` consulta: privacidad desde el diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-58, RGPD-cons-2, RGPD-cons-38, RGPD-cons-28
- `buscar` consulta: principios de protección de datos diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-26, RGPD-cons-2, RGPD-art-5, RGPD-cons-58
- `leer` ids: ['RGPD-art-5'] → RGPD-art-5
- `buscar` consulta: privacidad por diseño y por defecto → RGPD-cons-78, RGPD-cons-75, RGPD-cons-4, RGPD-cons-73, RGPD-cons-38, RGPD-cons-50
- `buscar` consulta: obligaciones del responsable diseño y por defecto → RGPD-art-82, RGPD-cons-146, LOPDGDD-art-28, RGPD-cons-74, RGPD-cons-79, RGPD-art-47
- `buscar` consulta: privacidad por diseño y por defecto obligaciones → RGPD-cons-78, LOPDGDD-art-5, RGPD-cons-73, RGPD-cons-108, RGPD-cons-50, RGPD-cons-4
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: no · cited: no · **“not enough”** · 25.7 s

Agent:
- `buscar` consulta: obligaciones contractuales encargado tratamiento → RGPD-cons-81, LOPDGDD-dt-5, RGPD-art-26, LOPDGDD-art-28, RGPD-cons-146, LOPDGDD-art-29
- `leer` ids: ['RGPD-art-28', 'LOPDGDD-art-28'] → LOPDGDD-art-28 (no encontrados: RGPD-art-28)
- `buscar` consulta: contrato encargado tratamiento obligaciones → LOPDGDD-dt-5, RGPD-cons-81, RGPD-cons-80, LOPDGDD-art-77, LOPDGDD-art-73, RGPD-cons-95
- `leer` ids: ['RGPD-cons-80', 'RGPD-cons-81', 'LOPDGDD-dt-5'] → RGPD-cons-80, RGPD-cons-81, LOPDGDD-dt-5
- `buscar` consulta: obligaciones contrato encargado tratamiento RGPD → RGPD-cons-81, RGPD-art-26, RGPD-art-24, RGPD-art-27, RGPD-cons-80, RGPD-cons-82
- `buscar` consulta: obligaciones contrato encargado tratamiento artículo → RGPD-cons-81, LOPDGDD-dt-5, LOPDGDD-art-28, RGPD-art-26, LOPDGDD-art-29, RGPD-art-27
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: no · cited: no · **“not enough”** · 11.8 s

Agent:
- `buscar` consulta: registro de actividades de tratamiento → RGPD-cons-82, LOPDGDD-da-12, LOPDGDD-art-10, RGPD-art-9, LOPDGDD-da-17, LOPDGDD-art-22
- `buscar` consulta: obligación de registro de actividades de tratamiento → RGPD-cons-82, RGPD-cons-89, LOPDGDD-art-28, LOPDGDD-art-22, RGPD-art-24, RGPD-art-9
- `buscar` consulta: obligación de mantenimiento de registros de actividades de tratamiento → RGPD-cons-82, RGPD-cons-89, RGPD-cons-158, LOPDGDD-art-28, LOPDGDD-art-27, RGPD-art-24
- `buscar` consulta: obligación de registro de actividades de tratamiento por el responsable → RGPD-cons-82, RGPD-art-24, LOPDGDD-art-28, RGPD-cons-74, RGPD-cons-89, RGPD-cons-79
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: no · cited: no · 28.5 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-cons-85 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento de la violación[RGPD-cons-85 §1]. Si no es posible cumplir con ese plazo de 72 horas, se debe informar de los motivos de la demora y se puede ir dando la información por fases[RGPD-cons-85 §1].
> 
> No es obligatorio notificar a la autoridad si el responsable puede demostrar que la violación no supone un riesgo para los derechos y libertades de las personas[RGPD-cons-85 §1]. Además, se debe verificar que se han aplicado las medidas de protección y organización adecuadas para detectar la violación y comunicar la noticia rápidamente[RGPD-cons-87 §1].
> 
> Por otro lado, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable también debe comunicárselo al interesado sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1]. Esta comunicación debe hacerse en un lenguaje claro y sencillo, explicando qué ha pasado y qué medidas se han tomado para solucionarlo[RGPD-cons-86 §1][RGPD-art-34 §2].
> 
> No será necesario avisar al interesado si se han tomado medidas técnicas (como el cifrado) que hagan los datos ilegibles para terceros, si se han tomado medidas posteriores que eliminen el riesgo, o si la comunicación individual supone un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública[RGPD-art-34 §3][RGPD-art-34 §4][RGPD-art-34 §5][RGPD-art-34 §6].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: no · cited: no · **“not enough”** · 17.1 s

Agent:
- `buscar` consulta: notificación a los interesados violación seguridad datos personales → RGPD-art-33, RGPD-cons-87, RGPD-cons-88, RGPD-cons-85, RGPD-cons-86, LOPDGDD-art-73
- `leer` ids: ['RGPD-art-33', 'RGPD-cons-87'] → RGPD-art-33, RGPD-cons-87
- `buscar` consulta: notificación a los interesados violación seguridad datos personales → búsqueda repetida
- `buscar` consulta: notificación a los interesados violación de seguridad → RGPD-art-33, RGPD-cons-87, RGPD-cons-88, RGPD-cons-86, RGPD-cons-85, LOPDGDD-da-9
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: no · cited: no · **“not enough”** · 11.3 s

Agent:
- `buscar` consulta: evaluación de impacto protección de datos → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-92, RGPD-cons-95, RGPD-cons-94
- `buscar` consulta: obligación de evaluación de impacto → RGPD-cons-90, RGPD-cons-84, RGPD-cons-95, RGPD-art-57, RGPD-cons-93, RGPD-cons-89
- `buscar` consulta: evaluación de impacto en protección de datos artículo → RGPD-cons-90, RGPD-cons-84, RGPD-cons-92, RGPD-cons-91, RGPD-cons-76, RGPD-cons-95
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: no · cited: no · **“not enough”** · 17.8 s

Agent:
- `buscar` consulta: designación de delegado de protección de datos → LOPDGDD-art-35, RGPD-art-39, LOPDGDD-art-36, RGPD-art-38, LOPDGDD-art-37, LOPDGDD-art-73
- `leer` ids: ['RGPD-art-37', 'LOPDGDD-art-35'] → LOPDGDD-art-35 (no encontrados: RGPD-art-37)
- `buscar` consulta: obligación de designación de delegado de protección de datos → LOPDGDD-art-35, RGPD-art-39, LOPDGDD-art-36, RGPD-art-38, LOPDGDD-art-73, LOPDGDD-art-37
- `buscar` consulta: obligación de designar delegado de protección de datos por tipo de actividad → LOPDGDD-art-35, RGPD-art-39, RGPD-art-38, LOPDGDD-art-36, LOPDGDD-art-73, LOPDGDD-da-16
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 15.5 s

Agent:
- `buscar` consulta: transferencia internacional de datos fuera de la UE → LOPDGDD-art-40, LOPDGDD-art-42, RGPD-cons-101, LOPDGDD-da-13, LOPDGDD-da-5, RGPD-cons-102
- `leer` ids: ['LOPDGDD-art-40', 'RGPD-art-45'] → LOPDGDD-art-40 (no encontrados: RGPD-art-45)
- `buscar` consulta: transferencias internacionales de datos fuera del Espacio Económico Europeo → LOPDGDD-art-40, LOPDGDD-art-42, LOPDGDD-da-13, RGPD-cons-101, LOPDGDD-da-5, RGPD-cons-102
- `buscar` consulta: transferencias internacionales de datos RGPD → LOPDGDD-art-40, RGPD-art-49, RGPD-cons-102, RGPD-art-96, RGPD-art-48, LOPDGDD-art-42
- `leer` ids: ['RGPD-art-45', 'RGPD-art-46'] → nada nuevo (no encontrados: RGPD-art-45, RGPD-art-46)
- `buscar` consulta: transferencias de datos personales a terceros países → RGPD-cons-115, RGPD-cons-101, RGPD-cons-102, RGPD-art-48, RGPD-cons-107, LOPDGDD-art-42
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: no · cited: no · **“not enough”** · 25.7 s

Agent:
- `buscar` consulta: cuantía de las multas por infracciones de protección de datos → LOPDGDD-art-76, LOPDGDD-art-27, LOPDGDD-art-77, LOPDGDD-art-72, LOPDGDD-art-24, LOPDGDD-df-7
- `leer` ids: ['RGPD-art-83', 'LOPDGDD-art-76'] → LOPDGDD-art-76 (no encontrados: RGPD-art-83)
- `buscar` consulta: multas infracciones RGPD → RGPD-cons-148, RGPD-art-84, RGPD-cons-150, RGPD-cons-149, LOPDGDD-art-76, RGPD-cons-152
- `leer` ids: ['RGPD-art-83', 'RGPD-art-84'] → RGPD-art-84 (no encontrados: RGPD-art-83)
- `buscar` consulta: multas administrativas infracciones RGPD artículo 83 → RGPD-cons-148, RGPD-cons-150, RGPD-art-84, RGPD-cons-152, LOPDGDD-art-27, LOPDGDD-art-76
- `terminar` articulos: ['RGPD-art-83', 'LOPDGDD-art-76'], falta: No se ha podido acceder al texto del artículo 83 del RGPD para confirmar las cuantías exactas, aunque el artículo 76 de la LOPDGDD remite a él., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se ha podido acceder al texto del artículo 83 del RGPD para confirmar las cuantías exactas, aunque el artículo 76 de la LOPDGDD remite a él. Revisa los artículos recuperados o reformula la pregunta.

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: no · cited: no · **“not enough”** · 23.1 s

Agent:
- `buscar` consulta: derecho a indemnización daños y perjuicios protección de datos → RGPD-art-16, RGPD-cons-142, RGPD-cons-146, RGPD-art-15, LOPDGDD-art-14, RGPD-cons-65
- `buscar` consulta: responsabilidad civil daños y perjuicios protección de datos → RGPD-cons-146, RGPD-cons-85, RGPD-cons-75, RGPD-cons-108, RGPD-art-47, LOPDGDD-art-28
- `buscar` consulta: derecho a la reparación del daño responsabilidad responsable tratamiento → RGPD-cons-146, RGPD-art-26, RGPD-cons-79, RGPD-art-62, RGPD-art-79, RGPD-art-24
- `leer` ids: ['RGPD-art-79', 'RGPD-art-24'] → RGPD-art-79, RGPD-art-24
- `buscar` consulta: derecho a la indemnización por daños y perjuicios responsabilidad civil → RGPD-cons-146, RGPD-cons-142, RGPD-art-79, LOPDGDD-art-14, RGPD-art-62, LOPDGDD-art-13
- `terminar` articulos: ['RGPD-art-79', 'RGPD-art-24'], falta: No se especifica una regla directa de indemnización económica automática en el texto de los artículos consultados, aunque el RGPD-art-79 garantiza el derecho a la tutela judicial efectiva para reclamar daños por vulneración de derechos., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica una regla directa de indemnización económica automática en el texto de los artículos consultados, aunque el RGPD-art-79 garantiza el derecho a la tutela judicial efectiva para reclamar daños por vulneración de derechos. Revisa los artículos recuperados o reformula la pregunta.

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: no · cited: no · **“not enough”** · 22.2 s

Agent:
- `buscar` consulta: consentimiento de menores de edad → RGPD-cons-32, RGPD-art-7, LOPDGDD-art-6, RGPD-cons-42, LOPDGDD-art-92, LOPDGDD-art-84
- `leer` ids: ['RGPD-art-8', 'LOPDGDD-art-84'] → LOPDGDD-art-84 (no encontrados: RGPD-art-8)
- `buscar` consulta: edad de consentimiento de los menores → LOPDGDD-art-84, LOPDGDD-art-12, LOPDGDD-art-92, LOPDGDD-da-19, LOPDGDD-art-73, RGPD-cons-38
- `buscar` consulta: edad de consentimiento para el tratamiento de datos de menores → RGPD-cons-38, LOPDGDD-art-92, LOPDGDD-art-84, LOPDGDD-art-73, LOPDGDD-art-6, RGPD-art-7
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: no · cited: no · **“not enough”** · 23.5 s

Agent:
- `buscar` consulta: tratamiento de comunicaciones electrónicas ámbito laboral → RGPD-art-88, LOPDGDD-art-19, RGPD-cons-155, LOPDGDD-art-90, RGPD-art-35, RGPD-cons-168
- `leer` ids: ['RGPD-art-88', 'LOPDGDD-art-90'] → RGPD-art-88, LOPDGDD-art-90
- `buscar` consulta: tratamiento de comunicaciones electrónicas empleados → LOPDGDD-art-19, RGPD-art-88, LOPDGDD-da-9, LOPDGDD-art-33, RGPD-cons-168, LOPDGDD-da-17
- `buscar` consulta: tratamiento de comunicaciones electrónicas empleados privacidad → LOPDGDD-art-19, RGPD-art-88, LOPDGDD-art-90, LOPDGDD-da-11, LOPDGDD-da-9, LOPDGDD-art-24
- `leer` ids: ['LOPDGDD-da-11'] → LOPDGDD-da-11
- `terminar` articulos: ['RGPD-art-88', 'LOPDGDD-art-90', 'LOPDGDD-da-11'], falta: No se encuentra una regla específica que autorice o prohíba explícitamente al jefe leer los correos electrónicos de un trabajador en el texto de la LOPDGDD o el RGPD. El RGPD-art-88 permite a los Estados miembros establecer normas específicas para el ámbito laboral, y la LOPDGDD-art-90 regula la geolocalización, pero ninguna de las normas consultadas contiene la regla directa sobre el contenido de las comunicaciones electrónicas privadas en el trabajo., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se encuentra una regla específica que autorice o prohíba explícitamente al jefe leer los correos electrónicos de un trabajador en el texto de la LOPDGDD o el RGPD. El RGPD-art-88 permite a los Estados miembros establecer normas específicas para el ámbito laboral, y la LOPDGDD-art-90 regula la geolocalización, pero ninguna de las normas consultadas contiene la regla directa sobre el contenido de las comunicaciones electrónicas privadas en el trabajo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: no · cited: no · 28.2 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan ciertas condiciones y finalidades. Las personas físicas o jurídicas pueden realizar tratamientos de imágenes mediante sistemas de cámaras para preservar la seguridad de las personas, de los bienes y de las instalaciones[LOPDGDD-art-22 §1].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, especialmente para la gestión del trabajo, la salud y seguridad, y la protección de bienes de empleados o clientes[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los intereses legítimos de los trabajadores, con especial atención a la transparencia[RGPD-art-88 §2].
> 
> La ley española concreta y adapta estas normas permitiendo que el empleador acceda a los contenidos de los dispositivos digitales solo para controlar el cumplimiento de las obligaciones laborales o estatutarias y para garantizar la integridad de los dispositivos[LOPDGDD-art-87 §2]. Además, el empleador debe establecer criterios de uso que respeten la intimidad de los trabajadores, participando en su elaboración los representantes de los trabajadores[LOPDGDD-art-87 §3]. Si se permite el uso privado de dispositivos, el empleador debe especificar los usos autorizados y establecer garantías para preservar la intimidad[LOPDGDD-art-87 §4].
> 
> Es obligatorio informar a los trabajadores sobre los criterios de utilización de estos dispositivos[LOPDGDD-art-87 §5]. Asimismo, el tratamiento por parte del empleador de datos obtenidos mediante cámaras o videocámaras se somete específicamente a lo dispuesto en el artículo 89 de la ley orgánica[LOPDGDD-art-22 §12].
> 
> Los trabajadores tienen derecho a la protección de su intimidad en el uso de dispositivos digitales, a la desconexión digital y a la intimidad frente al uso de dispositivos de videovigilancia y geolocalización[LOPDGDD-df-13 §3].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: no · cited: no · 31.5 s

Agent:
- `buscar` consulta: derecho a la desconexión laboral → LOPDGDD-df-13, RGPD-art-88, RGPD-cons-155, LOPDGDD-art-87, RGPD-art-17, LOPDGDD-art-13
- `leer` ids: ['LOPDGDD-df-13', 'RGPD-art-88', 'LOPDGDD-art-87'] → LOPDGDD-df-13, RGPD-art-88, LOPDGDD-art-87
- `terminar` articulos: ['LOPDGDD-df-13', 'RGPD-art-88', 'LOPDGDD-art-87'], regla: LOPDGDD-df-13.3 → regla: LOPDGDD-df-13.3

> Los trabajadores tienen derecho a la intimidad en el uso de los dispositivos digitales que les proporciona su empleador, así como al derecho de desconexión digital[LOPDGDD-df-13 §3][LOPDGDD-art-87 §1].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros creen normas más específicas para proteger los derechos y libertades de los trabajadores en el entorno laboral, especialmente para garantizar la dignidad humana y la transparencia en los sistemas de supervisión[RGPD-art-88 §1][RGPD-art-88 §2]. La LOPDGDD concreta esta posibilidad estableciendo que el empleador solo puede acceder a los contenidos de los dispositivos para controlar el cumplimiento de las obligaciones laborales o para asegurar que el equipo funcione correctamente[LOPDGDD-art-87 §2].
> 
> Para que el uso de estos dispositivos sea legal, la empresa debe fijar criterios de uso que respeten la intimidad y los derechos fundamentales, y en la elaboración de estas normas deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3]. Además, si se permite el uso privado de los dispositivos, la empresa debe especificar qué usos están autorizados y establecer garantías para proteger la privacidad del trabajador[LOPDGDD-art-87 §4]. Finalmente, es obligatorio que se te informe sobre estos criterios de utilización[LOPDGDD-art-87 §5].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: no · cited: no · 30.0 s

> Sí, puedes solicitar el acceso a los contenidos y decidir sobre su mantenimiento o eliminación, siempre que seas una persona vinculada al fallecido por razones familiares o de hecho, o seas su heredero[LOPDGDD-art-96 §2]. Estas personas pueden dirigirse a los prestadores de servicios para dar instrucciones sobre el uso, destino o supresión de los datos[LOPDGDD-art-96 §2].
> 
> Sin embargo, existe una excepción: no podrás acceder ni solicitar cambios si la persona fallecida lo prohibió expresamente o si una ley así lo establece, aunque esta prohibición no te quita el derecho a acceder al caudal relicto[LOPDGDD-art-96 §3]. También pueden ejercer estas facultades el albaceas testamentario o la persona designada por el fallecido para cumplir instrucciones[LOPDGDD-art-96 §4]. En el caso de menores fallecidos, estas funciones pueden ejercerlas sus representantes legales o el Ministerio Fiscal[LOPDGDD-art-96 §5], y en personas con discapacidad, quienes hayan sido designados para funciones de apoyo[LOPDGDD-art-96 §6].
> 
> Si el fallecido dejó instrucciones específicas sobre su perfil en redes sociales o servicios similares, estas deben respetarse[LOPDGDD-art-96 §7]. En ese caso, el responsable del servicio debe borrar el perfil sin demora tras recibir la solicitud[LOPDGDD-art-96 §8].
> 
> Es importante notar que la LOPDGDD regula específicamente el "testamento digital" para personas fallecidas, mientras que el RGPD establece el derecho general de supresión (derecho al olvido) para cualquier interesado, incluyendo casos donde los datos ya no sean necesarios o se haya retirado el consentimiento[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: no · cited: no · **“not enough”** · 22.4 s

Agent:
- `buscar` consulta: seguimiento de ubicación GPS trabajadores → LOPDGDD-df-13, LOPDGDD-art-87, LOPDGDD-art-89, LOPDGDD-df-14, LOPDGDD-art-88, RGPD-art-88
- `leer` ids: ['LOPDGDD-art-87', 'RGPD-art-88'] → LOPDGDD-art-87, RGPD-art-88
- `buscar` consulta: seguimiento de vehículos GPS empleados → LOPDGDD-art-53-bis, LOPDGDD-art-22, RGPD-cons-30, LOPDGDD-art-89, LOPDGDD-da-9, LOPDGDD-art-87
- `buscar` consulta: seguimiento de vehículos GPS empleados protección de datos → LOPDGDD-art-24, RGPD-cons-88, LOPDGDD-art-22, RGPD-cons-19, RGPD-cons-15, LOPDGDD-art-10
- `buscar` consulta: seguimiento de vehículos GPS empleados control de ubicación → LOPDGDD-art-22, RGPD-cons-30, RGPD-cons-123, LOPDGDD-art-53-bis, RGPD-art-42, LOPDGDD-art-89
- `leer` ids: ['LOPDGDD-art-22', 'RGPD-art-88'] → LOPDGDD-art-22
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: no · cited: no · **“not enough”** · 29.5 s

Agent:
- `buscar` consulta: plazo de conservación videovigilancia → LOPDGDD-art-89, LOPDGDD-art-64, LOPDGDD-dt-5, RGPD-art-42, RGPD-cons-137, LOPDGDD-art-20
- `buscar` consulta: principios de limitación del plazo de conservación → RGPD-art-5, RGPD-art-18, RGPD-art-89, RGPD-art-23, LOPDGDD-art-16, RGPD-art-47
- `leer` ids: ['RGPD-art-5', 'LOPDGDD-art-89'] → RGPD-art-5, LOPDGDD-art-89
- `buscar` consulta: artículo 22 LOPDGDD supresión de datos → LOPDGDD-art-15, RGPD-art-17, LOPDGDD-art-94, LOPDGDD-art-72, RGPD-art-19, LOPDGDD-art-74
- `leer` ids: ['LOPDGDD-art-22'] → nada nuevo (no encontrados: LOPDGDD-art-22)
- `buscar` consulta: artículo 22 LOPDGDD supresión de datos personales → RGPD-art-17, LOPDGDD-art-94, LOPDGDD-art-15, LOPDGDD-art-23, LOPDGDD-art-72, RGPD-art-19
- `terminar`  → sin terminar: no encontraba nada nuevo

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla: sus últimas búsquedas y lecturas no aportaban nada nuevo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: no · cited: no · 31.6 s

> Si los datos personales se utilizan para fines de mercadotecnia directa, tienes derecho a oponerte a ese tratamiento en cualquier momento y sin que te cobren nada por ello[RGPD-cons-70 §1]. Este derecho incluye la posibilidad de oponerte a la elaboración de perfiles que estén relacionadas con dicha publicidad[RGPD-cons-70 §1][RGPD-art-21 §2].
> 
> Cuando ejerzas este derecho de oposición, la empresa debe dejar de tratar tus datos para esos fines específicos[RGPD-art-21 §3]. El responsable del tratamiento solo podría continuar si demuestra que existen motivos legítimos imperiosos que pesen más que tus derechos y libertades, o si es necesario para defender reclamaciones[RGPD-art-21 §1].
> 
> Para que este derecho sea efectivo, la empresa debe informarte de él de manera explícita y clara, y debe presentarse de forma destacada en el momento de la primera comunicación contigo[RGPD-art-21 §4]. Además, si utilizas servicios de la sociedad de la información, puedes ejercer este derecho de oposición mediante medios automatizados[RGPD-art-21 §5].
> 
> Si los datos ya no son necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento según lo establecido en el artículo 21, tienes derecho a solicitar la supresión de tus datos[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3][RGPD-art-17 §4]. Si los datos ya han sido publicados, el responsable debe tomar medidas razonables para informar a otros responsables que traten esos datos sobre tu solicitud de supresión[RGPD-art-17 §8].
> 
> No obstante, este derecho de supresión no se aplicará si el tratamiento es necesario para ejercer la libertad de expresión, para cumplir una obligación legal, para misiones de interés público o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §14].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: no · cited: no · **“not enough”** · 30.4 s

Agent:
- `buscar` consulta: tratamiento de datos canal de denuncias → LOPDGDD-art-27, LOPDGDD-art-38, LOPDGDD-art-10, RGPD-art-77, LOPDGDD-art-23, LOPDGDD-art-20
- `buscar` consulta: tratamiento de datos de denuncias internas → LOPDGDD-art-10, RGPD-art-10, LOPDGDD-art-27, LOPDGDD-art-22, LOPDGDD-da-9, LOPDGDD-art-65
- `leer` ids: ['RGPD-art-10', 'LOPDGDD-art-10', 'LOPDGDD-art-27'] → RGPD-art-10, LOPDGDD-art-10, LOPDGDD-art-27
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-78, RGPD-cons-75, RGPD-cons-19, RGPD-cons-116
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos canal de denuncias → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-96, RGPD-art-40, LOPDGDD-art-38, RGPD-art-33
- `terminar` articulos: ['RGPD-art-10', 'LOPDGDD-art-10', 'LOPDGDD-art-27'], falta: No se ha encontrado una regla específica que regule exclusivamente el "canal de denuncias internas" como concepto único, pero el tratamiento de los datos de quienes denuncian (que suelen ser datos de naturaleza penal o infracciones) está regulado por el artículo 10 del RGPD y el artículo 10 de la LOPDGDD., regla: RGPD-art-10, LOPDGDD-art-10 → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se ha encontrado una regla específica que regule exclusivamente el "canal de denuncias internas" como concepto único, pero el tratamiento de los datos de quienes denuncian (que suelen ser datos de naturaleza penal o infracciones) está regulado por el artículo 10 del RGPD y el artículo 10 de la LOPDGDD. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: no · cited: no · 56.0 s

> Para determinar el plazo de prescripción de las sanciones, la normativa establece diferentes periodos dependiendo del importe de la multa. Las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4]. Por su parte, las sanciones por importe comprendido entre 40.001 y 300.000 euros prescriben a los dos años[LOPDGDD-art-78 §3]. Finalmente, las sanciones por importe igual o inferior a 40.000 euros prescriben en el plazo de un año[LOPDGDD-art-78 §2].
> 
> El plazo de prescripción comienza a contar desde el día siguiente a aquel en que la resolución que impone la sanción sea ejecutable o haya pasado el plazo para recurrirla[LOPDGDD-art-78 §5]. Además, este plazo se interrumpe si se inicia el procedimiento de ejecución con conocimiento del interesado, volviendo a correr si el procedimiento se paraliza más de seis meses por causas ajenas al infractor[LOPDGDD-art-78 §6].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: no · cited: no · 30.0 s

> Tienes derecho a solicitar que se supriman los datos personales que hayas facilitado para su publicación en servicios de redes sociales y servicios de la sociedad de la información equivalentes[LOPDGDD-art-94 §1].
> 
> Si los datos fueron facilitados por terceros, también puedes pedir su supresión cuando sean inadecuados, inexactos, no pertinentes, no actualizados o excesivos, o cuando hayan dejado de serlo por el paso del tiempo, teniendo en cuenta el propósito original del tratamiento y el interés público[LOPDGDD-art-94 §2]. Asimismo, puedes solicitar la supresión si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos por parte del servicio[LOPDGDD-art-94 §3].
> 
> En el marco general de la normativa europea, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la conservación de esos datos infringe la normativa[RGPD-cons-65 §1]. Esto incluye el derecho a que se supriman los datos si ya no son necesarios para los fines originales, si retiras el consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. El Reglamento destaca especialmente este derecho cuando el consentimiento se dio siendo menor de edad, permitiéndote ejercerlo incluso cuando ya seas adulto[RGPD-cons-65 §1].
> 
> No obstante, la retención de datos puede ser legal si es necesaria para la libertad de expresión e información, el cumplimiento de una obligación legal, misiones de interés público o fines de investigación y estadísticas[RGPD-cons-65 §1].
> 
> Los apartados proporcionados no especifican los procedimientos exactos para solicitar la eliminación de resultados de búsqueda en motores de búsqueda como Google, pero sí establecen los derechos de supresión en redes sociales y servicios equivalentes[LOPDGDD-art-94 §1][LOPDGDD-art-94 §2].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 20.7 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se podrán destruir los datos si existe una previsión legal que obligue a su conservación; en ese caso, deben devolverse al responsable, quien se encargará de garantizar su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por su parte, el encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
> 
> Los apartados proporcionados no indican qué sucede específicamente con los datos que han sido rectificados o suprimidos por el ejercicio del derecho al olvido, sino que se centran en el destino de los datos al finalizar la relación entre el responsable y el encargado.
