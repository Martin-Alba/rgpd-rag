# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `fallback`. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 32 / 0 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 318 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 3 |
| · “not enough” | 0% |
| · answered without it (may mislead) | 1 |
| Agent used / found a rule | 3 / 3 |
| Total time, median / max | 29.0 s / 59.5 s |
| Context check, median | 10.4 s |
| Agent, median | 11.0 s |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 32.5 s

> Un dato personal es cualquier información sobre una persona física que pueda ser identificada o identificada de forma directa o indirecta[RGPD-art-4 §2]. Para determinar si una persona es identificable, se deben tener en cuenta todos los medios que razonablemente pueda utilizar el responsable del tratamiento o cualquier otra persona para identificarla, considerando factores objetivos como el coste y el tiempo necesarios, así como la tecnología disponible y sus avances[RGPD-cons-26 §1].
> 
> Los datos personales seudonimizados también se consideran información sobre una persona identificable, ya que se pueden atribuir a una persona física mediante el uso de información adicional[RGPD-cons-26 §1]. Por el contrario, la información anónima, que no guarda relación con una persona identificada o identificable, o que ha sido convertida en anónima de forma que el interesado deje de ser identificable, no está sujeta a los principios de protección de datos[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 24.0 s

> Cualquier empresa que trate datos personales debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas físicas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-cons-39 §1][RGPD-art-5 §2].
> 
> Es obligatorio que los datos se recojan con fines específicos, explícitos y legítimos, y que no se utilicen después para fines incompatibles con los originales[RGPD-art-5 §3]. Además, la empresa debe aplicar el principio de minimización, asegurándose de que los datos sean adecuados, pertinentes y limitados estrictamente a lo necesario para los fines previstos[RGPD-art-5 §4][RGPD-cons-39 §1].
> 
> La empresa debe garantizar que los datos sean exactos y se actualicen o supriman sin demora si son incorrectos[RGPD-art-5 §5]. También debe respetar la limitación del plazo de conservación, manteniendo los datos solo durante el tiempo necesario para su finalidad, a menos que se trate de fines de archivo en interés público, investigación o estadísticas[RGPD-art-5 §6][RGPD-cons-39 §1].
> 
> Finalmente, se debe garantizar la integridad y confidencialidad de los datos mediante medidas de seguridad que eviten su pérdida, destrucción o uso no autorizado[RGPD-art-5 §7]. La empresa es responsable de cumplir estos principios y debe ser capaz de demostrarlo[RGPD-art-5 §8]. Para lograrlo, debe aplicar medidas de protección desde el diseño y por defecto, como la seudonimización y la reducción del tratamiento de datos[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: yes · 50.3 s

Initial answer discarded: it only cited recitals.

Agent:
- `buscar` consulta: bases de legitimación tratamiento datos → RGPD-cons-40, LOPDGDD-art-8, RGPD-art-6, RGPD-cons-47, LOPDGDD-art-19, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → RGPD-art-6, LOPDGDD-art-8
- `terminar` articulos: ['RGPD-art-6', 'LOPDGDD-art-8'], regla: RGPD-art-6.1 → regla: RGPD-art-6.1

> El tratamiento de datos personales es legal sin necesidad de consentimiento cuando se cumpla alguna de las condiciones establecidas en el Reglamento General de Protección de Datos[RGPD-art-6 §1].
> 
> Entre estas situaciones se encuentra cuando el tratamiento es necesario para ejecutar un contrato en el que la persona es parte o para aplicar medidas previas a ese contrato[RGPD-art-6 §3]. También es legal si es necesario para cumplir una obligación legal que afecte al responsable del tratamiento[RGPD-art-6 §4], para proteger intereses vitales de la persona o de otra persona física[RGPD-art-6 §5], o para cumplir una misión de interés público o el ejercicio de poderes públicos[RGPD-art-6 §6].
> 
> Además, se permite el tratamiento cuando sea necesario para satisfacer intereses legítimos del responsable o de un tercero, siempre que estos intereses no sean superiores a los derechos y libertades del interesado, especialmente si se trata de un niño[RGPD-art-6 §7]. No obstante, esta opción de intereses legítimos no se puede usar cuando las autoridades públicas actúan en el ejercicio de sus funciones[RGPD-art-6 §8].
> 
> En cuanto a la obligación legal, el RGPD exige que el tratamiento se base en el Derecho de la Unión o de los Estados miembros[RGPD-art-6 §11][RGPD-art-6 §12] y que la finalidad esté detallada en dicha base jurídica[RGPD-art-6 §13]. La LOPDGDD concreta que esta obligación debe estar prevista en una norma de Derecho de la Unión o en una norma con rango de ley, y aclara que dicha norma puede fijar condiciones específicas como medidas de seguridad adicionales o tipos de datos permitidos[LOPDGDD-art-8 §1].
> 
> Respecto al ejercicio de poderes públicos, el RGPD permite que los Estados miembros fijen requisitos más específicos para garantizar un tratamiento justo[RGPD-art-6 §9] y que la base jurídica determine las condiciones generales, tipos de datos y plazos de conservación[RGPD-art-6 §13]. La LOPDGDD especifica que, en este caso, el tratamiento debe derivar directamente de una competencia otorgada por una norma con rango de ley[LOPDGDD-art-8 §2].

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 22.2 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario se haya retractado no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, la normativa exige que retirar el consentimiento sea tan fácil como darlo[RGPD-art-7 §3].
> 
> También es importante que el usuario haya sido informado de este derecho antes de dar su consentimiento[RGPD-art-7 §3]. El responsable del tratamiento debe ser capaz de demostrar que el usuario dio su consentimiento inicialmente[RGPD-art-7 §1].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: yes · 50.2 s

Agent:
- `buscar` consulta: categorías especiales de datos salud → RGPD-cons-53, RGPD-cons-54, RGPD-art-9, RGPD-cons-52, LOPDGDD-da-17, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-9', 'LOPDGDD-da-17'] → RGPD-art-9, LOPDGDD-da-17
- `terminar` articulos: ['RGPD-art-9', 'LOPDGDD-da-17'], regla: RGPD-art-9.1, RGPD-art-9.2, LOPDGDD-da-17.1 → regla: RGPD-art-9.1, RGPD-art-9.2, LOPDGDD-da-17.1

> Por regla general, está prohibido tratar datos personales que revelen el estado de salud de una persona[RGPD-art-9 §1]. Sin embargo, esta prohibición no se aplica si el usuario da su consentimiento explícito para que la aplicación trate esos datos con fines específicos[RGPD-art-9 §3].
> 
> También es posible el tratamiento si es necesario para fines de medicina preventiva, laboral, diagnóstico médico o para la gestión de servicios de asistencia sanitaria y social, siempre que se haga sobre la base de una ley de la Unión o de los Estados miembros o mediante un contrato con un profesional sanitario[RGPD-art-9 §10]. Además, el tratamiento puede realizarse si es necesario por razones de interés público en el ámbito de la salud pública, como la protección frente a amenazas transfronterizas graves[RGPD-art-9 §11].
> 
> En el caso de que el tratamiento se realice por un profesional que esté sujeto a la obligación de secreto profesional, se permite el uso de estos datos para los fines de medicina preventiva o laboral mencionados anteriormente[RGPD-art-9 §13].
> 
> La normativa española concreta que los tratamientos de datos de salud y genéticos están amparados cuando se regulen en leyes específicas, como la Ley General de Sanidad o la Ley de Prevención de Riesgos Laborales[LOPDGDD-da-17 §1][LOPDGDD-da-17 §2][LOPDGDD-da-17 §3].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 35.6 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle en ese mismo momento información detallada sobre quién es el responsable del tratamiento y cómo contactarlo, así como los datos de contacto del delegado de protección de datos si existe[RGPD-art-13 §2][RGPD-art-13 §3]. También debes explicar para qué fines se usarán los datos y cuál es la base jurídica que justifica ese tratamiento[RGPD-art-13 §4].
> 
> Es necesario informar sobre los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6]. Si vas a enviar los datos a un tercer país u organización internacional, debes indicar tu intención, si existe una decisión de adecuación de la Comisión o, en su defecto, qué garantías se han adoptado y cómo obtener una copia de estas[RGPD-art-13 §7]. Si el tratamiento se basa en intereses legítimos, debes especificar cuáles son esos intereses[RGPD-art-13 §5].
> 
> Para garantizar un tratamiento transparente, debes comunicar el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. También debes informar sobre los derechos del cliente, como el acceso, rectificación, supresión, limitación del tratamiento, oposición y portabilidad[RGPD-art-13 §10], además del derecho a retirar el consentimiento en cualquier momento si este es la base legal[RGPD-art-13 §11] y el derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la entrega de datos es obligatoria por un contrato o ley, debes informar al cliente de ello y de las consecuencias de no facilitar los datos[RGPD-art-13 §13]. Asimismo, debes avisar si existen decisiones automatizadas o perfiles, explicando la lógica aplicada y las consecuencias previstas[RGPD-art-13 §14]. Finalmente, si planeas usar los datos para un fin distinto al original, debes informar sobre ese nuevo propósito antes de hacerlo[RGPD-art-13 §15].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 35.4 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de información o actuación sobre tus derechos[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede alargarse otros dos meses si la solicitud es compleja o si hay muchas solicitudes pendientes, pero en ese caso la empresa debe avisarte en el primer mes indicando los motivos del retraso[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el mismo plazo de un mes, explicando las razones de su decisión y cómo puedes presentar una reclamación o acudir a la justicia[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 39.8 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron[RGPD-art-17 §2]. También puedes pedir que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Además, tienes derecho a que se supriman los datos cuando se cumpla una obligación legal de la Unión o de los Estados miembros[RGPD-art-17 §6] o cuando se hayan obtenido en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7].
> 
> Sin embargo, no puedes exigir el borrado en todos los casos. El derecho de supresión no se aplica si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación, o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el contexto de redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1] y también aquellos que terceros hayan publicado sobre ti si son inadecuados, inexactos, no pertinentes, excesivos o han quedado desactualizados por el paso del tiempo[LOPDGDD-art-94 §2]. Si el afectado demuestra que sus derechos prevalecen sobre el mantenimiento de esos datos, la supresión debe procederse[LOPDGDD-art-94 §3]. No obstante, se exceptúan de esta última regla los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Si los datos fueron facilitados durante tu minoría de edad, el prestador debe suprimirlos sin demora por tu simple solicitud, sin necesidad de cumplir los requisitos de relevancia mencionados anteriormente[LOPDGDD-art-94 §5].
> 
> Si los datos ya han sido hechos públicos, el responsable del tratamiento debe adoptar medidas razonables, según la tecnología disponible, para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces, copias o réplicas[RGPD-art-17 §8][RGPD-cons-66 §1].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 23.4 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Sin embargo, este derecho no es absoluto y solo se aplica en ciertas condiciones. Para que puedas llevarte tus datos, el tratamiento de los mismos debe estar basado en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1]. También es necesario que el tratamiento se realice por medios automatizados[RGPD-art-20 §3].
> 
> Es importante que sepas que este derecho no se aplica si los datos se tratan para cumplir una misión de interés público, para el ejercicio de poderes públicos o para cumplir una obligación legal[RGPD-art-20 §5][RGPD-cons-68 §1]. Además, el ejercicio de este derecho no puede afectar negativamente a los derechos y libertades de otras personas[RGPD-art-20 §6].
> 
> Por último, el derecho a la portabilidad no sustituye ni afecta a tu derecho a que tus datos sean suprimidos[RGPD-art-20 §5].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: yes · cited: yes · 34.0 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un préstamo en línea, si esta decisión produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y la entidad, si está autorizada por el Derecho de la Unión o de los Estados miembros que establezca medidas de salvaguarda, o si tú has dado tu consentimiento explícito[RGPD-art-22 §2][RGPD-art-22 §3][RGPD-art-22 §4][RGPD-art-22 §5].
> 
> En esos casos permitidos, la entidad debe garantizar que puedes obtener intervención humana, expresar tu punto de vista e impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir información específica para ti y garantías adecuadas[RGPD-cons-71 §1].
> 
> Es importante destacar que estas decisiones no pueden basarse en categorías especiales de datos (como salud o religión) a menos que se cumplan condiciones muy específicas y se tomen medidas de protección adicionales[RGPD-art-22 §7]. Asimismo, el responsable debe usar procedimientos estadísticos adecuados para evitar errores o discriminaciones por motivos de raza, religión u orientación sexual[RGPD-cons-71 §2].
> 
> Por otro lado, la normativa española establece que, en sistemas de información crediticia, se presume lícito el tratamiento de datos sobre incumplimientos de pagos, pero esta presunción no cubre el uso de información adicional para realizar un perfilado del deudor mediante técnicas de calificación crediticia[LOPDGDD-art-20 §1][LOPDGDD-art-20 §12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 20.4 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas desde el momento en que se determinan los medios de tratamiento y durante el propio tratamiento[RGPD-art-25 §1]. El objetivo es garantizar que se cumplan los principios de protección de datos, como la minimización de datos y la seudonimización, para proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Esto implica que el sistema debe estar configurado por defecto para que solo se traten los datos estrictamente necesarios para cada fin específico[RGPD-art-25 §2]. Estas medidas deben controlar la cantidad de datos recogidos, cuánto tiempo se conservan y quién puede acceder a ellos, asegurando que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Para lograr esto, el responsable debe adoptar políticas internas y medidas que aseguren la protección desde el diseño y por defecto[RGPD-cons-78 §1]. Estas acciones pueden incluir reducir al máximo el tratamiento de datos, seudonimizar la información lo antes posible y dar transparencia a las funciones del tratamiento, permitiendo que los interesados supervisen cómo se usan sus datos[RGPD-cons-78 §1].
> 
> Además, se debe fomentar que los productores de aplicaciones y servicios tengan en cuenta el derecho a la protección de datos durante el desarrollo de sus productos, asegurándose de que los responsables y encargados puedan cumplir con sus obligaciones legales[RGPD-cons-78 §1]. Estos principios también deben aplicarse en el contexto de los contratos públicos[RGPD-cons-78 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 33.1 s

> El contrato con el proveedor (encargado del tratamiento) debe ser por escrito o en formato electrónico y vincularlo legalmente respecto de usted. Debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3][RGPD-art-28 §18].
> 
> En el documento, el proveedor debe comprometerse a tratar los datos únicamente siguiendo sus instrucciones documentadas, incluyendo las transferencias a terceros países o internacionales, a menos que la ley le obligue a lo contrario[RGPD-art-28 §4]. También debe garantizar que las personas autorizadas para tratar los datos respeten la confidencialidad[RGPD-art-28 §5] y que tome todas las medidas necesarias de seguridad[RGPD-art-28 §6].
> 
> El contrato debe obligar al proveedor a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8] y a ayudarle a cumplir con las obligaciones de seguridad y notificación de brechas[RGPD-art-28 §9]. Además, debe incluir la obligación de devolver o suprimir los datos al finalizar el servicio, a menos que la ley exija su conservación[RGPD-art-28 §10], y de poner a su disposición la información necesaria para auditorías o inspecciones[RGPD-art-28 §11].
> 
> Si este proveedor decide contratar a otro subencargado, el contrato debe imponerle a este último las mismas obligaciones de protección de datos que usted le impuso al primer proveedor[RGPD-art-28 §13]. El proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese subencargado[RGPD-art-28 §13].
> 
> Para garantizar que el proveedor es fiable, usted debe elegir a uno que ofrezca garantías suficientes para aplicar medidas técnicas y organizativas adecuadas[RGPD-art-28 §1]. Como prueba de estas garantías, puede utilizarse la adhesión del proveedor a un código de conducta o a un mecanismo de certificación[RGPD-art-28 §14]. El contrato puede basarse, total o parcialmente, en las cláusulas contractuales tipo aprobadas por la Comisión o por una autoridad de control[RGPD-art-28 §15][RGPD-art-28 §16][RGPD-art-28 §17].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 24.3 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española refuerza esta obligación indicando que el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias que marca el Reglamento[LOPDGDD-art-31 §1][LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio, añadidura o supresión que hagas en dicho registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de llevar el registro no se aplica a empresas o asociaciones que tengan menos de 250 empleados, a menos que el tratamiento sea recurrente, incluya categorías especiales de datos, datos de condenas penales o suponga un riesgo para los derechos de las personas[RGPD-art-30 §5].
> 
> El registro debe estar disponible por escrito o en formato electrónico[RGPD-art-30 §14] y debes ponerlo a disposición de la autoridad de control cuando te lo solicite[RGPD-art-30 §15]. El objetivo de mantener estos registros es demostrar que cumples con la normativa y permitir que la autoridad supervise tus operaciones[RGPD-cons-82 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 27.4 s

> En caso de que se haya producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, en un plazo máximo de 72 horas después de que el responsable haya tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Si no es posible realizar la notificación dentro de las 72 horas, se debe indicar el motivo del retraso[RGPD-art-33 §1]. No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible para que la persona afectada pueda tomar las medidas necesarias para protegerse[RGPD-cons-86 §1].
> 
> Para la notificación a la autoridad, se debe incluir la naturaleza de la violación, el número aproximado de interesados y registros afectados, los datos de contacto del delegado de protección de datos, las posibles consecuencias y las medidas adoptadas para solucionar el problema[RGPD-art-33 §4][RGPD-art-33 §5][RGPD-art-33 §6][RGPD-art-33 §7]. El responsable también debe documentar cualquier violación de la seguridad, incluyendo sus efectos y las medidas correctivas aplicadas[RGPD-art-33 §9].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 22.8 s

> Sí, es obligatorio avisar a las personas afectadas cuando sea probable que la violación de la seguridad de los datos personales suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, explicando qué ocurrió, cuáles son las posibles consecuencias y qué medidas se han tomado para solucionar el problema o mitigar los efectos negativos[RGPD-art-34 §2][RGPD-cons-86 §1]. Además, se debe facilitar el contacto del delegado de protección de datos o de otro punto de contacto para obtener más información[RGPD-art-33 §5].
> 
> No será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de seguridad adecuadas como el cifrado que impiden que los datos sean legibles por personas no autorizadas[RGPD-art-34 §4], si se tomaron medidas posteriores que eliminan el riesgo para el interesado[RGPD-art-34 §5], o si comunicar el incidente supusiera un esfuerzo desproporcionado, en cuyo caso se deberá optar por una comunicación pública o medida equivalente[RGPD-art-34 §6].
> 
> La autoridad de control puede exigir que se realice la comunicación si considera que existe un alto riesgo, o bien puede decidir que se cumple alguna de las condiciones de exención mencionadas anteriormente[RGPD-art-34 §7]. Para determinar si ha habido una violación y decidir sobre la notificación, se debe verificar si se aplicó la protección tecnológica y organizativa adecuada[RGPD-cons-87 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: yes · cited: yes · 24.1 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, conlleve un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente cuando se utilicen nuevas tecnologías[RGPD-art-35 §1].
> 
> La ley obliga a realizar esta evaluación específicamente en tres casos: cuando se haga una evaluación sistemática y exhaustiva de aspectos personales mediante tratamiento automatizado para crear perfiles o tomar decisiones con efectos jurídicos o significativos[RGPD-art-35 §4], cuando se trate a gran escala categorías especiales de datos o datos de condenas e infracciones penales[RGPD-art-35 §5], y cuando se realice una observación sistemática a gran escala en una zona de acceso público[RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la necesidad y proporcionalidad del tratamiento, los riesgos para los interesados y las medidas para afrontar esos riesgos[RGPD-art-35 §12][RGPD-art-35 §13][RGPD-art-35 §14]. Además, se debe valorar la particular gravedad y probabilidad del riesgo considerando el contexto y los fines del tratamiento[RGPD-cons-90 §1].
> 
> Si la evaluación muestra que el tratamiento implica un alto riesgo que no puede mitigarse con medidas adecuadas de tecnología y costes razonables, debes consultar a la autoridad de control antes de empezar[RGPD-cons-84 §1][RGPD-cons-94 §1].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 38.8 s

> Las empresas y entidades que están obligadas a designar un delegado de protección de datos son aquellas que cumplen con los supuestos previstos en el artículo 37.1 del Reglamento (UE) 2016/679[LOPDGDD-art-34 §1][RGPD-art-37 §1]. Estos supuestos incluyen cuando el tratamiento lo realiza una autoridad u organismo público (excepto los tribunales en funciones judiciales), o cuando las actividades principales impliquen una observación habitual y sistemática de interesados a gran escala, o el tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §2][RGPD-art-37 §3][RGPD-art-37 §4].
> 
> Además, la ley española establece que la designación es obligatoria en todo caso para las siguientes entidades: los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes y universidades públicas y privadas[LOPDGDD-art-34 §3], las entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten datos a gran escala[LOPDGDD-art-34 §4], los prestadores de servicios de la sociedad de la información que elaboren perfiles de usuarios a gran escala[LOPDGDD-art-34 §5], las entidades de crédito[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], las empresas de servicios de inversión[LOPDGDD-art-34 §9], los distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], las entidades responsables de ficheros comunes de solvencia o prevención de fraude[LOPDGDD-art-34 §11], las entidades de publicidad y prospección comercial que realicen perfiles o tratamientos basados en preferencias[LOPDGDD-art-34 §12], los centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos por canales electrónicos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].
> 
> Es importante notar que, aunque los profesionales de la salud que ejerzan su actividad a título individual están exceptuados de esta obligación[LOPDGDD-art-34 §14], cualquier otro responsable o encargado del tratamiento que no esté incluido en la lista anterior puede designar un delegado de manera voluntaria[LOPDGDD-art-34 §19].

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: yes · 31.4 s

Agent:
- `buscar` consulta: transferencia internacional de datos terceros países → RGPD-cons-101, LOPDGDD-da-13, RGPD-cons-102, RGPD-art-45, RGPD-cons-115, LOPDGDD-art-40
- `leer` ids: ['RGPD-art-45', 'LOPDGDD-art-40'] → RGPD-art-45, LOPDGDD-art-40
- `terminar` articulos: ['RGPD-art-45', 'LOPDGDD-art-40'], regla: RGPD-art-45.1 → regla: RGPD-art-45.1

> Puedes realizar una transferencia de datos personales a un tercer país, como Estados Unidos, siempre que la Comisión haya decidido que dicho país garantiza un nivel de protección adecuado[RGPD-art-45 §1]. En este caso, no necesitarías solicitar ninguna autorización específica para realizar la transferencia[RGPD-art-45 §1].
> 
> Para determinar si un país ofrece ese nivel de protección, la Comisión evalúa factores como el Estado de Derecho, el respeto a los derechos humanos, la legislación vigente sobre seguridad y protección de datos, y la existencia de autoridades de control independientes con poderes de ejecución[RGPD-art-45 §3][RGPD-art-45 §4][RGPD-art-45 §5].
> 
> La Comisión publica una lista oficial de los países, territorios o sectores que cumplen con estos requisitos en el Diario Oficial de la Unión Europea y en su página web[RGPD-art-45 §12]. Además, la Comisión supervisa continuamente esta situación y puede retirar la decisión de adecuación si el nivel de protección deja de cumplirse[RGPD-art-45 §7][RGPD-art-45 §8].
> 
> Por otro lado, la normativa española establece que estas transferencias deben cumplir con el Reglamento (UE) 2016/679 (RGPD), la Ley Orgánica de Protección de Datos y Garantías de los Derechos Digitales (LOPDGDD), así como las normas de desarrollo y circulares de la Agencia Española de Protección de Datos[LOPDGDD-art-40 §1]. Es fundamental que el tratamiento de los datos durante la transferencia respete siempre los principios de protección de datos establecidos en estas normas[LOPDGDD-art-40 §2].
> 
> Los apartados proporcionados no indican si Estados Unidos está actualmente en esa lista de países con nivel de protección adecuado, por lo que deberías consultar la lista oficial mencionada en el RGPD-art-45.12 para confirmar la situación actual de ese país.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 55.9 s

> Las multas administrativas por infracciones de protección de datos se determinan en función de las circunstancias de cada caso individual[RGPD-art-83 §2]. Para decidir la cuantía, la autoridad de control debe tener en cuenta factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para reparar los daños, el grado de responsabilidad del responsable o encargado, las infracciones anteriores, el grado de cooperación con la autoridad, las categorías de datos afectados, cómo se tuvo conocimiento de la infracción y la adhesión a códigos de conducta o certificaciones[RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> Existen diferentes niveles de sanciones dependiendo de la infracción cometida:
> 
> Para infracciones relacionadas con las obligaciones del responsable y del encargado (como los artículos 8, 11, 25 a 39, 42 y 43), las obligaciones de los organismos de certificación y las de la autoridad de control, la multa puede ser de hasta 10.000.000 de euros o, para empresas, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §14][RGPD-art-83 §15][RGPD-art-83 §16][RGPD-art-83 §17][RGPD-art-83 §18].
> 
> Para infracciones sobre los principios básicos de tratamiento (incluyendo el consentimiento), los derechos de los interesados, las transferencias internacionales de datos, las obligaciones del Derecho de los Estados miembros y el incumplimiento de resoluciones de la autoridad de control, la multa puede ser de hasta 20.000.000 de euros o, para empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §19][RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §23][RGPD-art-83 §24].
> 
> El incumplimiento de las resoluciones de la autoridad de control (artículo 58.2) también se sanciona con multas de hasta 20.000.000 de euros o hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, optándose por la mayor cuantía[RGPD-art-83 §25][RGPD-art-83 §26].
> 
> En el caso de infracciones muy graves, la LOPDGDD especifica que se consideran como tales aquellas que supongan una vulneración sustancial de los principios y garantías del Reglamento, como el tratamiento sin base legal, el incumplimiento de requisitos de consentimiento, el uso de datos para finalidades incompatibles, el tratamiento de categorías especiales de datos sin cumplir los requisitos, el tratamiento de datos de condenas penales fuera de los supuestos permitidos, la omisión del deber de informar, la vulneración del deber de confidencialidad, la exigencia de pagos para acceder a información o derechos, la obstaculización del ejercicio de derechos, la falta de garantías en transferencias internacionales, el incumplimiento de resoluciones de la autoridad, el incumplimiento del bloqueo de datos, la no facilitación de acceso a la autoridad, la resistencia a la función inspectora, la reversión deliberada de anonimización y las infracciones del artículo 83.6 del Reglamento[LOPDGDD-art-72 §1][LOPDGDD-art-72 §2][LOPDGDD-art-72 §3][LOPDGDD-art-72 §4][LOPDGDD-art-72 §5][LOPDGDD-art-72 §6][LOPDGDD-art-72 §7][LOPDGDD-art-72 §8][LOPDGDD-art-72 §9][LOPDGDD-art-72 §10][LOPDGDD-art-72 §11][LOPDGDD-art-72 §12][LOPDGDD-art-72 §13][LOPDGDD-art-72 §14][LOPDGDD-art-72 §15][LOPDGDD-art-72 §16][LOPDGDD-art-72 §17][LOPDGDD-art-72 §18][LOPDGDD-art-72 §19]. Estas infracciones prescriben a los tres años[LOPDGDD-art-72 §1].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 24.7 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que resulten de una infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, si la empresa actúa como encargada del tratamiento, solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó el daño, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno de ellos será considerado responsable de la totalidad de los daños para asegurar que tú recibas una indemnización efectiva.[RGPD-art-82 §4]
> 
> Si uno de los responsables paga la indemnización total por el perjuicio, esa entidad tendrá derecho a reclamar a los demás responsables la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para reclamar esta indemnización, deberás presentar las acciones judiciales ante los tribunales competentes según la ley del Estado miembro correspondiente.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 18.7 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos personales en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la del Reglamento General de Protección de Datos (RGPD), que establece por defecto una edad de 16 años para que el consentimiento sea válido sin intervención de los padres[RGPD-art-8 §1]. No obstante, el RGPD permite que cada país fije una edad menor, siempre que no sea inferior a los 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, en nuestro país, la edad mínima para que un menor actúe por sí mismo es de 14 años[LOPDGDD-art-7 §1]. Si el menor tiene menos de esa edad, el consentimiento debe ser otorgado o autorizado por el titular de la patria potestad o tutela[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 20.8 s

> Tu empleador puede acceder a los contenidos de los dispositivos digitales que te ha facilitado, pero solo con el objetivo de controlar el cumplimiento de tus obligaciones laborales o estatutarias y para garantizar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Sin embargo, tienes derecho a la protección de tu intimidad en el uso de esos dispositivos[LOPDGDD-art-87 §1]. Por ello, la empresa debe establecer criterios de uso que respeten los estándares mínimos de protección de tu intimidad, basándose en los usos sociales y en tus derechos constitucionales y legales[LOPDGDD-art-87 §3]. Además, la empresa debe informarte sobre estos criterios de utilización[LOPDGDD-art-87 §5].
> 
> Si la empresa permite que uses el dispositivo para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo determinar en qué periodos puedes usar el dispositivo para fines personales[LOPDGDD-art-87 §4].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 27.7 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan condiciones específicas. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el artículo 20.3 del Estatuto de los Trabajadores y en la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites inherentes[LOPDGDD-art-89 §1].
> 
> Para que esta vigilancia sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma expresa, clara y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el tratamiento de imágenes por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la ley[LOPDGDD-art-22 §12].
> 
> Es importante destacar que la ley permite el tratamiento de imágenes mediante cámaras con la finalidad de preservar la seguridad de las personas, bienes e instalaciones[LOPDGDD-art-22 §1]. No obstante, la ley española añade una protección específica para el ámbito laboral: el uso de cámaras para el control de funciones laborales debe ajustarse estrictamente a lo que permite la legislación laboral vigente[LOPDGDD-art-89 §1].
> 
> Existen prohibiciones y límites claros: nunca se podrá instalar videovigilancia en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Además, si se captara la comisión flagrante de un acto ilícito, se consideraría cumplido el deber de informar si existe el dispositivo de información requerido por la ley[LOPDGDD-art-89 §2].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 30.2 s

> No, no pueden obligarte a contestar mensajes del trabajo fuera de tu horario laboral. Tienes derecho a la desconexión digital para asegurar que se respete tu tiempo de descanso, vacaciones y permisos, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá de la naturaleza de tu relación laboral y se decidirá mediante la negociación colectiva o, si no existe, mediante un acuerdo entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2].
> 
> Para garantizar este derecho, el empleador debe crear una política interna dirigida a todos los trabajadores, incluso a los directivos. Esta política debe definir cómo se ejerce la desconexión y establecer acciones de formación para evitar la fatiga informática por el uso de herramientas tecnológicas[LOPDGDD-art-88 §3]. Este derecho se mantiene incluso si trabajas a distancia o si usas herramientas de la empresa en tu domicilio[LOPDGDD-art-88 §3].
> 
> Además, la ley española permite que los Estados miembros establezcan normas más específicas para proteger los derechos de los trabajadores en el ámbito laboral, como la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben incluir medidas para proteger la dignidad humana y los derechos fundamentales de los empleados[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 30.2 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, y también su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, existe una excepción: no podrán acceder a esos datos ni solicitar su modificación o eliminación si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. No obstante, esta prohibición no impide que los herederos accedan a los datos que tengan carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si su padre designó específicamente a personas o instituciones para estas tareas, estas también podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de que se trate de un menor fallecido, estas facultades pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5]. Si la persona fallecida tenía una discapacidad, además de los anteriores, pueden ejercer estas facultades quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades estén incluidas en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Además, la ley española establece que las personas legitimadas pueden decidir sobre el mantenimiento o la eliminación de los perfiles de personas fallecidas en redes sociales o servicios similares, a menos que el fallecido hubiera dado instrucciones específicas sobre este tema[LOPDGDD-art-96 §7]. En ese caso, el responsable del servicio debe borrar el perfil sin demora tras recibir la solicitud[LOPDGDD-art-96 §8].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 20.1 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-90 §1].
> 
> Para que esto sea válido, la empresa tiene la obligación de informarte de forma previa, clara e inequívoca sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 36.5 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para demostrar la comisión de actos que afecten a la integridad de personas, bienes o instalaciones, se podrán mantener más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que existen[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 30.7 s

> Puedes dejar de recibir publicidad mediante el uso de sistemas de exclusión publicitaria, los cuales permiten el tratamiento de tus datos para evitar que se te envíen comunicaciones comerciales si has manifestado tu negativa u oposición a recibirlas[LOPDGDD-art-23 §1]. Estos sistemas pueden ser generales o sectoriales, y pueden incluir servicios de preferencia para limitar la recepción de mensajes de empresas específicas[LOPDGDD-art-23 §2].
> 
> Si manifiestas a una empresa tu deseo de no recibir comunicaciones comerciales, esta tiene la obligación de informarte sobre los sistemas de exclusión existentes, pudiendo remitirte a la información que la autoridad de control publica en su sede electrónica[LOPDGDD-art-23 §5][LOPDGDD-art-23 §4].
> 
> Por tu parte, tienes el derecho de oponerte en cualquier momento al tratamiento de tus datos para fines de mercadotecnia directa, incluida la elaboración de perfiles relacionados con dicha publicidad[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho de oposición, el responsable del tratamiento debe dejar de tratar tus datos para esos fines[RGPD-art-21 §3].
> 
> Las empresas que quieran realizar comunicaciones de mercadotecnia directa deben consultar previamente estos sistemas de exclusión y dejar de tratar los datos de quienes hayan manifestado su oposición[LOPDGDD-art-23 §6]. No obstante, no es necesario realizar esta consulta si ya has dado tu consentimiento para recibir la comunicación[LOPDGDD-art-23 §7].
> 
> La LOPDGDD concreta y desarrolla el derecho de oposición del RGPD al establecer mecanismos específicos de sistemas de exclusión publicitaria gestionados por asociaciones u organismos, obligando a las entidades responsables de estos sistemas a comunicar su creación y detalles a la autoridad de control[LOPDGDD-art-23 §2][LOPDGDD-art-23 §3].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 23.4 s

> Los tratamientos de datos personales que sean necesarios para garantizar la protección de las personas que informen sobre infracciones normativas son lícitos[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo establecido en el Reglamento (UE) 2016/679 (RGPD), en la propia Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD), y en la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 59.5 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, la normativa establece que las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 27.8 s

> Tienes derecho a que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva, o cuando haya dejado de serlo por el paso del tiempo[LOPDGDD-art-93 §1]. Para decidir esto, se debe tener en cuenta el propósito por el que se recogieron los datos, el tiempo transcurrido y el interés público de la información[LOPDGDD-art-93 §1].
> 
> También puedes solicitar la eliminación si las circunstancias personales que alegues demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces por parte del servicio de búsqueda[LOPDGDD-art-93 §2].
> 
> Es importante saber que este derecho existe incluso si la conservación de la información en el sitio web original es legal y no se ha borrado de allí[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por su parte, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la conservación de tus datos infringe la normativa[RGPD-cons-65 §1]. Esto incluye el derecho a que se supriman tus datos si ya no son necesarios para los fines originales, si retiras el consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. El Reglamento destaca especialmente que este derecho es relevante cuando el consentimiento se dio siendo menor de edad y se quiere suprimir después, incluso si ya no eres niño[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede seguir siendo legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, misiones de interés público, salud pública, fines de archivo, investigación científica o defensa de reclamaciones[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 19.2 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se deben destruir los datos si existe una obligación legal para su conservación; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otro lado, el encargado del tratamiento tiene la posibilidad de conservar los datos, siempre que estén debidamente bloqueados, mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
