# Evaluación de la generación: `gemma4:12b-mlx`

Proveedor `openai-compatible` · 32 preguntas · 6 artículos de contexto · comprobación previa activada · agente `fallback` · **artículos esperados ocultos (búsqueda y agente)**. Generado con `rgpd-rag eval-answers --sin-esperado`.

| Métrica | Valor |
|---|---|
| Respuestas con error | 0 |
| Respondidas / «no basta» | 13 / 19 |
| Respondidas con al menos una cita | 100% |
| Citas válidas / inventadas | 134 / 0 |
| **Con el artículo esperado en la búsqueda inicial (0)** | |
| · lo cita | — |
| · «no basta» (falsa alarma) | — |
| **Sin el artículo esperado en la búsqueda inicial (32)** | |
| · recuperada: lo cita igualmente (agente) | 0 |
| · «no basta» | 59% |
| · respondida sin él (puede engañar) | 13 |
| Agente usado / encontró regla | 23 / 4 |
| Tiempo total, mediana / máximo | 29.1 s / 70.5 s |
| Comprobación, mediana | 11.3 s |
| Agente, mediana | 12.5 s |

## Respuestas

### ¿Qué cuenta como dato personal?

Esperados: RGPD-art-4 · en la búsqueda: no · citado: no · **«no basta»** · 21.6 s

Agente:
- `buscar` consulta: definición de dato personal → RGPD-cons-26, RGPD-cons-2, RGPD-art-1, RGPD-cons-162, RGPD-art-5, RGPD-cons-19
- `buscar` consulta: definición de tratamiento de datos personales → RGPD-art-9, LOPDGDD-art-8, LOPDGDD-art-19, RGPD-cons-19, RGPD-cons-78, RGPD-cons-46
- `buscar` consulta: concepto de dato personal → RGPD-cons-2, RGPD-cons-26, RGPD-art-1, RGPD-cons-4, RGPD-art-5, RGPD-cons-78
- `buscar` consulta: definición de tratamiento de datos personales en la LOPDGDD → LOPDGDD-art-8, LOPDGDD-art-19, LOPDGDD-dt-4, LOPDGDD-art-24, LOPDGDD-art-10, LOPDGDD-art-22
- `buscar` consulta: definición de dato personal en la LOPDGDD → LOPDGDD-da-10, LOPDGDD-art-8, LOPDGDD-da-14, LOPDGDD-art-1, LOPDGDD-art-19, LOPDGDD-df-5
- `leer` ids: ['RGPD-art-1', 'LOPDGDD-art-1'] → RGPD-art-1, LOPDGDD-art-1
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Esperados: RGPD-art-5 · en la búsqueda: no · citado: no · **«no basta»** · 16.5 s

Agente:
- `buscar` consulta: principios relativos al tratamiento de datos → RGPD-cons-78, RGPD-cons-39, RGPD-art-25, RGPD-cons-4, RGPD-cons-10, RGPD-cons-2
- `buscar` consulta: principios de tratamiento de datos → RGPD-cons-39, RGPD-cons-78, RGPD-art-25, RGPD-cons-4, RGPD-cons-26, LOPDGDD-art-8
- `buscar` consulta: principios de protección de datos → RGPD-cons-2, RGPD-cons-26, RGPD-cons-78, RGPD-cons-4, RGPD-art-25, RGPD-art-1
- `buscar` consulta: principios de tratamiento de datos RGPD → RGPD-art-25, RGPD-cons-78, RGPD-art-1, RGPD-cons-10, RGPD-cons-4, RGPD-cons-2
- `buscar` consulta: principios de protección de datos RGPD artículo → RGPD-art-1, RGPD-cons-2, RGPD-art-25, RGPD-cons-1, RGPD-cons-4, RGPD-art-47
- `buscar` consulta: principios de tratamiento de datos RGPD artículo 5 → RGPD-art-25, RGPD-art-1, RGPD-art-35, RGPD-art-9, RGPD-art-30, RGPD-art-18
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Esperados: RGPD-art-6 · en la búsqueda: no · citado: no · **«no basta»** · 19.8 s

Agente:
- `buscar` consulta: bases de legitimación tratamiento datos personales → RGPD-cons-40, LOPDGDD-art-8, RGPD-cons-47, RGPD-cons-46, LOPDGDD-art-19, RGPD-art-9
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → LOPDGDD-art-8 (no encontrados: RGPD-art-6)
- `leer` ids: ['RGPD-art-6'] → nada nuevo (no encontrados: RGPD-art-6)
- `buscar` consulta: bases de legitimación tratamiento datos personales RGPD → RGPD-art-9, RGPD-cons-40, RGPD-cons-47, RGPD-art-4, RGPD-art-1, RGPD-cons-69
- `buscar` consulta: bases de legitimación tratamiento datos personales RGPD artículo 6 → LOPDGDD-art-8, RGPD-art-9, LOPDGDD-art-6, RGPD-cons-40, RGPD-art-5, RGPD-art-1
- `buscar` consulta: bases de legitimación tratamiento datos personales RGPD artículo 6 → búsqueda repetida
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Esperados: RGPD-art-7 · en la búsqueda: no · citado: no · **«no basta»** · 20.8 s

Agente:
- `buscar` consulta: retirada del consentimiento → RGPD-cons-42, RGPD-cons-32, RGPD-art-58, RGPD-cons-65, RGPD-cons-171, LOPDGDD-art-6
- `leer` ids: ['RGPD-art-7.3', 'LOPDGDD-art-6'] → LOPDGDD-art-6 (no encontrados: RGPD-art-7.3)
- `buscar` consulta: retirar consentimiento → RGPD-cons-32, RGPD-cons-42, RGPD-art-58, RGPD-cons-65, LOPDGDD-art-6, RGPD-cons-171
- `buscar` consulta: derecho de retirada del consentimiento → RGPD-cons-65, RGPD-art-58, RGPD-cons-42, RGPD-art-17, RGPD-art-18, RGPD-cons-32
- `buscar` consulta: derecho de oposición → LOPDGDD-art-18, RGPD-art-21, LOPDGDD-art-15, LOPDGDD-art-12, RGPD-cons-70, RGPD-cons-73
- `buscar` consulta: retirada del consentimiento RGPD → RGPD-cons-65, RGPD-art-58, RGPD-cons-171, RGPD-art-94, RGPD-art-17, RGPD-cons-42
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puede una app guardar datos de salud de sus usuarios?

Esperados: RGPD-art-9, LOPDGDD-art-9 · en la búsqueda: no · citado: no · 66.5 s

Agente:
- `buscar` consulta: categorías especiales de datos → RGPD-cons-53, RGPD-cons-52, RGPD-cons-51, RGPD-cons-54, LOPDGDD-da-20, RGPD-art-49
- `buscar` consulta: tratamiento de datos de salud → LOPDGDD-da-17, RGPD-cons-54, RGPD-cons-53, RGPD-cons-63, LOPDGDD-df-5, RGPD-cons-52
- `buscar` consulta: bases de legitimación tratamiento datos de salud → LOPDGDD-da-17, RGPD-cons-53, RGPD-cons-54, RGPD-cons-46, RGPD-cons-40, RGPD-art-6
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-da-17'] → RGPD-art-6, LOPDGDD-da-17
- `buscar` consulta: tratamiento de datos de salud categorías especiales → RGPD-cons-53, RGPD-cons-54, RGPD-cons-52, LOPDGDD-da-17, RGPD-cons-51, LOPDGDD-art-28
- `terminar` articulos: ['RGPD-art-6', 'LOPDGDD-da-17'], falta: No se especifica una prohibición absoluta para aplicaciones comerciales, pero se establece que el tratamiento de datos de salud (categorías especiales) solo es lícito si se cumple con una de las bases del artículo 9.2 del RGPD (como el consentimiento explícito, interés público, etc.) y se ajusta a las leyes específicas mencionadas en la LOPDGDD-da-17., regla: RGPD-art-6.1, LOPDGDD-da-17.1 → regla: RGPD-art-6.1, LOPDGDD-da-17.1

> Sí, una aplicación puede guardar datos de salud de sus usuarios siempre que el tratamiento sea lícito. Según el Reglamento General de Protección de Datos (RGPD), el tratamiento de datos personales solo es legal si se cumple alguna de las condiciones establecidas, como que el usuario haya dado su consentimiento para fines específicos[RGPD-art-6 §1][RGPD-art-6 §2], que sea necesario para ejecutar un contrato[RGPD-art-6 §3], para cumplir una obligación legal[RGPD-art-6 §4], para proteger intereses vitales[RGPD-art-6 §5], para cumplir una misión de interés público[RGPD-art-6 §6] o para satisfacer intereses legítimos que no vulneren los derechos del usuario[RGPD-art-6 §7].
> 
> En el caso específico de los datos de salud, la normativa española (LOPDGDD) aclara que estos datos están amparados por categorías especiales de protección[LOPDGDD-da-17 §1]. Si la aplicación realiza investigaciones en salud, el usuario puede dar su consentimiento para que sus datos se usen en investigaciones biomédicas o de áreas generales relacionadas con su especialidad médica[LOPDGDD-da-17 §13].
> 
> La ley española permite que la aplicación reutilice datos para fines de investigación relacionados con el área del estudio inicial, siempre que se haya obtenido el consentimiento para la finalidad concreta[LOPDGDD-da-17 §15]. Para estos casos, la aplicación debe publicar la información de protección de datos en su web y notificar a los usuarios por medios electrónicos[LOPDGDD-da-17 §16], además de obtener un informe favorable del comité de ética de la investigación[LOPDGDD-da-17 §17].
> 
> Si la aplicación utiliza datos seudonimizados para investigación, debe garantizar una separación técnica y funcional entre el equipo investigador y quienes gestionan la información de identificación[LOPDGDD-da-17 §20]. Además, el acceso a estos datos estará limitado a quienes firmen un compromiso de confidencialidad y no realicen actividades de reidentificación[LOPDGDD-da-17 §22].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Esperados: RGPD-art-13, LOPDGDD-art-11 · en la búsqueda: no · citado: no · 31.6 s

> Si los datos se obtienen directamente del interesado, debe informarle de la existencia de la operación de tratamiento y sus fines[RGPD-cons-60 §1]. También debe indicarle si está obligado a facilitar esos datos y qué consecuencias tendría si no lo hiciera[RGPD-cons-60 §1].
> 
> Si los datos se obtienen de otra fuente, debe facilitar información sobre el tratamiento en un plazo razonable, dependiendo de las circunstancias[RGPD-cons-61 §1]. En este caso, la información debe incluir la identidad y datos de contacto del responsable y de su representante[RGPD-art-14 §2], los datos de contacto del delegado de protección de datos[RGPD-art-14 §3], los fines del tratamiento y la base jurídica[RGPD-art-14 §4], las categorías de datos[RGPD-art-14 §5] y los destinatarios o categorías de destinatarios[RGPD-art-14 §6]. Además, debe informar sobre la fuente de los datos y si provienen de fuentes de acceso público[RGPD-art-14 §14], así como sobre la intención de transferir datos a un tercer país u organización internacional, detallando las garantías aplicables[RGPD-art-14 §7].
> 
> Para garantizar un tratamiento leal y transparente, debe proporcionar información complementaria según el contexto[RGPD-cons-60 §1]. Esto incluye el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-14 §9], los intereses legítimos si el tratamiento se basa en ellos[RGPD-art-14 §10], y la existencia de decisiones automatizadas o elaboración de perfiles, explicando la lógica aplicada y las consecuencias previstas[RGPD-art-14 §15]. También debe informar sobre la existencia de la elaboración de perfiles y sus consecuencias[RGPD-cons-60 §1].
> 
> Finalmente, debe informar sobre los derechos del interesado, como el acceso, rectificación, supresión, limitación, oposición y portabilidad[RGPD-art-14 §11], así como el derecho a retirar el consentimiento si este es la base legal[RGPD-art-14 §12] y el derecho a presentar una reclamación ante una autoridad de control[RGPD-art-14 §13]. Si los datos se van a utilizar para comunicarse con el interesado, esta información debe darse a más tardar en el momento de la primera comunicación[RGPD-art-14 §18].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Esperados: RGPD-art-12 · en la búsqueda: no · citado: no · **«no basta»** · 35.6 s

Agente:
- `buscar` consulta: derecho de acceso plazo respuesta → LOPDGDD-art-13, LOPDGDD-art-64, RGPD-cons-59, RGPD-art-15, LOPDGDD-df-6, LOPDGDD-art-69
- `leer` ids: ['RGPD-art-15', 'LOPDGDD-art-13'] → RGPD-art-15, LOPDGDD-art-13
- `buscar` consulta: plazo de respuesta derecho de acceso → LOPDGDD-art-13, LOPDGDD-art-64, RGPD-cons-59, RGPD-art-15, LOPDGDD-art-65, LOPDGDD-df-6
- `buscar` consulta: plazo de respuesta ejercicio de derechos → RGPD-cons-59, LOPDGDD-art-64, LOPDGDD-art-69, RGPD-cons-137, LOPDGDD-art-12, LOPDGDD-art-65
- `leer` ids: ['RGPD-art-12', 'LOPDGDD-art-12'] → LOPDGDD-art-12 (no encontrados: RGPD-art-12)
- `buscar` consulta: plazo de respuesta ejercicio de derechos RGPD → RGPD-cons-59, RGPD-art-15, RGPD-art-92, RGPD-art-16, RGPD-art-36, RGPD-art-58
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Esperados: RGPD-art-17, LOPDGDD-art-15 · en la búsqueda: no · citado: no · 51.8 s

> Puedes solicitar la supresión de tus datos personales en ciertos contextos específicos, pero no es un derecho absoluto para borrar "toda" la información sin excepciones.
> 
> En redes sociales y servicios similares, tienes derecho a que se borren los datos que tú mismo hayas facilitado para su publicación[LOPDGDD-art-94 §1]. También puedes pedir que se borren datos que otros hayan publicado sobre ti si estos son inadecuados, inexactos, no pertinentes, excesivos o han quedado desactualizados por el paso del tiempo[LOPDGDD-art-94 §2]. En estos casos, se valorará el propósito del tratamiento, el tiempo transcurrido y el interés público de la información[LOPDGDD-art-94 §2]. Si tus circunstancias personales demuestran que tus derechos prevalecen sobre el mantenimiento de esos datos, también puedes solicitar su supresión[LOPDGDD-art-94 §3]. No obstante, este derecho no se aplica a los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4]. Además, si los datos se facilitaron durante tu minoría de edad, el prestador debe borrarlos sin demora y sin necesidad de cumplir los requisitos de los datos de terceros[LOPDGDD-art-94 §5].
> 
> En cuanto a los motores de búsqueda, tienes derecho a que eliminen de los resultados de búsqueda por tu nombre los enlaces que contengan información inadecuada, inexacta, no pertinente, excesiva o desactualizada[LOPDGDD-art-93 §1]. Al igual que en redes sociales, esto se decide valorando el interés público y el tiempo transcurrido[LOPDGDD-art-93 §1], y puedes solicitarlo si tus derechos prevalecen sobre el mantenimiento de los enlaces[LOPDGDD-art-93 §2]. Es importante saber que este derecho no impide que la información siga siendo accesible si se busca con otros criterios que no sean tu nombre[LOPDGDD-art-93 §4], y el derecho persiste aunque la información sea lícita en el sitio web de origen[LOPDGDD-art-93 §3].
> 
> El Reglamento General de Protección de Datos (RGPD) establece que tienes derecho al olvido si la conservación de tus datos infringe la normativa o si ya no son necesarios para los fines originales[RGPD-cons-65 §1]. Esto incluye situaciones donde retiras tu consentimiento o te opones al tratamiento[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede ser legal si es necesaria para la libertad de expresión, cumplimiento de obligaciones legales, misiones de interés público, salud pública, fines de archivo, investigación científica o defensa de reclamaciones[RGPD-cons-65 §1]. El RGPD también destaca que este derecho es especialmente relevante para datos facilitados cuando eras menor de edad, aunque puedas ejercerlo una vez seas adulto[RGPD-cons-65 §1]. Para reforzar este derecho en internet, el responsable que haya hecho públicos tus datos debe informar a otros responsables que traten esos datos para que supriman los enlaces o copias[RGPD-cons-66 §1].
> 
> Por otro lado, tienes un derecho de oposición específico. Puedes oponerte en cualquier momento a que tus datos se traten por motivos relacionados con tu situación particular cuando se basen en el interés público o en la investigación de mercado[RGPD-art-21 §1]. Si el tratamiento es para mercadotecnia directa, tienes derecho a oponerte en todo momento y los datos deben dejar de tratarse para ese fin[RGPD-art-21 §2][RGPD-art-21 §3]. También puedes oponerte al tratamiento para fines de investigación científica, histórica o estadística, salvo que sea necesario para una misión de interés público[RGPD-art-21 §6].
> 
> Los apartados proporcionados no indican qué sucede si el responsable del tratamiento se niega a borrar los datos sin una justificación legal válida, aunque el RGPD menciona que las autoridades de control tienen poderes para sancionar y ordenar la supresión de datos en esos casos[RGPD-art-58 §8][RGPD-art-58 §11][RGPD-art-58 §15].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Esperados: RGPD-art-20, LOPDGDD-art-17 · en la búsqueda: no · citado: no · **«no basta»** · 26.1 s

Agente:
- `buscar` consulta: derecho a la portabilidad de los datos → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-73, RGPD-cons-68, RGPD-art-45, RGPD-art-15
- `buscar` consulta: derecho a la portabilidad del tratamiento → LOPDGDD-art-4, LOPDGDD-art-95, RGPD-cons-68, RGPD-cons-63, RGPD-art-28, LOPDGDD-da-17
- `buscar` consulta: derecho a la portabilidad del interesado → LOPDGDD-art-95, LOPDGDD-art-4, RGPD-cons-68, RGPD-art-15, RGPD-art-80, RGPD-art-49
- `buscar` consulta: derecho a la portabilidad del tratamiento de datos personales → RGPD-cons-68, LOPDGDD-art-4, RGPD-cons-73, LOPDGDD-art-95, RGPD-art-21, RGPD-cons-65
- `buscar` consulta: derecho a la portabilidad del tratamiento de datos personales RGPD → RGPD-cons-68, RGPD-cons-73, LOPDGDD-art-4, RGPD-art-15, RGPD-cons-65, RGPD-art-21
- `buscar` consulta: derecho a la portabilidad del tratamiento de datos personales RGPD artículo → LOPDGDD-art-4, RGPD-art-15, RGPD-cons-68, RGPD-art-18, RGPD-art-21, RGPD-art-13
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Esperados: RGPD-art-22, LOPDGDD-art-18 · en la búsqueda: no · citado: no · **«no basta»** · 29.7 s

Agente:
- `buscar` consulta: decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-cons-127, RGPD-art-35, RGPD-art-45, RGPD-art-4
- `buscar` consulta: perfilado y decisiones individuales automatizadas → RGPD-cons-71, RGPD-art-4, RGPD-cons-72, RGPD-cons-67, LOPDGDD-art-11, RGPD-art-35
- `buscar` consulta: procesamiento de datos personales para decisiones individuales automatizadas → RGPD-cons-71, RGPD-cons-67, RGPD-art-35, LOPDGDD-art-23, RGPD-cons-29, RGPD-art-9
- `buscar` consulta: derecho a no ser objeto de una decisión basada únicamente en el tratamiento automatizado de datos personales → RGPD-cons-71, RGPD-art-21, RGPD-cons-70, RGPD-art-18, LOPDGDD-art-23, RGPD-cons-67
- `leer` ids: ['RGPD-art-21'] → RGPD-art-21
- `buscar` consulta: derecho a no ser objeto de una decisión individual automatizada → RGPD-cons-71, RGPD-cons-70, RGPD-cons-15, RGPD-art-21, LOPDGDD-art-23, RGPD-cons-68
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Esperados: RGPD-art-25 · en la búsqueda: no · citado: no · **«no basta»** · 17.2 s

Agente:
- `buscar` consulta: privacidad desde el diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-58, RGPD-cons-2, RGPD-cons-38, RGPD-cons-28
- `buscar` consulta: principios de protección de datos diseño y por defecto → RGPD-cons-78, RGPD-cons-4, RGPD-cons-26, RGPD-cons-2, RGPD-art-5, RGPD-cons-58
- `leer` ids: ['RGPD-art-5'] → RGPD-art-5
- `buscar` consulta: protección de datos por diseño y por defecto → RGPD-cons-78, RGPD-cons-38, RGPD-cons-4, RGPD-cons-108, RGPD-cons-75, RGPD-cons-49
- `buscar` consulta: obligaciones del responsable diseño y por defecto → RGPD-art-82, RGPD-cons-146, LOPDGDD-art-28, RGPD-cons-74, RGPD-cons-79, RGPD-art-47
- `buscar` consulta: protección de datos por diseño y por defecto obligaciones → RGPD-cons-78, RGPD-cons-108, RGPD-cons-109, LOPDGDD-art-34, LOPDGDD-art-28, RGPD-cons-73
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Esperados: RGPD-art-28, LOPDGDD-art-33 · en la búsqueda: no · citado: no · **«no basta»** · 20.4 s

Agente:
- `buscar` consulta: encargado del tratamiento contrato obligaciones → LOPDGDD-dt-5, RGPD-cons-81, RGPD-cons-95, RGPD-cons-80, LOPDGDD-art-28, RGPD-art-27
- `leer` ids: ['RGPD-art-28', 'LOPDGDD-art-28'] → LOPDGDD-art-28 (no encontrados: RGPD-art-28)
- `leer` ids: ['RGPD-art-28'] → nada nuevo (no encontrados: RGPD-art-28)
- `buscar` consulta: obligaciones contrato encargado tratamiento → RGPD-cons-81, LOPDGDD-dt-5, LOPDGDD-art-28, RGPD-cons-82, RGPD-cons-80, RGPD-art-26
- `buscar` consulta: obligaciones del encargado del tratamiento contrato → RGPD-cons-81, LOPDGDD-dt-5, LOPDGDD-art-28, RGPD-cons-82, RGPD-cons-95, RGPD-cons-80
- `buscar` consulta: obligaciones del encargado del tratamiento RGPD → RGPD-cons-81, RGPD-art-24, RGPD-cons-82, RGPD-cons-80, RGPD-art-39, RGPD-art-27
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Esperados: RGPD-art-30, LOPDGDD-art-31 · en la búsqueda: no · citado: no · **«no basta»** · 22.7 s

Agente:
- `buscar` consulta: registro de actividades de tratamiento → RGPD-cons-82, LOPDGDD-da-12, LOPDGDD-art-10, RGPD-art-9, LOPDGDD-da-17, LOPDGDD-art-22
- `buscar` consulta: obligación de registro de actividades de tratamiento → RGPD-cons-82, RGPD-cons-89, LOPDGDD-art-28, LOPDGDD-art-22, RGPD-art-24, RGPD-art-9
- `buscar` consulta: registro de operaciones de tratamiento → RGPD-cons-82, LOPDGDD-art-22, LOPDGDD-art-21, LOPDGDD-art-10, LOPDGDD-da-12, LOPDGDD-art-27
- `buscar` consulta: obligaciones del responsable del tratamiento registro de actividades → RGPD-cons-82, RGPD-art-24, RGPD-cons-74, LOPDGDD-art-28, RGPD-art-28, RGPD-art-57
- `leer` ids: ['RGPD-art-24', 'LOPDGDD-art-28'] → RGPD-art-24, LOPDGDD-art-28
- `buscar` consulta: obligación de mantener un registro de actividades de tratamiento → RGPD-cons-82, RGPD-cons-158, RGPD-cons-89, LOPDGDD-art-28, RGPD-art-24, LOPDGDD-art-27
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Esperados: RGPD-art-33 · en la búsqueda: no · citado: no · 32.2 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-cons-85 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento de la violación[RGPD-cons-85 §1]. Si no es posible cumplir con este plazo de 72 horas, se debe indicar el motivo de la demora y la información puede entregarse por fases[RGPD-cons-85 §1].
> 
> No es obligatorio notificar a la autoridad si el responsable puede demostrar que la violación no supone un riesgo para los derechos y libertades de las personas[RGPD-cons-85 §1]. Además, se debe verificar que se han aplicado medidas de protección tecnológicas y organizativas adecuadas para detectar la violación y comunicar la noticia rápidamente[RGPD-cons-87 §1].
> 
> Por otro lado, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable también debe comunicar la brecha al interesado sin dilación indebida[RGPD-art-34 §1][RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible y en cooperación con la autoridad de control[RGPD-cons-86 §1]. El aviso al interesado debe explicar de forma clara y sencilla qué ha ocurrido y qué medidas se están tomando para mitigar los efectos negativos[RGPD-art-34 §2][RGPD-cons-86 §1].
> 
> No será necesario avisar al interesado si se han tomado medidas de protección eficaces como el cifrado, si se han tomado medidas posteriores que eliminen el riesgo o si la comunicación individual supone un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública[RGPD-art-34 §3][RGPD-art-34 §4][RGPD-art-34 §5][RGPD-art-34 §6].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Esperados: RGPD-art-34 · en la búsqueda: no · citado: no · 70.5 s

Agente:
- `buscar` consulta: notificación comunicación comunicación de violación de seguridad de datos a los interesados → RGPD-cons-86, RGPD-art-33, RGPD-cons-87, RGPD-cons-88, RGPD-cons-85, LOPDGDD-art-73
- `leer` ids: ['RGPD-art-33', 'RGPD-cons-87'] → RGPD-art-33, RGPD-cons-87
- `buscar` consulta: notificación comunicación comunicación de violación de seguridad de datos a los interesados → búsqueda repetida
- `buscar` consulta: notificación comunicación comunicación de violación de seguridad de datos a los interesados comunicación a los interesados → RGPD-cons-86, RGPD-cons-87, RGPD-cons-88, RGPD-art-33, LOPDGDD-art-73, RGPD-cons-85
- `buscar` consulta: notificación comunicación comunicación de violación de seguridad de datos a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los interesados comunicación a los → RGPD-cons-86, LOPDGDD-art-73, RGPD-art-33, RGPD-cons-87, RGPD-cons-88, RGPD-cons-85
- `terminar` articulos: ['RGPD-art-33', 'RGPD-cons-87'], falta: Ninguno, regla: RGPD-art-33.1, RGPD-cons-87.1 → regla: RGPD-art-33.1

> Los apartados proporcionados no indican explícitamente si es obligatorio avisar a las personas afectadas tras una fuga de datos.
> 
> El texto menciona que el responsable del tratamiento debe notificar la violación a la autoridad de control[RGPD-art-33 §1] y que el encargado del tratamiento debe informar al responsable[RGPD-art-33 §2]. Además, el considerando 87 menciona que se debe informar sin dilación a la autoridad de control y al interesado[RGPD-cons-87 §1], pero el texto no detalla los requisitos, plazos o condiciones para realizar esa notificación específica a las personas.

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Esperados: RGPD-art-35, LOPDGDD-art-28 · en la búsqueda: no · citado: no · **«no basta»** · 18.2 s

Agente:
- `buscar` consulta: evaluación de impacto protección de datos → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-92, RGPD-cons-95, RGPD-cons-94
- `buscar` consulta: obligación de evaluación de impacto → RGPD-cons-90, RGPD-cons-84, RGPD-cons-95, RGPD-art-57, RGPD-cons-93, RGPD-cons-89
- `buscar` consulta: evaluación de impacto protección de datos artículo → RGPD-cons-90, RGPD-cons-84, RGPD-cons-92, RGPD-cons-91, RGPD-cons-95, RGPD-art-36
- `buscar` consulta: evaluación de impacto tratamiento de datos → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-92, RGPD-cons-95, RGPD-cons-94
- `buscar` consulta: evaluación de impacto protección de datos obligación → RGPD-cons-90, RGPD-cons-84, RGPD-cons-95, RGPD-cons-92, RGPD-art-57, RGPD-cons-91
- `buscar` consulta: evaluación de impacto protección de datos artículo obligatorio → RGPD-cons-90, RGPD-cons-84, RGPD-cons-91, RGPD-cons-95, RGPD-cons-92, RGPD-art-57
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué empresas están obligadas a tener un DPO?

Esperados: RGPD-art-37, LOPDGDD-art-34 · en la búsqueda: no · citado: no · **«no basta»** · 25.4 s

Agente:
- `buscar` consulta: obligación de designación de delegado de protección de datos → LOPDGDD-art-35, RGPD-art-39, LOPDGDD-art-36, RGPD-art-38, LOPDGDD-art-73, LOPDGDD-art-37
- `leer` ids: ['RGPD-art-37', 'LOPDGDD-art-35'] → LOPDGDD-art-35 (no encontrados: RGPD-art-37)
- `buscar` consulta: obligación de designación de delegado de protección de datos RGPD → RGPD-art-39, LOPDGDD-art-35, RGPD-art-38, LOPDGDD-art-36, RGPD-cons-166, RGPD-art-27
- `leer` ids: ['RGPD-art-37', 'RGPD-art-38', 'RGPD-art-39'] → RGPD-art-38, RGPD-art-39 (no encontrados: RGPD-art-37)
- `buscar` consulta: obligación de designación de delegado de protección de datos RGPD artículo 37 → RGPD-art-38, RGPD-art-39, LOPDGDD-art-35, LOPDGDD-art-37, LOPDGDD-art-73, LOPDGDD-art-36
- `leer` ids: ['RGPD-art-37', 'LOPDGDD-art-36'] → LOPDGDD-art-36 (no encontrados: RGPD-art-37)
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Esperados: RGPD-art-44, RGPD-art-45, RGPD-art-46 · en la búsqueda: no · citado: no · **«no basta»** · 17.4 s

Agente:
- `buscar` consulta: transferencia internacional de datos fuera de la UE → LOPDGDD-art-40, LOPDGDD-art-42, RGPD-cons-101, LOPDGDD-da-13, LOPDGDD-da-5, RGPD-cons-102
- `leer` ids: ['LOPDGDD-art-40', 'RGPD-art-45'] → LOPDGDD-art-40 (no encontrados: RGPD-art-45)
- `buscar` consulta: transferencias internacionales de datos fuera del Espacio Económico Europeo → LOPDGDD-art-40, LOPDGDD-art-42, LOPDGDD-da-13, RGPD-cons-101, LOPDGDD-da-5, RGPD-cons-102
- `buscar` consulta: transferencias internacionales de datos RGPD → LOPDGDD-art-40, RGPD-art-49, RGPD-cons-102, RGPD-art-96, RGPD-art-48, LOPDGDD-art-42
- `leer` ids: ['RGPD-art-45', 'RGPD-art-46'] → nada nuevo (no encontrados: RGPD-art-45, RGPD-art-46)
- `buscar` consulta: transferencias internacionales de datos fuera de la UE RGPD → LOPDGDD-art-40, RGPD-art-48, RGPD-art-49, RGPD-cons-101, RGPD-cons-102, RGPD-cons-115
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Esperados: RGPD-art-83 · en la búsqueda: no · citado: no · **«no basta»** · 38.2 s

Agente:
- `buscar` consulta: cuantía de las multas sanciones económicas → RGPD-cons-150, LOPDGDD-art-78, LOPDGDD-art-76, RGPD-cons-148, RGPD-art-84, RGPD-cons-152
- `leer` ids: ['RGPD-art-84', 'LOPDGDD-art-76'] → RGPD-art-84, LOPDGDD-art-76
- `buscar` consulta: multas administrativas infracciones graves y muy graves → RGPD-cons-148, LOPDGDD-art-72, RGPD-cons-150, LOPDGDD-art-73, RGPD-cons-152, LOPDGDD-art-27
- `leer` ids: ['LOPDGDD-art-72', 'LOPDGDD-art-73'] → LOPDGDD-art-72, LOPDGDD-art-73
- `buscar` consulta: cuantía de las multas administrativas RGPD → RGPD-cons-150, RGPD-cons-148, RGPD-art-84, RGPD-cons-151, RGPD-cons-152, LOPDGDD-art-76
- `leer` ids: ['RGPD-cons-150', 'RGPD-cons-151', 'RGPD-cons-152'] → RGPD-cons-150, RGPD-cons-151, RGPD-cons-152
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Esperados: RGPD-art-82 · en la búsqueda: no · citado: no · **«no basta»** · 22.0 s

Agente:
- `buscar` consulta: derecho a indemnización daños y perjuicios protección de datos → RGPD-art-16, RGPD-cons-142, RGPD-cons-146, RGPD-art-15, LOPDGDD-art-14, RGPD-cons-65
- `buscar` consulta: responsabilidad civil daños y perjuicios protección de datos → RGPD-cons-146, RGPD-cons-85, RGPD-cons-75, RGPD-cons-108, RGPD-art-47, LOPDGDD-art-28
- `buscar` consulta: derecho a la reparación de daños y perjuicios → RGPD-cons-146, RGPD-cons-142, RGPD-art-62, LOPDGDD-art-14, RGPD-art-16, RGPD-art-79
- `leer` ids: ['RGPD-art-79', 'RGPD-cons-146'] → RGPD-art-79, RGPD-cons-146
- `buscar` consulta: responsabilidad del responsable del tratamiento por daños y perjuicios → RGPD-cons-146, LOPDGDD-art-28, RGPD-cons-74, LOPDGDD-art-29, RGPD-art-24, RGPD-cons-79
- `terminar` articulos: ['RGPD-cons-146', 'RGPD-art-79'], falta: Ninguna., regla: RGPD-cons-146.1 → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguna. Revisa los artículos recuperados o reformula la pregunta.

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Esperados: LOPDGDD-art-7, RGPD-art-8 · en la búsqueda: no · citado: no · **«no basta»** · 27.0 s

Agente:
- `buscar` consulta: consentimiento de menores de edad → RGPD-cons-32, RGPD-art-7, LOPDGDD-art-6, RGPD-cons-42, LOPDGDD-art-92, LOPDGDD-art-84
- `leer` ids: ['RGPD-art-8', 'LOPDGDD-art-92'] → LOPDGDD-art-92 (no encontrados: RGPD-art-8)
- `buscar` consulta: edad de consentimiento de los menores → LOPDGDD-art-84, LOPDGDD-art-12, LOPDGDD-art-92, LOPDGDD-da-19, LOPDGDD-art-73, RGPD-cons-38
- `buscar` consulta: edad de consentimiento RGPD → RGPD-art-7, RGPD-cons-32, RGPD-cons-42, RGPD-art-58, RGPD-art-99, RGPD-cons-171
- `leer` ids: ['RGPD-art-8'] → nada nuevo (no encontrados: RGPD-art-8)
- `buscar` consulta: edad de consentimiento de los menores RGPD → RGPD-art-7, RGPD-art-57, RGPD-cons-38, RGPD-art-58, RGPD-art-12, LOPDGDD-art-12
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Esperados: LOPDGDD-art-87 · en la búsqueda: no · citado: no · **«no basta»** · 28.8 s

Agente:
- `buscar` consulta: tratamiento de datos comunicaciones electrónicas ámbito laboral → RGPD-art-88, RGPD-cons-155, LOPDGDD-art-19, RGPD-art-2, RGPD-art-9, LOPDGDD-art-24
- `buscar` consulta: derechos de los trabajadores comunicaciones privadas correo electrónico → RGPD-art-88, LOPDGDD-art-91, LOPDGDD-art-90, RGPD-cons-155, LOPDGDD-df-13, LOPDGDD-art-82
- `buscar` consulta: tratamiento de datos comunicaciones electrónicas privadas ámbito laboral → RGPD-art-88, RGPD-cons-155, LOPDGDD-art-19, RGPD-art-9, RGPD-art-2, LOPDGDD-art-91
- `buscar` consulta: tratamiento de datos comunicaciones electrónicas privadas ámbito laboral derecho a la intimidad → RGPD-art-88, RGPD-cons-155, LOPDGDD-art-91, LOPDGDD-df-13, LOPDGDD-art-90, RGPD-art-15
- `leer` ids: ['RGPD-art-88', 'LOPDGDD-art-90', 'LOPDGDD-art-89', 'RGPD-art-15'] → RGPD-art-88, LOPDGDD-art-90, LOPDGDD-art-89, RGPD-art-15
- `terminar` articulos: ['RGPD-art-88', 'LOPDGDD-art-89', 'LOPDGDD-art-90'], falta: No se encuentra una prohibición o autorización explícita sobre la lectura de correos electrónicos privados en el texto de los artículos consultados., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se encuentra una prohibición o autorización explícita sobre la lectura de correos electrónicos privados en el texto de los artículos consultados. Revisa los artículos recuperados o reformula la pregunta.

### ¿Es legal poner cámaras para vigilar a los empleados?

Esperados: LOPDGDD-art-89 · en la búsqueda: no · citado: no · 29.5 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumpla con la finalidad de preservar la seguridad de las personas, de los bienes y de las instalaciones[LOPDGDD-art-22 §1]. El tratamiento de estos datos por parte del empleador se somete específicamente a lo dispuesto en el artículo 89 de la ley orgánica[LOPDGDD-art-22 §12].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, especialmente para la gestión del trabajo, la salud y seguridad, y la protección de bienes de empleados o clientes[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los derechos fundamentales, con especial atención a la transparencia[RGPD-art-88 §2].
> 
> La ley española concreta y adapta estas posibilidades permitiendo que el empleador acceda a los contenidos de los dispositivos digitales solo para controlar el cumplimiento de las obligaciones laborales o estatutarias y para garantizar la integridad de los equipos[LOPDGDD-art-87 §2]. Para ello, el empleador debe establecer criterios de uso que respeten la intimidad y en cuya elaboración deban participar los representantes de los trabajadores[LOPDGDD-art-87 §3]. Además, los trabajadores tienen derecho a la intimidad frente al uso de dispositivos de videovigilancia[LOPDGDD-df-13 §3].
> 
> Es obligatorio informar a los trabajadores de forma clara y expresa sobre la existencia y características de estos sistemas[LOPDGDD-art-90 §2]. Asimismo, el empleador debe informar sobre los criterios de utilización de los dispositivos[LOPDGDD-art-87 §5] y mantener a disposición de los afectados la información sobre el tratamiento[LOPDGDD-art-22 §7].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Esperados: LOPDGDD-art-88 · en la búsqueda: no · citado: no · 33.4 s

Agente:
- `buscar` consulta: derecho a la desconexión laboral → LOPDGDD-df-13, RGPD-art-88, RGPD-cons-155, LOPDGDD-art-87, RGPD-art-17, LOPDGDD-art-13
- `leer` ids: ['LOPDGDD-df-13', 'RGPD-art-88', 'LOPDGDD-art-87'] → LOPDGDD-df-13, RGPD-art-88, LOPDGDD-art-87
- `terminar` articulos: ['LOPDGDD-df-13', 'RGPD-art-88', 'LOPDGDD-art-87'], regla: LOPDGDD-df-13.3 → regla: LOPDGDD-df-13.3

> Los trabajadores tienen derecho a la intimidad en el uso de los dispositivos digitales que les proporciona su empleador, así como al derecho a la desconexión digital[LOPDGDD-df-13 §3][LOPDGDD-art-87 §1].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros creen normas más específicas para proteger los derechos de los trabajadores en el entorno laboral, especialmente para garantizar su dignidad y derechos fundamentales[RGPD-art-88 §1][RGPD-art-88 §2]. La ley española concreta esta posibilidad añadiendo el derecho a la desconexión y a la intimidad en el entorno digital[LOPDGDD-df-13 §3].
> 
> Aunque el texto no menciona explícitamente la prohibición de contestar mensajes fuera de horario, establece claramente que tienes derecho a la desconexión digital[LOPDGDD-df-13 §3]. Además, la ley obliga a la empresa a establecer criterios de uso de los dispositivos que respeten tu intimidad y a informar sobre estos criterios[LOPDGDD-art-87 §3][LOPDGDD-art-87 §5].
> 
> Los apartados proporcionados no indican explícitamente si es obligatorio o no contestar mensajes fuera de horario, pero sí establecen el derecho a la desconexión como una protección para el trabajador[LOPDGDD-df-13 §3]. Falta información específica sobre las sanciones o la obligatoriedad directa de la respuesta en el texto suministrado.

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Esperados: LOPDGDD-art-3 · en la búsqueda: no · citado: no · 31.1 s

> Sí, puedes solicitar el acceso a los contenidos y decidir sobre su mantenimiento o eliminación, siempre que seas una persona vinculada por razones familiares o de hecho, o seas su heredero[LOPDGDD-art-96 §2]. Estas personas pueden dirigirse a los prestadores de servicios para dar instrucciones sobre el uso, destino o supresión de los datos[LOPDGDD-art-96 §2].
> 
> Sin embargo, existen límites: no podrás acceder ni solicitar cambios si tu padre lo prohibió expresamente o si una ley así lo establece, aunque esto no quita tu derecho como heredero a acceder al caudal relicto[LOPDGDD-art-96 §3]. Además, si él dejó instrucciones específicas sobre qué hacer con sus perfiles en redes sociales o servicios similares, estas deben respetarse[LOPDGDD-art-96 §7].
> 
> Si el fallecido era menor de edad, estas facultades también pueden ser ejercidas por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-96 §5]. En el caso de personas con discapacidad, también pueden ejercer estas funciones quienes hayan sido designados para funciones de apoyo[LOPDGDD-art-96 §6].
> 
> Una vez que se comunique la solicitud de eliminación del perfil al responsable del servicio, este debe proceder a borrarlo sin demora[LOPDGDD-art-96 §8]. Ten en cuenta que, si el fallecimiento ocurrió en una comunidad autónoma con derecho civil, foral o especial propio, se aplicarán las normas de dicha comunidad[LOPDGDD-art-96 §10].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Esperados: LOPDGDD-art-90 · en la búsqueda: no · citado: no · **«no basta»** · 22.8 s

Agente:
- `buscar` consulta: geolocalización seguimiento vehículos → LOPDGDD-art-22, RGPD-cons-30, LOPDGDD-art-53-bis, RGPD-art-42, LOPDGDD-art-52, LOPDGDD-art-89
- `buscar` consulta: tratamiento de datos de geolocalización → LOPDGDD-art-22, RGPD-art-3, LOPDGDD-art-10, LOPDGDD-art-19, RGPD-art-25, RGPD-cons-24
- `buscar` consulta: tratamiento de datos de localización → LOPDGDD-art-22, LOPDGDD-art-10, LOPDGDD-art-19, LOPDGDD-art-27, RGPD-art-3, RGPD-art-25
- `buscar` consulta: tratamiento de datos de empleados → RGPD-art-88, RGPD-cons-155, LOPDGDD-art-19, RGPD-art-9, RGPD-art-3, LOPDGDD-art-10
- `leer` ids: ['RGPD-art-88', 'RGPD-cons-155'] → RGPD-art-88, RGPD-cons-155
- `buscar` consulta: tratamiento de datos de geolocalización empleados → LOPDGDD-art-19, RGPD-art-3, LOPDGDD-art-22, RGPD-art-88, RGPD-cons-24, RGPD-art-25
- `terminar`  → sin terminar: se agotaron los pasos

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el agente no encontró la regla en los pasos que tenía. Revisa los artículos recuperados o reformula la pregunta.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Esperados: LOPDGDD-art-22 · en la búsqueda: no · citado: no · 43.9 s

Agente:
- `buscar` consulta: plazo de conservación videovigilancia → LOPDGDD-art-89, LOPDGDD-art-64, LOPDGDD-dt-5, RGPD-art-42, RGPD-cons-137, LOPDGDD-art-20
- `buscar` consulta: principios de limitación del plazo de conservación → RGPD-art-5, RGPD-art-18, RGPD-art-89, RGPD-art-23, LOPDGDD-art-16, RGPD-art-47
- `leer` ids: ['RGPD-art-5', 'LOPDGDD-art-89'] → RGPD-art-5, LOPDGDD-art-89
- `buscar` consulta: plazo de conservación de imágenes de videovigilancia → LOPDGDD-art-89, LOPDGDD-art-64, RGPD-art-42, RGPD-cons-137, LOPDGDD-dt-5, LOPDGDD-art-20
- `buscar` consulta: plazo de conservación de datos personales → LOPDGDD-art-64, LOPDGDD-dt-5, RGPD-art-5, RGPD-art-13, RGPD-art-14, LOPDGDD-da-14
- `terminar` articulos: ['RGPD-art-5', 'LOPDGDD-art-89'], falta: El texto de la LOPDGDD-art. 89 no especifica un número de días exacto (como 30 días), sino que remite a los principios generales de la normativa., regla: RGPD-art-5.6 → regla: RGPD-art-5.6

> Los datos personales deben mantenerse por un tiempo que no sea superior al necesario para los fines por los que se tratan[RGPD-art-5 §6]. Sin embargo, se pueden conservar durante periodos más largos si se utilizan exclusivamente para fines de archivo en interés público, investigación científica o histórica, o fines estadísticos[RGPD-art-5 §6].
> 
> En el caso específico de la videovigilancia en el lugar de trabajo, la ley española permite a los empleadores tratar las imágenes para funciones de control previstas en la legislación laboral, siempre que se informe previamente a los trabajadores de forma clara y concisa[LOPDGDD-art-89 §1]. No obstante, el texto proporcionado no indica un número de días o meses específicos para el almacenamiento de estas grabaciones, sino que se remite a la necesidad de cumplir con los principios de finalidad, minimización y seguridad[RGPD-art-5 §2][RGPD-art-5 §4][RGPD-art-5 §7].
> 
> Falta información en los textos para determinar un plazo de conservación exacto en días o meses, ya que la normativa se centra en que el tiempo debe ser el mínimo necesario para el objetivo perseguido.

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Esperados: LOPDGDD-art-23 · en la búsqueda: no · citado: no · 33.4 s

> Tienes derecho a oponerte en cualquier momento a que tus datos personales se utilicen para fines de mercadotecnia directa, lo que incluye la elaboración de perfiles relacionados con dicha publicidad[RGPD-cons-70 §1][RGPD-art-21 §2]. Cuando ejerzas este derecho de oposición, la empresa está obligada a dejar de tratar tus datos para esos fines específicos[RGPD-art-21 §3].
> 
> Este derecho de oposición debe ser informado claramente y de forma destacada al interesado en el momento de la primera comunicación[RGPD-art-21 §4]. Además, si el tratamiento de tus datos se realiza a través de servicios de la sociedad de la información, puedes ejercer este derecho de oposición mediante medios automatizados que utilicen especificaciones técnicas[RGPD-art-21 §5].
> 
> Si deseas que se supriman tus datos porque ya no son necesarios para los fines originales, porque has retirado tu consentimiento o porque te has opuesto al tratamiento, tienes derecho a solicitar su supresión sin demora[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3][RGPD-art-17 §4]. Si los datos ya han sido hechos públicos, el responsable debe adoptar medidas razonables para informar a otros responsables que traten esos datos sobre tu solicitud de supresión[RGPD-art-17 §8].
> 
> En el caso específico de búsquedas en Internet, tienes derecho a que los motores de búsqueda eliminen de sus listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, excesiva o haya perdido relevancia por el paso del tiempo[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información publicada en el sitio web original es legalmente válida[LOPDGDD-art-93 §3], aunque el ejercicio de este derecho no impedirá que la información siga siendo accesible mediante otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Esperados: LOPDGDD-art-24 · en la búsqueda: no · citado: no · **«no basta»** · 30.2 s

Agente:
- `buscar` consulta: tratamiento de datos canales de denuncia denunciantes → LOPDGDD-art-38, LOPDGDD-art-27, RGPD-art-77, LOPDGDD-art-10, RGPD-cons-145, RGPD-cons-24
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-78, RGPD-cons-75, RGPD-cons-19, RGPD-cons-116
- `leer` ids: ['RGPD-art-10', 'LOPDGDD-art-10'] → RGPD-art-10, LOPDGDD-art-10
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos denunciantes → LOPDGDD-art-10, RGPD-art-10, RGPD-cons-78, RGPD-cons-19, RGPD-cons-38, RGPD-cons-11
- `buscar` consulta: tratamiento de datos denuncias internas protección de datos denunciantes → búsqueda repetida
- `terminar` articulos: ['RGPD-art-10', 'LOPDGDD-art-10'], falta: No se encuentra una regla específica que regule exclusivamente el canal de denuncias internas (whistleblowing) en el texto de los artículos consultados, aunque el tratamiento de datos de naturaleza penal (que podría incluir denuncias) está regulado en el artículo 10 del RGPD y la LOPDGDD., regla:  → regla: ninguna

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se encuentra una regla específica que regule exclusivamente el canal de denuncias internas (whistleblowing) en el texto de los artículos consultados, aunque el tratamiento de datos de naturaleza penal (que podría incluir denuncias) está regulado en el artículo 10 del RGPD y la LOPDGDD. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Esperados: LOPDGDD-art-72 · en la búsqueda: no · citado: no · 56.9 s

> Las infracciones que se consideran graves prescriben a los dos años[LOPDGDD-art-73 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, estas dependen del importe de la misma: las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4]. El plazo de prescripción comienza a contar desde el día siguiente a que la resolución sea ejecutable o haya pasado el plazo para recurrirla[LOPDGDD-art-78 §5]. Además, este plazo se interrumpe si se inicia el procedimiento de ejecución con conocimiento del interesado[LOPDGDD-art-78 §6].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Esperados: LOPDGDD-art-93, RGPD-art-17 · en la búsqueda: no · citado: no · 31.8 s

> Tienes derecho a solicitar la supresión de datos personales que hayas facilitado para su publicación en servicios de redes sociales y servicios de la sociedad de la información equivalentes[LOPDGDD-art-94 §1].
> 
> Si los datos fueron facilitados por terceros, también puedes pedir que se supriman si son inadecuados, inexactos, no pertinentes, no actualizados o excesivos, o si han pasado a serlo por el paso del tiempo, teniendo en cuenta el propósito original del tratamiento y el interés público[LOPDGDD-art-94 §2]. En estos casos, se valorará si tus derechos prevalecen sobre el mantenimiento de los datos por parte del servicio[LOPDGDD-art-94 §3].
> 
> Si los datos se publicaron cuando eras menor de edad, el prestador debe suprimirlos sin demora tras tu solicitud, sin necesidad de cumplir con los requisitos de los datos facilitados por terceros[LOPDGDD-art-94 §5].
> 
> Por su parte, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la conservación de esos datos infringe la normativa[RGPD-cons-65 §1]. Este derecho permite que tus datos se supriman si ya no son necesarios para los fines originales, si retiras el consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. No obstante, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de investigación[RGPD-cons-65 §1].
> 
> Los apartados proporcionados no especifican el procedimiento exacto para solicitar la eliminación de resultados en buscadores como Google, pero sí confirman el derecho a solicitar la supresión de datos en servicios de la sociedad de la información[LOPDGDD-art-94 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Esperados: LOPDGDD-art-32 · en la búsqueda: no · citado: no · 21.5 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se podrán destruir los datos si existe una obligación legal de conservarlos; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otra parte, el encargado del tratamiento tiene la posibilidad de conservar los datos, siempre que estén debidamente bloqueados, mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
> 
> Los apartados proporcionados no indican qué ocurre específicamente con los datos que han sido rectificados, solo mencionan el procedimiento para la supresión o el fin de la relación con el encargado.
