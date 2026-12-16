# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `fallback` · **expected articles hidden (search and agent)**. Generated with `rgpd-rag eval-answers --without-expected`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 13 / 19 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 109 / 0 |
| **Expected article in the initial search (0)** | |
| · cites it | — |
| · “not enough” (false alarm) | — |
| **Expected article not in the initial search (32)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 59% |
| · answered without it (may mislead) | 13 |
| Agent used / found a rule | 23 / 4 |
| Total time, median / max | 27.5 s / 54.5 s |
| Context check, median | 10.4 s |
| Agent, median | 10.9 s |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: no · cited: no · **“not enough”** · 20.2 s

Agent:
- `buscar` consulta: definición de dato personal → RGPD-cons-26, RGPD-cons-2, RGPD-art-1, RGPD-cons-162, RGPD-art-5, RGPD-cons-19
- `buscar` consulta: definición de tratamiento de datos personales → RGPD-art-9, LOPDGDD-art-8, LOPDGDD-art-19, RGPD-cons-19, RGPD-cons-78, RGPD-cons-46
- `buscar` consulta: concepto de dato personal → RGPD-cons-2, RGPD-cons-26, RGPD-art-1, RGPD-cons-4, RGPD-art-5, RGPD-cons-78
- `buscar` consulta: definición de tratamiento de datos personales en la LOPDGDD → LOPDGDD-art-8, LOPDGDD-art-19, LOPDGDD-dt-4, LOPDGDD-art-24, LOPDGDD-art-10, LOPDGDD-art-22
- `buscar` consulta: definición de datos personales en la LOPDGDD → LOPDGDD-da-10, LOPDGDD-art-8, LOPDGDD-art-1, LOPDGDD-da-14, LOPDGDD-art-19, LOPDGDD-dt-4
- `leer` ids: ['RGPD-art-1', 'LOPDGDD-art-1'] → RGPD-art-1, LOPDGDD-art-1
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: no · cited: no · **“not enough”** · 15.7 s

Agent:
- `buscar` consulta: principios relativos al tratamiento de datos → RGPD-cons-78, RGPD-cons-39, RGPD-art-25, RGPD-cons-4, RGPD-cons-10, RGPD-cons-2
- `buscar` consulta: principios de tratamiento de datos → RGPD-cons-39, RGPD-cons-78, RGPD-art-25, RGPD-cons-4, RGPD-cons-26, LOPDGDD-art-8
- `buscar` consulta: principios de protección de datos → RGPD-cons-2, RGPD-cons-26, RGPD-cons-78, RGPD-cons-4, RGPD-art-25, RGPD-art-1
- `buscar` consulta: principios de tratamiento → RGPD-cons-60, RGPD-cons-45, RGPD-cons-39, RGPD-art-6, RGPD-cons-168, RGPD-cons-44
- `buscar` consulta: principios de protección de datos RGPD → RGPD-art-1, RGPD-cons-2, RGPD-cons-78, RGPD-art-25, RGPD-cons-4, RGPD-art-47
- `buscar` consulta: principios de tratamiento de datos RGPD artículo → RGPD-art-25, RGPD-art-1, RGPD-art-2, RGPD-art-44, RGPD-art-9, RGPD-cons-2
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · **“not enough”** · 37.1 s

Initial answer discarded: it only cited recitals.

Agent:
- `buscar` consulta: bases de legitimación tratamiento datos → RGPD-cons-40, LOPDGDD-art-8, RGPD-cons-47, LOPDGDD-art-19, LOPDGDD-art-9, RGPD-cons-46
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → LOPDGDD-art-8 (no encontrados: RGPD-art-6)
- `leer` ids: ['RGPD-art-6'] → nada nuevo (no encontrados: RGPD-art-6)
- `buscar` consulta: bases de legitimación tratamiento datos personales → RGPD-cons-40, LOPDGDD-art-8, RGPD-cons-47, RGPD-cons-46, LOPDGDD-art-19, RGPD-art-9
- `buscar` consulta: bases de legitimación tratamiento datos personales RGPD → RGPD-art-9, RGPD-cons-40, RGPD-cons-47, RGPD-art-4, RGPD-art-1, RGPD-cons-69
- `buscar` consulta: bases de legitimación tratamiento datos personales RGPD artículo 6 → LOPDGDD-art-8, RGPD-art-9, LOPDGDD-art-6, RGPD-cons-40, RGPD-art-5, RGPD-art-1
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: no · cited: no · **“not enough”** · 18.6 s

Agent:
- `buscar` consulta: retirada del consentimiento → RGPD-cons-42, RGPD-cons-32, RGPD-art-58, RGPD-cons-65, RGPD-cons-171, LOPDGDD-art-6
- `leer` ids: ['RGPD-art-7', 'LOPDGDD-art-6'] → LOPDGDD-art-6 (no encontrados: RGPD-art-7)
- `leer` ids: ['RGPD-art-7'] → nada nuevo (no encontrados: RGPD-art-7)
- `buscar` consulta: retirar consentimiento → RGPD-cons-32, RGPD-cons-42, RGPD-art-58, RGPD-cons-65, LOPDGDD-art-6, RGPD-cons-171
- `buscar` consulta: derecho de supresión → LOPDGDD-art-15, RGPD-art-17, RGPD-cons-66, LOPDGDD-art-94, RGPD-cons-65, RGPD-cons-73
- `leer` ids: ['RGPD-art-7'] → nada nuevo (no encontrados: RGPD-art-7)
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 34.3 s

Agent:
- `buscar` consulta: categorías especiales de datos salud → RGPD-cons-53, RGPD-cons-54, RGPD-cons-52, LOPDGDD-da-17, LOPDGDD-df-5, RGPD-cons-51
- `buscar` consulta: bases de licitud tratamiento datos de salud → LOPDGDD-da-17, RGPD-cons-54, RGPD-cons-53, RGPD-art-6, LOPDGDD-art-19, RGPD-cons-46
- `leer` ids: ['RGPD-art-9', 'LOPDGDD-da-17'] → LOPDGDD-da-17 (no encontrados: RGPD-art-9)
- `leer` ids: ['RGPD-art-9'] → nada nuevo (no encontrados: RGPD-art-9)
- `buscar` consulta: tratamiento de datos de salud categorías especiales → RGPD-cons-53, RGPD-cons-54, RGPD-cons-52, LOPDGDD-da-17, RGPD-cons-51, LOPDGDD-art-28
- `buscar` consulta: prohibición tratamiento datos salud excepciones → RGPD-cons-52, RGPD-art-89, LOPDGDD-da-17, RGPD-cons-53, RGPD-art-18, LOPDGDD-art-23
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: no · cited: no · 28.4 s

> Si los datos se obtienen directamente del interesado, debe informarle de la existencia de la operación de tratamiento y sus fines para garantizar un trato leal y transparente[RGPD-cons-60 §1]. También debe indicarle si está obligado a facilitar esos datos y qué consecuencias tendría si no lo hiciera[RGPD-cons-60 §1].
> 
> Si el tratamiento implica la elaboración de perfiles, debe informar sobre la existencia de esta actividad y sus consecuencias[RGPD-cons-60 §1]. Para facilitar la comprensión, esta información puede transmitirse mediante iconos normalizados que sean fácilmente visibles, inteligibles y legibles[RGPD-cons-60 §1].
> 
> En el momento de la recogida, debe proporcionar información sobre el tratamiento de sus datos personales[RGPD-cons-61 §1]. Si los datos se obtienen de otra fuente, esta información debe entregarse en un plazo razonable, dependiendo de las circunstancias[RGPD-cons-61 §1].
> 
> Si los datos se van a utilizar para comunicarse con el interesado, la información debe entregarse a más tardar en el momento de la primera comunicación[RGPD-art-14 §18]. Si se prevé comunicarlos a otro destinatario, debe informar en el momento en que se realicen dichas comunicaciones por primera vez[RGPD-art-14 §19][RGPD-cons-61 §1].
> 
> Los apartados proporcionados no detallan la lista específica de información que debe entregarse cuando los datos se obtienen directamente del interesado (es decir, el contenido del "consentimiento" o de la "información previa"), ya que el artículo 14 se centra exclusivamente en los casos donde los datos **no** se han obtenido del interesado. Falta el texto del artículo 13 del RGPD para responder con exactitud a qué información específica debe dar en ese escenario.

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: no · cited: no · **“not enough”** · 31.7 s

Agent:
- `buscar` consulta: derecho de acceso plazos respuesta → LOPDGDD-art-13, RGPD-cons-59, RGPD-art-15, LOPDGDD-art-64, LOPDGDD-art-69, LOPDGDD-df-6
- `leer` ids: ['RGPD-art-15', 'LOPDGDD-art-13'] → RGPD-art-15, LOPDGDD-art-13
- `buscar` consulta: plazo de respuesta derecho de acceso → LOPDGDD-art-13, LOPDGDD-art-64, RGPD-cons-59, RGPD-art-15, LOPDGDD-art-65, LOPDGDD-df-6
- `buscar` consulta: plazo de respuesta ejercicio de derechos → RGPD-cons-59, LOPDGDD-art-64, LOPDGDD-art-69, RGPD-cons-137, LOPDGDD-art-12, LOPDGDD-art-65
- `leer` ids: ['RGPD-art-12', 'LOPDGDD-art-12'] → LOPDGDD-art-12 (no encontrados: RGPD-art-12)
- `buscar` consulta: plazo de respuesta solicitud derechos → LOPDGDD-art-64, RGPD-cons-59, LOPDGDD-art-65, LOPDGDD-art-69, RGPD-art-36, LOPDGDD-df-6
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: no · cited: no · 49.0 s

> Puedes solicitar la supresión de tus datos personales en ciertos contextos, pero el alcance de este derecho depende de la situación y del tipo de servicio.
> 
> En redes sociales y servicios similares, tienes derecho a que se borren los datos que tú mismo hayas facilitado para su publicación[LOPDGDD-art-94 §1]. También puedes pedir que se eliminen datos que terceros hayan publicado sobre ti si estos son inadecuados, inexactos, no pertinentes, excesivos o si han dejado de ser actuales por el paso del tiempo[LOPDGDD-art-94 §2]. En estos casos, se valorará el propósito original del tratamiento, el tiempo transcurrido y el interés público de la información[LOPDGDD-art-94 §2]. Si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos, la supresión debe proceder[LOPDGDD-art-94 §3]. No obstante, este derecho no se aplica a los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4]. Además, si los datos se facilitaron durante tu minoría de edad, el prestador debe borrarlos sin demora y sin necesidad de cumplir los requisitos de los datos de terceros[LOPDGDD-art-94 §5].
> 
> En cuanto a los motores de búsqueda, tienes derecho a que eliminen de los resultados de búsqueda por tu nombre los enlaces que contengan información inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. Al igual que en las redes sociales, esto se decide considerando el tiempo transcurrido y el interés público[LOPDGDD-art-93 §1], y se aplicará si tus circunstancias personales demuestran que tus derechos prevalecen sobre el mantenimiento de los enlaces[LOPDGDD-art-93 §2]. Es importante saber que este derecho se mantiene incluso si la información en el sitio web original es legalmente válida[LOPDGDD-art-93 §3], y el ejercicio de este derecho no impide que la información siga siendo accesible mediante otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> El Reglamento General de Protección de Datos (RGPD) establece que tienes derecho al olvido si la conservación de tus datos infringe la normativa[RGPD-cons-65 §1]. Esto incluye el derecho a que se supriman tus datos si ya no son necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, aunque ya no seas menor[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, fines de archivo en interés público, investigación científica o la defensa de reclamaciones[RGPD-cons-65 §1]. Para reforzar esto en internet, el responsable que haya hecho públicos tus datos debe informar a otros responsables que traten esos datos para que supriman cualquier enlace o copia[RGPD-cons-66 §1].
> 
> Por otro lado, tienes un derecho de oposición específico. Puedes oponerte en cualquier momento a que tus datos se traten por motivos relacionados con tu situación particular cuando se basen en el interés público o en la investigación de mercado[RGPD-art-21 §1]. Si el tratamiento es para mercadotecnia directa, tienes derecho a oponerte en todo momento y los datos deben dejar de tratarse para ese fin[RGPD-art-21 §2][RGPD-art-21 §3]. También puedes oponerte al tratamiento para fines de investigación científica, histórica o estadística, salvo que sea necesario para una misión de interés público[RGPD-art-21 §6].
> 
> Los apartados proporcionados no indican qué sucede si el responsable del tratamiento se niega a borrar los datos sin una justificación legal válida, aunque el RGPD menciona que la autoridad de control puede ordenar la supresión de datos o la rectificación si se incumplen las normas[RGPD-art-58 §11][RGPD-art-58 §15].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: no · cited: no · **“not enough”** · 23.6 s

Agent:
- `buscar` consulta: derecho a la portabilidad de los datos → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-73, RGPD-cons-68, RGPD-art-45, RGPD-art-15
- `buscar` consulta: derecho a la portabilidad del tratamiento de datos → RGPD-cons-68, LOPDGDD-art-4, RGPD-cons-73, LOPDGDD-art-95, RGPD-cons-65, RGPD-cons-63
- `buscar` consulta: derecho de portabilidad RGPD → LOPDGDD-art-4, LOPDGDD-art-95, RGPD-cons-73, RGPD-cons-68, RGPD-art-15, RGPD-art-45
- `buscar` consulta: derecho de portabilidad RGPD artículo → LOPDGDD-art-4, LOPDGDD-art-95, RGPD-art-15, RGPD-art-23, RGPD-art-17, RGPD-art-27
- `buscar` consulta: derecho de portabilidad RGPD artículo 20 → LOPDGDD-art-4, LOPDGDD-art-95, RGPD-art-15, RGPD-art-19, RGPD-art-23, RGPD-art-17
- `buscar` consulta: derecho de portabilidad RGPD artículo 20 → búsqueda repetida
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22, LOPDGDD-art-18 · in the search: no · cited: no · **“not enough”** · 26.7 s

Agent:
- `buscar` consulta: decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-cons-127, RGPD-art-35, RGPD-art-45, RGPD-art-4
- `buscar` consulta: perfilado y decisiones individuales automatizadas → RGPD-cons-71, RGPD-art-4, RGPD-cons-72, RGPD-cons-67, LOPDGDD-art-11, RGPD-art-35
- `buscar` consulta: procesamiento de datos personales para decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-art-35, LOPDGDD-art-23, RGPD-cons-29, RGPD-art-9
- `buscar` consulta: derecho a no ser objeto de una decisión basada únicamente en el tratamiento automatizado de datos personales → RGPD-cons-71, RGPD-art-21, RGPD-cons-70, RGPD-art-18, LOPDGDD-art-23, RGPD-cons-67
- `leer` ids: ['RGPD-art-21'] → RGPD-art-21
- `buscar` consulta: derecho a no ser objeto de una decisión individual automatizada → RGPD-cons-71, RGPD-cons-70, RGPD-cons-15, RGPD-art-21, LOPDGDD-art-23, RGPD-cons-68
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: no · cited: no · **“not enough”** · 16.3 s

Agent:
- `buscar` consulta: privacidad desde el diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-58, RGPD-cons-2, RGPD-cons-38, RGPD-cons-28
- `buscar` consulta: principios de protección de datos diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-26, RGPD-cons-2, RGPD-art-5, RGPD-cons-58
- `leer` ids: ['RGPD-art-5'] → RGPD-art-5
- `buscar` consulta: privacidad por diseño y por defecto → RGPD-cons-78, RGPD-cons-75, RGPD-cons-4, RGPD-cons-73, RGPD-cons-38, RGPD-cons-50
- `buscar` consulta: obligaciones del responsable tratamiento por diseño y por defecto → RGPD-cons-146, RGPD-art-82, LOPDGDD-art-28, RGPD-cons-79, RGPD-cons-74, RGPD-art-24
- `leer` ids: ['RGPD-art-24', 'LOPDGDD-art-28'] → RGPD-art-24, LOPDGDD-art-28
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: no · cited: no · **“not enough”** · 22.6 s

Agent:
- `buscar` consulta: obligaciones contractuales encargado tratamiento → RGPD-cons-81, LOPDGDD-dt-5, RGPD-art-26, LOPDGDD-art-28, RGPD-cons-146, LOPDGDD-art-29
- `leer` ids: ['RGPD-art-28', 'LOPDGDD-art-28'] → LOPDGDD-art-28 (no encontrados: RGPD-art-28)
- `buscar` consulta: contrato encargado tratamiento obligaciones → LOPDGDD-dt-5, RGPD-cons-81, RGPD-cons-80, LOPDGDD-art-77, LOPDGDD-art-73, RGPD-cons-95
- `leer` ids: ['RGPD-cons-80', 'RGPD-cons-81', 'LOPDGDD-dt-5'] → RGPD-cons-80, RGPD-cons-81, LOPDGDD-dt-5
- `buscar` consulta: obligaciones contrato encargado tratamiento RGPD → RGPD-cons-81, RGPD-art-26, RGPD-art-24, RGPD-art-27, RGPD-cons-80, RGPD-cons-82
- `buscar` consulta: obligaciones contractuales encargado tratamiento artículo → LOPDGDD-art-28, RGPD-art-26, RGPD-cons-81, LOPDGDD-art-29, LOPDGDD-dt-5, LOPDGDD-art-77
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: no · cited: no · **“not enough”** · 16.1 s

Agent:
- `buscar` consulta: registro de actividades de tratamiento → RGPD-cons-82, LOPDGDD-da-12, LOPDGDD-art-10, RGPD-art-9, LOPDGDD-da-17, LOPDGDD-art-22
- `buscar` consulta: obligación de registro de actividades de tratamiento → RGPD-cons-82, RGPD-cons-89, LOPDGDD-art-28, LOPDGDD-art-22, RGPD-art-24, RGPD-art-9
- `buscar` consulta: registro de operaciones de tratamiento → RGPD-cons-82, LOPDGDD-art-22, LOPDGDD-art-21, LOPDGDD-art-10, LOPDGDD-da-12, LOPDGDD-art-27
- `buscar` consulta: obligación de registro de actividades de tratamiento de datos → RGPD-cons-82, RGPD-cons-89, LOPDGDD-art-28, RGPD-cons-158, LOPDGDD-art-27, RGPD-art-24
- `buscar` consulta: registro de actividades de tratamiento de datos personales → LOPDGDD-da-12, LOPDGDD-art-10, RGPD-cons-18, RGPD-cons-82, RGPD-cons-24, RGPD-art-9
- `buscar` consulta: obligaciones del responsable del tratamiento registro de actividades → RGPD-cons-82, RGPD-art-24, RGPD-cons-74, LOPDGDD-art-28, RGPD-art-28, RGPD-art-57
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: no · cited: no · 28.2 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-cons-85 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del incidente[RGPD-cons-85 §1]. Si no es posible cumplir con este plazo, se debe indicar el motivo de la demora y la información puede entregarse por fases[RGPD-cons-85 §1].
> 
> Además, si la violación de la seguridad de los datos personales puede suponer un alto riesgo para los derechos y libertades de las personas físicas, el responsable debe comunicarlo también al interesado sin dilación indebida[RGPD-art-34 §1][RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible y en colaboración con la autoridad de control[RGPD-cons-86 §1].
> 
> La notificación al interesado debe explicar de forma clara y sencilla qué ha ocurrido y qué medidas se están tomando para solucionar el problema[RGPD-art-34 §2][RGPD-cons-86 §1]. No será necesario avisar al interesado si se han tomado medidas de seguridad adecuadas como el cifrado que impida leer los datos[RGPD-art-34 §4], si se han tomado medidas posteriores que eliminen el riesgo[RGPD-art-34 §5] o si la comunicación individual supone un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública[RGPD-art-34 §6].
> 
> Para determinar si se ha producido la violación y gestionar estas notificaciones, es necesario verificar que se han aplicado las medidas tecnológicas y organizativas adecuadas[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: no · cited: no · **“not enough”** · 19.9 s

Agent:
- `buscar` consulta: notificación a los interesados violación seguridad datos personales → RGPD-art-33, RGPD-cons-87, RGPD-cons-88, RGPD-cons-85, RGPD-cons-86, LOPDGDD-art-73
- `buscar` consulta: notificación a los interesados comunicación de violación de seguridad → RGPD-art-33, RGPD-cons-86, RGPD-cons-87, RGPD-cons-88, RGPD-cons-85, LOPDGDD-da-9
- `buscar` consulta: notificación a los interesados comunicación de violación de seguridad datos personales → RGPD-art-33, RGPD-cons-86, RGPD-cons-88, RGPD-cons-87, RGPD-cons-85, LOPDGDD-art-73
- `buscar` consulta: notificación a los interesados comunicación de violación de seguridad datos personales comunicación de la violación de la seguridad de los datos personales a los interesados → RGPD-cons-86, RGPD-art-33, RGPD-cons-88, RGPD-cons-87, RGPD-cons-85, LOPDGDD-art-73
- `buscar` consulta: notificación a los interesados comunicación de la violación de la seguridad de los datos personales → RGPD-art-33, RGPD-cons-86, RGPD-cons-87, RGPD-cons-88, RGPD-cons-85, LOPDGDD-art-73
- `buscar` consulta: notificación a los interesados comunicación de la violación de la seguridad de los datos personales → búsqueda repetida
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35, LOPDGDD-art-28 · in the search: no · cited: no · **“not enough”** · 15.6 s

Agent:
- `buscar` consulta: evaluación de impacto protección de datos → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-92, RGPD-cons-95, RGPD-cons-94
- `buscar` consulta: obligación evaluación impacto protección de datos → RGPD-cons-90, RGPD-cons-84, RGPD-art-57, RGPD-cons-95, RGPD-cons-91, RGPD-cons-89
- `buscar` consulta: evaluación de impacto protección de datos artículo → RGPD-cons-90, RGPD-cons-84, RGPD-cons-92, RGPD-cons-91, RGPD-cons-95, RGPD-art-36
- `buscar` consulta: evaluación de impacto protección de datos obligación → RGPD-cons-90, RGPD-cons-84, RGPD-cons-95, RGPD-cons-92, RGPD-art-57, RGPD-cons-91
- `buscar` consulta: evaluación de impacto protección de datos artículo obligatorio → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-95, RGPD-cons-92, RGPD-art-57
- `buscar` consulta: evaluación de impacto protección de datos artículo 35 → LOPDGDD-art-35, RGPD-cons-90, RGPD-cons-84, RGPD-art-36, RGPD-cons-91, RGPD-art-57
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: no · cited: no · **“not enough”** · 23.7 s

Agent:
- `buscar` consulta: designación delegado protección datos → LOPDGDD-art-35, LOPDGDD-art-36, RGPD-art-39, RGPD-art-38, LOPDGDD-art-37, LOPDGDD-art-73
- `buscar` consulta: obligación designación delegado protección datos → LOPDGDD-art-35, RGPD-art-39, LOPDGDD-art-36, RGPD-art-38, LOPDGDD-art-73, LOPDGDD-art-37
- `buscar` consulta: obligación de designar delegado protección datos condiciones → LOPDGDD-art-35, RGPD-art-39, RGPD-art-38, LOPDGDD-art-36, LOPDGDD-art-73, LOPDGDD-art-37
- `buscar` consulta: obligación de designación delegado protección datos condiciones de tratamiento de datos a gran escala → LOPDGDD-art-35, RGPD-art-38, LOPDGDD-art-28, RGPD-art-39, LOPDGDD-art-36, LOPDGDD-art-73
- `leer` ids: ['RGPD-art-38', 'LOPDGDD-art-35'] → RGPD-art-38, LOPDGDD-art-35
- `buscar` consulta: obligación de designación delegado protección datos condiciones → LOPDGDD-art-35, RGPD-art-39, RGPD-art-38, LOPDGDD-art-36, LOPDGDD-art-73, LOPDGDD-da-16
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 16.6 s

Agent:
- `buscar` consulta: transferencia internacional de datos terceros países → RGPD-cons-101, LOPDGDD-da-13, RGPD-cons-102, RGPD-cons-115, LOPDGDD-art-40, RGPD-cons-103
- `leer` ids: ['RGPD-art-44', 'RGPD-art-45', 'LOPDGDD-art-40'] → LOPDGDD-art-40 (no encontrados: RGPD-art-44, RGPD-art-45)
- `buscar` consulta: transferencias internacionales de datos países terceros → LOPDGDD-da-13, RGPD-cons-101, RGPD-cons-115, RGPD-cons-102, LOPDGDD-art-40, LOPDGDD-art-42
- `buscar` consulta: transferencias internacionales de datos RGPD → LOPDGDD-art-40, RGPD-art-49, RGPD-cons-102, RGPD-art-96, RGPD-art-48, LOPDGDD-art-42
- `leer` ids: ['RGPD-art-44', 'RGPD-art-45', 'RGPD-art-46'] → nada nuevo (no encontrados: RGPD-art-44, RGPD-art-45, RGPD-art-46)
- `buscar` consulta: transferencias internacionales de datos países terceros RGPD → RGPD-cons-102, RGPD-cons-115, RGPD-art-48, RGPD-art-49, RGPD-cons-101, RGPD-art-96
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: no · cited: no · **“not enough”** · 38.6 s

Agent:
- `buscar` consulta: cuantía de las multas sanciones económicas → RGPD-cons-150, LOPDGDD-art-78, LOPDGDD-art-76, RGPD-cons-148, RGPD-art-84, RGPD-cons-152
- `leer` ids: ['RGPD-art-84', 'LOPDGDD-art-76'] → RGPD-art-84, LOPDGDD-art-76
- `buscar` consulta: multas administrativas infracciones graves y muy graves → RGPD-cons-148, LOPDGDD-art-72, RGPD-cons-150, LOPDGDD-art-73, RGPD-cons-152, LOPDGDD-art-27
- `leer` ids: ['RGPD-art-83', 'LOPDGDD-art-72', 'LOPDGDD-art-73'] → LOPDGDD-art-72, LOPDGDD-art-73 (no encontrados: RGPD-art-83)
- `buscar` consulta: multas infracciones graves muy graves cuantía → LOPDGDD-art-72, LOPDGDD-art-73, RGPD-cons-148, RGPD-cons-150, LOPDGDD-art-78, LOPDGDD-art-76
- `terminar` articulos: ['RGPD-art-83', 'LOPDGDD-art-72', 'LOPDGDD-art-73', 'LOPDGDD-art-76'], falta: No se ha encontrado una cifra exacta en euros en los artículos leídos, ya que el RGPD y la LOPDGDD establecen que las multas se determinan en función de la gravedad, la naturaleza de la infracción y los criterios de graduación del artículo 83 del RGPD., regla: RGPD-art-83 → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se ha encontrado una cifra exacta en euros en los artículos leídos, ya que el RGPD y la LOPDGDD establecen que las multas se determinan en función de la gravedad, la naturaleza de la infracción y los criterios de graduación del artículo 83 del RGPD. Revisa los artículos recuperados o reformula la pregunta.

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: no · cited: no · **“not enough”** · 20.3 s

Agent:
- `buscar` consulta: derecho a indemnización daños y perjuicios protección de datos → RGPD-art-16, RGPD-cons-142, RGPD-cons-146, RGPD-art-15, LOPDGDD-art-14, RGPD-cons-65
- `buscar` consulta: responsabilidad civil daños y perjuicios tratamiento de datos → RGPD-cons-146, RGPD-cons-75, LOPDGDD-art-28, RGPD-art-10, LOPDGDD-art-27, RGPD-cons-79
- `buscar` consulta: derecho a indemnización daños responsabilidad responsable tratamiento → RGPD-cons-146, RGPD-art-26, RGPD-cons-79, LOPDGDD-art-29, RGPD-art-24, RGPD-cons-74
- `leer` ids: ['RGPD-art-24', 'RGPD-cons-146'] → RGPD-art-24, RGPD-cons-146
- `terminar` articulos: ['RGPD-cons-146'], falta: Ninguna., regla: RGPD-cons-146.1 → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguna. Revisa los artículos recuperados o reformula la pregunta.

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: no · cited: no · **“not enough”** · 28.2 s

Agent:
- `buscar` consulta: consentimiento de menores de edad → RGPD-cons-32, RGPD-art-7, LOPDGDD-art-6, RGPD-cons-42, LOPDGDD-art-92, LOPDGDD-art-84
- `leer` ids: ['RGPD-art-8', 'LOPDGDD-art-84'] → LOPDGDD-art-84 (no encontrados: RGPD-art-8)
- `buscar` consulta: edad de consentimiento de los menores → LOPDGDD-art-84, LOPDGDD-art-12, LOPDGDD-art-92, LOPDGDD-da-19, LOPDGDD-art-73, RGPD-cons-38
- `buscar` consulta: edad de consentimiento para el tratamiento de datos de menores → RGPD-cons-38, LOPDGDD-art-92, LOPDGDD-art-84, LOPDGDD-art-73, LOPDGDD-art-6, RGPD-art-7
- `leer` ids: ['RGPD-art-8', 'LOPDGDD-art-6'] → LOPDGDD-art-6 (no encontrados: RGPD-art-8)
- `buscar` consulta: edad de consentimiento de los menores para el tratamiento de datos → RGPD-cons-38, LOPDGDD-art-92, LOPDGDD-art-84, LOPDGDD-art-73, LOPDGDD-art-6, RGPD-cons-32
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: no · cited: no · 32.4 s

Agent:
- `buscar` consulta: tratamiento de comunicaciones electrónicas ámbito laboral → RGPD-art-88, LOPDGDD-art-19, RGPD-cons-155, LOPDGDD-art-90, RGPD-art-35, RGPD-cons-168
- `leer` ids: ['RGPD-art-88', 'LOPDGDD-art-90'] → RGPD-art-88, LOPDGDD-art-90
- `buscar` consulta: tratamiento de comunicaciones electrónicas empleados → LOPDGDD-art-19, RGPD-art-88, LOPDGDD-da-9, LOPDGDD-art-33, RGPD-cons-168, LOPDGDD-da-17
- `buscar` consulta: tratamiento de comunicaciones electrónicas empleados privacidad → LOPDGDD-art-19, RGPD-art-88, LOPDGDD-art-90, LOPDGDD-da-11, LOPDGDD-da-9, LOPDGDD-art-24
- `leer` ids: ['LOPDGDD-da-11'] → LOPDGDD-da-11
- `terminar` articulos: ['RGPD-art-88', 'LOPDGDD-art-90', 'LOPDGDD-da-11'], falta: No se encuentra una regla específica que autorice o prohíba explícitamente la lectura de correos electrónicos por parte del jefe, ya que la ley delega la regulación de estos tratamientos al derecho laboral y convenios colectivos (RGPD-art-88.1) y a la normativa de comunicaciones electrónicas (LOPDGDD-da-11.1)., regla: RGPD-art-88.1 → regla: RGPD-art-88.1

> Los textos proporcionados no indican explícitamente si un jefe puede leer los correos electrónicos de un trabajador.
> 
> Aunque la LOPDGDD establece que los empleadores pueden realizar funciones de control de los trabajadores dentro de su marco legal[LOPDGDD-art-90 §1], no especifica si el correo electrónico está incluido en estas funciones ni qué límites tiene ese control. Por su parte, la LOPDGDD aclara que la ley se aplica sin perjuicio de las normas de privacidad en el sector de las comunicaciones electrónicas[LOPDGDD-da-11 §1], pero no detalla qué derechos o prohibiciones específicas existen en ese ámbito.
> 
> El RGPD permite que los Estados miembros establezcan normas más específicas para proteger los derechos de los trabajadores en el ámbito laboral, como la gestión del trabajo o la protección de bienes[RGPD-art-88 §1], y exige que estas normas garanticen la dignidad humana y la transparencia[RGPD-art-88 §2], pero no menciona el correo electrónico como un ejemplo concreto. Por tanto, falta información en los textos para saber si el acceso a los correos está permitido o bajo qué condiciones.

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: no · cited: no · 28.1 s

> El uso de cámaras para vigilar a los empleados es legal siempre que se cumpla con la finalidad de preservar la seguridad de las personas, de los bienes y de las instalaciones[LOPDGDD-art-22 §1]. El tratamiento de estos datos por parte del empleador se somete específicamente a lo dispuesto en el artículo 89 de la ley orgánica[LOPDGDD-art-22 §12].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, especialmente para la gestión del trabajo, la salud y seguridad, y la protección de bienes de empleados o clientes[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los derechos fundamentales, con especial atención a la transparencia[RGPD-art-88 §2].
> 
> La ley española concreta y adapta estas posibilidades permitiendo que el empleador acceda a contenidos de dispositivos digitales para controlar el cumplimiento de obligaciones laborales y garantizar la integridad de los equipos[LOPDGDD-art-87 §2]. Sin embargo, el empleador debe establecer criterios de uso que respeten la intimidad y en los que participen los representantes de los trabajadores[LOPDGDD-art-87 §3]. Si el dispositivo permite un uso privado, se deben especificar con precisión los usos autorizados y las garantías para preservar la intimidad, como los periodos de uso privado[LOPDGDD-art-87 §4].
> 
> Además, los trabajadores tienen derecho a la intimidad frente al uso de dispositivos de videovigilancia[LOPDGDD-df-13 §3]. El empleador debe informar de forma clara y expresa sobre la existencia y características de los sistemas de vigilancia[LOPDGDD-art-87 §5][LOPDGDD-art-90 §2].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: no · cited: no · 27.0 s

Agent:
- `buscar` consulta: derecho a la desconexión laboral → LOPDGDD-df-13, RGPD-art-88, RGPD-cons-155, LOPDGDD-art-87, RGPD-art-17, LOPDGDD-art-13
- `leer` ids: ['LOPDGDD-df-13', 'LOPDGDD-art-87'] → LOPDGDD-df-13, LOPDGDD-art-87
- `terminar` articulos: ['LOPDGDD-df-13', 'LOPDGDD-art-87'], regla: LOPDGDD-df-13.3 → regla: LOPDGDD-df-13.3

> Los trabajadores tienen derecho a la intimidad en el uso de los dispositivos digitales que les proporciona su empleador, así como al derecho de desconexión digital[LOPDGDD-df-13 §3][LOPDGDD-art-87 §1].
> 
> La ley establece que los empleadores deben fijar criterios de uso de estos dispositivos respetando los estándares mínimos de protección de la intimidad y los derechos reconocidos legalmente[LOPDGDD-art-87 §3]. Además, la normativa española añade que en la elaboración de estos criterios deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3].
> 
> Los apartados proporcionados no indican explícitamente si es obligatorio contestar mensajes fuera del horario, pero sí establecen el derecho a la desconexión y a la protección de la intimidad en el entorno digital[LOPDGDD-df-13 §3][LOPDGDD-art-87 §1]. Falta información específica sobre las consecuencias de no contestar o sobre las obligaciones concretas del trabajador fuera de su jornada.

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: no · cited: no · 31.3 s

> Sí, puedes solicitar el acceso y la supresión de los datos de tu padre, pero existen reglas específicas para ello. Las personas vinculadas por razones familiares o de hecho, así como los herederos, tienen derecho a dirigirse a los prestadores de servicios para acceder a los contenidos y dar instrucciones sobre su uso, destino o supresión[LOPDGDD-art-96 §2].
> 
> Sin embargo, existe una excepción importante: no podrás acceder ni solicitar la modificación o eliminación si tu padre lo prohibió expresamente o si una ley así lo establece[LOPDGDD-art-96 §3]. No obstante, esta prohibición no afecta a tu derecho como heredero a acceder a los contenidos que formen parte del caudal relicto[LOPDGDD-art-96 §3].
> 
> Si eres el albaceas testamentario o la persona a la que él designó específicamente para esta tarea, también puedes solicitar el acceso para cumplir con las instrucciones recibidas[LOPDGDD-art-96 §4]. En el caso de que el fallecido fuera menor de edad, estas facultades también pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-96 §5]. Si el fallecido tenía una discapacidad, estas facultades se extienden a quienes fueran designados para funciones de apoyo[LOPDGDD-art-96 §6].
> 
> En cuanto a la supresión, las personas legitimadas pueden decidir sobre el mantenimiento o la eliminación de los perfiles en redes sociales o servicios equivalentes, a menos que el fallecido hubiera dejado instrucciones específicas sobre esta circunstancia, en cuyo caso se deben seguir sus indicaciones[LOPDGDD-art-96 §7]. El responsable del servicio está obligado a proceder sin dilación a la eliminación del perfil cuando reciba dicha solicitud[LOPDGDD-art-96 §8].
> 
> Ten en cuenta que la validez de estos mandatos se regirá por lo establecido en un real decreto[LOPDGDD-art-96 §9] y, si la comunidad autónoma donde residía el fallecido tiene derecho civil, foral o especial propio, se aplicará la normativa de dicha comunidad[LOPDGDD-art-96 §10].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: no · cited: no · 35.8 s

Agent:
- `buscar` consulta: geolocalización seguimiento vehículos → LOPDGDD-art-22, RGPD-cons-30, LOPDGDD-art-53-bis, RGPD-art-42, LOPDGDD-art-52, LOPDGDD-art-89
- `buscar` consulta: tratamiento de datos de geolocalización → LOPDGDD-art-22, RGPD-art-3, LOPDGDD-art-10, LOPDGDD-art-19, RGPD-art-25, RGPD-cons-24
- `buscar` consulta: tratamiento de datos de localización → LOPDGDD-art-22, LOPDGDD-art-10, LOPDGDD-art-19, LOPDGDD-art-27, RGPD-art-3, RGPD-art-25
- `buscar` consulta: bases de legitimación tratamiento de datos de localización → LOPDGDD-art-19, RGPD-cons-40, LOPDGDD-art-8, RGPD-art-6, LOPDGDD-art-24, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → RGPD-art-6, LOPDGDD-art-8
- `terminar` articulos: ['RGPD-art-6', 'LOPDGDD-art-8'], regla: RGPD-art-6.1 → regla: RGPD-art-6.1

> Para que la empresa pueda saber por GPS dónde está la furgoneta, el tratamiento de sus datos debe cumplir con alguna de las condiciones de licitud establecidas en el Reglamento[RGPD-art-6 §1].
> 
> Una de estas condiciones es que el tratamiento sea necesario para la ejecución de un contrato en el que usted es parte[RGPD-art-6 §3]. También podría ser lícito si usted ha dado su consentimiento para este fin específico[RGPD-art-6 §2] o si es necesario para proteger intereses vitales[RGPD-art-6 §5].
> 
> Si el tratamiento se justifica por una obligación legal o por el ejercicio de poderes públicos, la ley española concreta que esto debe estar basado en una norma de Derecho de la Unión o en una norma con rango de ley[LOPDGDD-art-8 §1][LOPDGDD-art-8 §2]. En estos casos, la propia norma puede determinar qué datos se tratan y bajo qué condiciones de seguridad[LOPDGDD-art-8 §1].
> 
> Los textos proporcionados no indican si el seguimiento por GPS es una medida necesaria para el contrato de trabajo o si la empresa tiene un interés legítimo que prevalezca sobre sus derechos, por lo que falta información sobre la finalidad específica y las garantías que la empresa ofrece para este seguimiento.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: no · cited: no · 38.1 s

Agent:
- `buscar` consulta: plazo de conservación videovigilancia → LOPDGDD-art-89, LOPDGDD-art-64, LOPDGDD-dt-5, RGPD-art-42, RGPD-cons-137, LOPDGDD-art-20
- `buscar` consulta: principios de limitación del plazo de conservación → RGPD-art-5, RGPD-art-18, RGPD-art-89, RGPD-art-23, LOPDGDD-art-16, RGPD-art-47
- `leer` ids: ['RGPD-art-5', 'LOPDGDD-art-89'] → RGPD-art-5, LOPDGDD-art-89
- `buscar` consulta: plazo de conservación imágenes videovigilancia → LOPDGDD-art-89, LOPDGDD-art-64, RGPD-art-42, LOPDGDD-dt-5, RGPD-cons-137, LOPDGDD-art-20
- `buscar` consulta: plazo de conservación datos personales videovigilancia → LOPDGDD-art-64, LOPDGDD-art-89, LOPDGDD-dt-5, RGPD-cons-85, RGPD-art-5, RGPD-art-33
- `terminar` articulos: ['RGPD-art-5', 'LOPDGDD-art-89'], falta: No se especifica un número de días exacto (como 30 días) en el texto de la ley, sino que se establece el principio de limitación del plazo de conservación., regla: RGPD-art-5.6 → regla: RGPD-art-5.6

> Los datos personales deben mantenerse de forma que se permita la identificación de los interesados durante no más tiempo del necesario para los fines del tratamiento[RGPD-art-5 §6]. No obstante, se pueden conservar durante períodos más largos si se tratan exclusivamente con fines de archivo en interés público, investigación científica o histórica, o fines estadísticos[RGPD-art-5 §6].
> 
> Los apartados proporcionados no indican un número de días o meses específicos para el almacenamiento de las grabaciones, ya que la normativa establece que el plazo debe estar limitado a lo necesario para los fines del tratamiento[RGPD-art-5 §6]. Falta información sobre el tiempo exacto que la empresa ha determinado como necesario para su finalidad específica.

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: no · cited: no · 28.4 s

> Tienes derecho a oponerte en cualquier momento a que tus datos personales se utilicen para fines de mercadotecnia directa[RGPD-art-21 §2]. Esto incluye también la elaboración de perfiles que estén relacionadas con dicha publicidad[RGPD-cons-70 §1][RGPD-art-21 §2].
> 
> Cuando ejerzas este derecho de oposición, la empresa está obligada a dejar de tratar tus datos para esos fines específicos[RGPD-art-21 §3]. Además, el responsable del tratamiento debe informarte de este derecho de manera clara y destacada en el momento de la primera comunicación contigo[RGPD-art-21 §4][RGPD-cons-70 §1].
> 
> Si los datos ya no son necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento según lo establecido en el artículo 21, tienes derecho a solicitar la supresión de tus datos[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3][RGPD-art-17 §4].
> 
> Si la información sobre ti ya ha sido publicada en internet y consideras que es inadecuada, inexacta o excesiva, tienes derecho a que los motores de búsqueda eliminen de sus resultados los enlaces que contengan tu información personal[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información sigue siendo legalmente visible en la página web original[LOPDGDD-art-93 §3].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: no · cited: no · **“not enough”** · 26.8 s

Agent:
- `buscar` consulta: tratamiento de datos canales de denuncia denunciantes → LOPDGDD-art-38, LOPDGDD-art-27, RGPD-art-77, LOPDGDD-art-10, RGPD-cons-145, RGPD-cons-24
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-78, RGPD-cons-75, RGPD-cons-19, RGPD-cons-116
- `leer` ids: ['RGPD-art-10', 'LOPDGDD-art-10'] → RGPD-art-10, LOPDGDD-art-10
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos denunciantes → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-78, RGPD-cons-19, RGPD-cons-38, RGPD-cons-11
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos denunciantes protección de datos denunciantes → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-38, RGPD-cons-19, RGPD-cons-78, RGPD-cons-11
- `terminar` articulos: ['RGPD-art-10', 'LOPDGDD-art-10'], falta: No se encuentra una regla específica que regule exclusivamente el canal de denuncias internas (whistleblowing) en el texto de los artículos consultados, aunque el tratamiento de datos de naturaleza penal (que suele estar implicado en denuncias) está regulado en el artículo 10., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se encuentra una regla específica que regule exclusivamente el canal de denuncias internas (whistleblowing) en el texto de los artículos consultados, aunque el tratamiento de datos de naturaleza penal (que suele estar implicado en denuncias) está regulado en el artículo 10. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: no · cited: no · 54.5 s

> Las infracciones que se consideran graves prescriben a los dos años[LOPDGDD-art-73 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, estas dependen del importe de la multa: las sanciones de más de 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4]. El plazo de prescripción comienza a contar desde el día siguiente a que la resolución sea ejecutable o haya pasado el plazo para recurrirla[LOPDGDD-art-78 §5]. Además, este plazo se interrumpe si se inicia el procedimiento de ejecución con conocimiento del interesado[LOPDGDD-art-78 §6].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: no · cited: no · 29.3 s

> Tienes derecho a solicitar la supresión de datos personales que hayas facilitado para su publicación en servicios de redes sociales y servicios de la sociedad de la información equivalentes[LOPDGDD-art-94 §1].
> 
> Si los datos fueron facilitados por terceros, también puedes pedir que se supriman si son inadecuados, inexactos, no pertinentes, no actualizados o excesivos, o si han dejado de serlo por el paso del tiempo, teniendo en cuenta el propósito original del tratamiento y el interés público[LOPDGDD-art-94 §2]. En estos casos, se valorará si tus derechos prevalecen sobre el mantenimiento de los datos por parte del servicio[LOPDGDD-art-94 §3].
> 
> Si los datos fueron proporcionados durante tu minoría de edad, el prestador debe suprimirlos sin demora tras tu solicitud, sin necesidad de cumplir con los requisitos de los datos facilitados por terceros[LOPDGDD-art-94 §5].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" cuando la conservación de los datos infrinja la normativa[RGPD-cons-65 §1]. Este derecho incluye la supresión si ya no son necesarios para los fines originales, si retiras el consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. No obstante, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de investigación[RGPD-cons-65 §1].
> 
> Los apartados proporcionados no especifican el procedimiento exacto para solicitar la eliminación de resultados de búsqueda en buscadores como Google, pero sí confirman la existencia del derecho a la supresión de datos en servicios de la sociedad de la información.

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 20.9 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se podrán destruir los datos si existe una obligación legal de conservarlos; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otra parte, el encargado del tratamiento tiene la posibilidad de conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
> 
> Los textos proporcionados no indican qué sucede específicamente con los datos una vez que el interesado ha ejercido su derecho de rectificación o supresión, sino que se centran en la gestión de los datos por parte del responsable y el encargado, o en las excepciones de conservación por motivos legales, de archivo o de interés público.
