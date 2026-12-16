# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `fallback`. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 32 / 0 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 313 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 3 |
| · “not enough” | 0% |
| · answered without it (may mislead) | 1 |
| Agent used / found a rule | 3 / 3 |
| Total time, median / max | 29.0 s / 60.5 s |
| Context check, median | 10.6 s |
| Agent, median | 11.5 s |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 33.2 s

> Un dato personal es cualquier información sobre una persona física que pueda ser identificada o identificada de forma directa o indirecta[RGPD-art-4 §2]. Para saber si una persona es identificable, se deben tener en cuenta todos los medios que razonablemente pueda usar el responsable del tratamiento o cualquier otra persona para identificarla, como por ejemplo el uso de identificadores, nombres, datos de localización, identificadores en línea o elementos propios de la identidad física, fisiológica, genética, psíquica, económica, cultural o social[RGPD-art-4 §2][RGPD-cons-26 §1].
> 
> Para determinar si existe una probabilidad razonable de que se utilicen medios para identificar a una persona, se deben considerar factores objetivos como el coste y el tiempo necesarios para la identificación, teniendo en cuenta la tecnología disponible en el momento y los avances tecnológicos[RGPD-cons-26 §1].
> 
> Por el contrario, los principios de protección de datos no se aplican a la información anónima, es decir, aquella que no guarda relación con una persona identificada o identificable, o que ha sido convertida en anónima de forma que el interesado deje de ser identificable[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 23.1 s

> Cualquier empresa que trate datos debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas físicas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1]. Además, los datos deben recogerse con fines específicos, explícitos y legítimos, y no pueden usarse después para fines incompatibles con los originales[RGPD-art-5 §3].
> 
> Es obligatorio aplicar la minimización de datos, lo que significa que la información debe ser adecuada, pertinente y limitada estrictamente a lo necesario para los fines previstos[RGPD-art-5 §4]. Asimismo, la empresa debe garantizar la exactitud de los datos, adoptando medidas para rectificar o suprimir sin demora cualquier información inexacta[RGPD-art-5 §5].
> 
> En cuanto a la conservación, los datos deben mantenerse por un periodo no superior al necesario para los fines del tratamiento[RGPD-art-5 §6]. Para asegurar esto, el responsable debe establecer plazos de supresión o revisiones periódicas[RGPD-cons-39 §1]. También debe garantizar la integridad y confidencialidad de los datos mediante medidas técnicas y organizativas que protejan contra el acceso no autorizado, la pérdida o el daño accidental[RGPD-art-5 §7].
> 
> Finalmente, la empresa debe cumplir con el principio de responsabilidad proactiva, lo que significa que es responsable de cumplir con todos estos principios y debe ser capaz de demostrarlo[RGPD-art-5 §8]. Para lograrlo, debe adoptar políticas internas y medidas de protección desde el diseño y por defecto, como reducir el tratamiento de datos al mínimo o aplicar seudonimización[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: yes · 48.7 s

Initial answer discarded: it only cited recitals.

Agent:
- `buscar` consulta: bases de legitimación tratamiento datos → RGPD-cons-40, LOPDGDD-art-8, RGPD-art-6, RGPD-cons-47, LOPDGDD-art-19, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → RGPD-art-6, LOPDGDD-art-8
- `terminar` articulos: ['RGPD-art-6', 'LOPDGDD-art-8'], regla: RGPD-art-6.1 → regla: RGPD-art-6.1

> El tratamiento de datos personales es legal sin necesidad de consentimiento cuando se cumpla alguna de las condiciones establecidas en el Reglamento General de Protección de Datos. Estas incluyen que el tratamiento sea necesario para ejecutar un contrato o medidas precontractuales[RGPD-art-6 §3], para cumplir con una obligación legal que afecte al responsable[RGPD-art-6 §4], para proteger intereses vitales de la persona o de terceros[RGPD-art-6 §5], para cumplir una misión de interés público o ejercer poderes públicos[RGPD-art-6 §6] o para satisfacer intereses legítimos, siempre que estos no vulneren los derechos y libertades del interesado[RGPD-art-6 §7].
> 
> En el caso de las obligaciones legales, el RGPD exige que el tratamiento sea necesario para cumplir una obligación legal aplicable al responsable[RGPD-art-6 §4]. La LOPDGDD concreta esto indicando que el tratamiento solo es fundado cuando lo prevea una norma de Derecho de la Unión o una norma con rango de ley, la cual puede especificar las condiciones generales, los tipos de datos y las cesiones de datos permitidas, pudiendo incluso imponer medidas de seguridad adicionales[LOPDGDD-art-8 §1].
> 
> Para el tratamiento basado en misiones de interés público o poderes públicos, el RGPD establece que debe ser necesario para el cumplimiento de dicha misión[RGPD-art-6 §6]. La LOPDGDD adapta esta norma especificando que dicho tratamiento solo será fundado cuando derive de una competencia otorgada por una norma con rango de ley[LOPDGDD-art-8 §2].
> 
> Finalmente, el RGPD aclara que la base legal para estas situaciones de obligación legal o interés público debe provenir del Derecho de la Unión o del Derecho de los Estados miembros[RGPD-art-6 §11][RGPD-art-6 §12].

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 22.6 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario se eche atrás no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, la ley exige que retirar el consentimiento sea tan fácil como darlo[RGPD-art-7 §3].
> 
> También existe el derecho a que los datos se supriman y dejen de tratarse si el usuario retira su consentimiento o se opone al tratamiento[RGPD-cons-65 §1]. Este derecho es especialmente relevante si el usuario dio su consentimiento siendo menor de edad y no era consciente de los riesgos, pudiendo ejercer este derecho incluso cuando ya no sea menor[RGPD-cons-65 §1].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: yes · 54.2 s

Agent:
- `buscar` consulta: categorías especiales de datos salud → RGPD-cons-53, RGPD-cons-54, RGPD-art-9, RGPD-cons-52, LOPDGDD-da-17, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-9', 'LOPDGDD-da-17'] → RGPD-art-9, LOPDGDD-da-17
- `terminar` articulos: ['RGPD-art-9', 'LOPDGDD-da-17'], regla: RGPD-art-9.1, RGPD-art-9.2, LOPDGDD-da-17.1 → regla: RGPD-art-9.1, RGPD-art-9.2, LOPDGDD-da-17.1

> Por regla general, está prohibido el tratamiento de datos relativos a la salud de una persona física[RGPD-art-9 §1]. Sin embargo, esta prohibición no se aplica si el tratamiento es necesario por razones de interés público en el ámbito de la salud pública, para fines de medicina preventiva o laboral, diagnóstico médico, o para la gestión de sistemas de asistencia sanitaria[RGPD-art-9 §11][RGPD-art-9 §10].
> 
> También es posible guardar estos datos si el tratamiento es necesario para fines de investigación científica o histórica, siempre que se cumplan las condiciones de proporcionalidad y protección de derechos fundamentales que establece la normativa[RGPD-art-9 §12].
> 
> En el caso específico de la investigación en salud, la ley española permite el uso de datos seudonimizados para investigación[LOPDGDD-da-17 §18]. Para que esto sea legal, se debe garantizar una separación técnica y funcional entre el equipo investigador y quienes gestionan la información que permite la reidentificación [LOPDGDD-da-17.19.1.º], y el equipo de investigación debe firmar un compromiso de confidencialidad [LOPDGDD-da-17.19.2.1.º].
> 
> Si la aplicación se utiliza para investigación en salud, el responsable debe publicar la información sobre el tratamiento en su página web y notificar a los usuarios[LOPDGDD-da-17 §15], además de obtener un informe favorable del comité de ética de la investigación[LOPDGDD-da-17 §17].
> 
> Finalmente, el tratamiento de datos de salud está amparado por la legislación española cuando se ajuste a leyes específicas como la General de Sanidad o la de Prevención de Riesgos Laborales[LOPDGDD-da-17 §1][LOPDGDD-da-17 §2][LOPDGDD-da-17 §3].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 35.2 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle información completa en el mismo momento de la recogida[RGPD-art-13 §1]. Esta información incluye la identidad y datos de contacto del responsable del tratamiento y, si existe, del delegado de protección de datos[RGPD-art-13 §2][RGPD-art-13 §3]. También debes indicar los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4], así como los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6].
> 
> Es obligatorio informar sobre el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9], y sobre los derechos del cliente, como el acceso, rectificación, supresión, limitación, oposición y portabilidad[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11]. También debe indicarse el derecho a reclamar ante una autoridad de control[RGPD-art-13 §12] y, si la entrega de datos es obligatoria por contrato o ley, las consecuencias de no facilitarlos[RGPD-art-13 §13].
> 
> Debes informar sobre la existencia de decisiones automatizadas o elaboración de perfiles, detallando la lógica aplicada y las consecuencias previstas[RGPD-art-13 §14]. Si el tratamiento se basa en intereses legítimos, debes especificar cuáles son[RGPD-art-13 §5]. Además, si vas a transferir datos a un tercer país u organización internacional, debes informar sobre la intención de hacerlo y las garantías aplicables[RGPD-art-13 §7].
> 
> Para garantizar un tratamiento leal y transparente, la información debe ser clara y adaptarse al contexto específico[RGPD-cons-60 §1]. Si el tratamiento tiene varios fines, el consentimiento debe ser específico para cada uno de ellos[RGPD-cons-32 §1]. Finalmente, si planeas usar los datos para un fin distinto al original, debes informar sobre ese nuevo objetivo antes de realizarlo[RGPD-art-13 §15].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 35.8 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de información o actuación sobre tus derechos[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede ampliarse otros dos meses en casos necesarios, teniendo en cuenta la complejidad y el número de solicitudes recibidas[RGPD-art-12 §3]. Si la empresa decide prorrogar el plazo, debe informarte de ello en el plazo de un mes desde que recibió tu solicitud, explicando los motivos de la demora[RGPD-art-12 §3].
> 
> Si la empresa no da curso a tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, indicando las razones por las que no actúa y la posibilidad de presentar una reclamación ante una autoridad de control o ejercer acciones judiciales[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 40.2 s

> Puedes solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que fueron recogidos o tratados originalmente[RGPD-art-17 §2]. También tienes derecho a que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5]. Además, tienes derecho a la supresión si los datos se obtuvieron en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7] o si existe una obligación legal que así lo exija[RGPD-art-17 §6].
> 
> En el caso específico de redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado para su publicación[LOPDGDD-art-94 §1]. También puedes pedir que se borren los datos que terceros hayan publicado sobre ti si estos son inadecuados, inexactos, no pertinentes, excesivos o si han perdido vigencia por el paso del tiempo[LOPDGDD-art-94 §2]. Si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos, también deben ser suprimidos[LOPDGDD-art-94 §3].
> 
> Si los datos fueron facilitados por ti o por terceros durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir con los requisitos de evaluación de los datos por terceros[LOPDGDD-art-94 §5]. No obstante, la ley española aclara que este derecho de supresión de datos por terceros no se aplica si los datos fueron facilitados por personas físicas en el ejercicio de actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Es importante saber que existen excepciones. No puedes exigir el borrado si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación, o para la defensa de reclamaciones[RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> Si los datos ya han sido hechos públicos, el responsable del tratamiento debe tomar medidas razonables, según la tecnología disponible, para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces o copias[RGPD-art-17 §8]. Esto se refuerza con el objetivo de asegurar que el derecho al olvido sea efectivo en el entorno en línea[RGPD-cons-66 §1].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 24.4 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, puedes solicitar que esos datos se transmitan directamente a otra empresa cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Sin embargo, este derecho no es absoluto y solo se aplica en ciertas condiciones. Para que puedas llevarte tus datos, el tratamiento de los mismos debe estar basado en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1]. También es necesario que el tratamiento de esos datos se realice por medios automatizados[RGPD-art-20 §3][RGPD-cons-68 §1].
> 
> Es importante que sepas que este derecho no se aplica si los datos se tratan para cumplir una misión de interés público, para el ejercicio de poderes públicos o para cumplir una obligación legal[RGPD-art-20 §5][RGPD-cons-68 §1]. Además, el ejercicio de este derecho no puede afectar negativamente a los derechos y libertades de otras personas[RGPD-art-20 §6][RGPD-cons-68 §1].
> 
> Por último, el hecho de que puedas pedir la portabilidad de tus datos no significa que tengas derecho a que se borren automáticamente los datos que sean necesarios para cumplir con el contrato que tienes vigente con la empresa[RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: yes · cited: yes · 34.8 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento, si está autorizada por el Derecho de la Unión o de los Estados miembros, o si tú has dado tu consentimiento explícito[RGPD-art-22 §2][RGPD-art-22 §3][RGPD-art-22 §4][RGPD-art-22 §5].
> 
> En estos casos permitidos, el responsable del tratamiento debe garantizar que puedes recibir una intervención humana, expresar tu punto de vista e impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir garantías como la información específica y el derecho a recibir una explicación de la decisión tomada[RGPD-cons-71 §1].
> 
> Es importante notar que estas decisiones no pueden basarse en categorías especiales de datos (como salud o religión), a menos que se cumplan condiciones muy específicas y se tomen medidas de protección adecuadas[RGPD-art-22 §7]. Asimismo, el responsable debe usar procedimientos estadísticos adecuados para evitar errores o discriminaciones por motivos de raza, religión u orientación sexual[RGPD-cons-71 §2].
> 
> En cuanto a los sistemas de información crediticia en España, se presume lícito el tratamiento de datos sobre el incumplimiento de obligaciones financieras siempre que se cumplan requisitos como que la deuda sea cierta y exigible, y que el acreedor te haya informado de la posibilidad de inclusión en el sistema[LOPDGDD-art-20 §1][LOPDGDD-art-20 §2][LOPDGDD-art-20 §3][LOPDGDD-art-20 §4]. No obstante, esta presunción no se aplica si la entidad utiliza información adicional para realizar un perfilado del deudor mediante técnicas de calificación crediticia[LOPDGDD-art-20 §12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 19.2 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas para garantizar que se cumplan los principios de protección de datos desde el inicio[RGPD-cons-78 §1]. Esto implica que, al determinar los medios de tratamiento y durante el propio tratamiento, se deben integrar garantías como la seudonimización y la minimización de datos para proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Esta protección debe garantizar que, por defecto, solo se traten los datos que sean estrictamente necesarios para los fines específicos[RGPD-art-25 §2]. Para lograrlo, se deben adoptar medidas que controlen la cantidad de datos recogidos, su extensión, el tiempo que se conservan y quién puede acceder a ellos, asegurando que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Además, se busca que los productores de aplicaciones y servicios tengan en cuenta el derecho a la protección de datos durante el desarrollo de sus productos, asegurando que los responsables y encargados puedan cumplir con sus obligaciones legales[RGPD-cons-78 §1]. El objetivo es que las personas físicas mantengan el control sobre sus propios datos personales[RGPD-cons-7 §1] y que sus derechos y libertades fundamentales sean respetados, independientemente de su nacionalidad o residencia[RGPD-cons-2 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 32.0 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe ser por escrito o en formato electrónico y debe vincularlo legalmente respecto de usted[RGPD-art-28 §3][RGPD-art-28 §18].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas, incluyendo las transferencias a terceros países o internacionales, a menos que la ley le obligue a lo contrario[RGPD-art-28 §4].
> 
> El proveedor debe garantizar que las personas autorizadas para tratar los datos se comprometan a respetar la confidencialidad[RGPD-art-28 §5]. También debe comprometerse a tomar todas las medidas necesarias de seguridad[RGPD-art-28 §6], a respetar las condiciones para contratar a otros encargados[RGPD-art-28 §7] y a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8].
> 
> Asimismo, el proveedor debe ayudarle a cumplir con las obligaciones de seguridad y notificación de brechas[RGPD-art-28 §9], y comprometerse a devolver o suprimir los datos cuando finalice el servicio, a menos que la ley exija su conservación[RGPD-art-28 §10]. El contrato debe incluir la obligación de que el proveedor le proporcione toda la información necesaria para demostrar el cumplimiento de estas obligaciones y para permitirle realizar auditorías o inspecciones[RGPD-art-28 §11].
> 
> Si el proveedor decide contratar a otro subencargador, este debe estar sujeto a las mismas obligaciones de protección de datos que el contrato original, y el proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese tercero[RGPD-art-28 §13]. Finalmente, el proveedor debe informarle inmediatamente si considera que alguna de sus instrucciones infringe el Reglamento o las leyes de protección de datos[RGPD-art-28 §12].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 24.7 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española refuerza esta obligación indicando que el registro debe especificar las actividades según sus finalidades y otras circunstancias que marca el Reglamento[LOPDGDD-art-31 §1][LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio, añadir o quitar información en ese registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de llevar el registro no se aplica a empresas o asociaciones que tengan menos de 250 empleados, a menos que el tratamiento sea habitual, incluya categorías especiales de datos, datos de condenas penales o suponga un riesgo para los derechos de las personas[RGPD-art-30 §5].
> 
> El registro debe estar disponible por escrito o en formato electrónico[RGPD-art-30 §14] y debes ponerlo a disposición de la autoridad de control cuando te lo soliciten[RGPD-art-30 §15]. El objetivo de mantener estos registros es demostrar que cumples con la normativa y permitir que la autoridad supervise tus operaciones[RGPD-cons-82 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 27.0 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, en un plazo máximo de 72 horas después de que el responsable haya tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas físicas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación no se realiza en las 72 horas, se debe indicar el motivo del retraso[RGPD-art-33 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible para que la persona pueda tomar medidas de protección, incluyendo la descripción de la violación y recomendaciones para mitigar efectos negativos[RGPD-cons-86 §1].
> 
> El responsable debe documentar cualquier violación de la seguridad, incluyendo los hechos, efectos y medidas correctivas adoptadas[RGPD-art-33 §9]. Asimismo, se debe verificar que se han aplicado las protecciones tecnológicas y medidas organizativas adecuadas para detectar la violación e informar rápidamente[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 23.4 s

> Sí, es obligatorio avisar a las personas afectadas cuando sea probable que la violación de la seguridad de los datos personales suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe hacerse sin dilación indebida[RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, explicando qué ocurrió, cuáles son las posibles consecuencias y qué medidas se han tomado para solucionar el problema o mitigar los efectos negativos[RGPD-art-34 §2]. También debe incluir el nombre y los datos de contacto del delegado de protección de datos o de otro punto de contacto para obtener más información[RGPD-art-34 §2].
> 
> No será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de seguridad adecuadas como el cifrado que hacen que los datos sean ininteligibles para terceros[RGPD-art-34 §4], si se tomaron medidas posteriores que garantizan que el riesgo ya no se vaya a producir[RGPD-art-34 §5], o si el aviso supusiera un esfuerzo desproporcionado, en cuyo caso se deberá optar por una comunicación pública o medida similar[RGPD-art-34 §6].
> 
> Además, el responsable debe permitir que la persona afectada tome las precauciones necesarias[RGPD-cons-86 §1]. La comunicación debe realizarse lo antes posible y en coordinación con la autoridad de control[RGPD-cons-86 §1]. Es importante verificar que la notificación se haga sin demora, teniendo en cuenta la gravedad de la violación y sus efectos para el interesado[RGPD-cons-87 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: yes · cited: yes · 27.1 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, suponga un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la necesidad y proporcionalidad del tratamiento, los riesgos para los interesados y las medidas previstas para afrontar dichos riesgos, incluyendo garantías y mecanismos de seguridad[RGPD-art-35 §12][RGPD-art-35 §13][RGPD-art-35 §14]. Además, se debe valorar la particular gravedad y probabilidad del riesgo considerando el contexto y los fines del tratamiento[RGPD-cons-90 §1].
> 
> Si el tratamiento utiliza nuevas tecnologías, el responsable debe realizar esta evaluación antes de empezar[RGPD-art-35 §1]. En este proceso, el responsable debe solicitar el asesoramiento del delegado de protección de datos si este ha sido nombrado[RGPD-art-35 §2]. También es importante tener en cuenta los códigos de conducta aprobados al evaluar las repercusiones del tratamiento[RGPD-art-35 §15].
> 
> Finalmente, si la evaluación muestra que el tratamiento entraña un alto riesgo que no puede mitigarse con medidas adecuadas de tecnología y costes disponibles, es obligatorio consultar a la autoridad de control antes de iniciar la actividad[RGPD-cons-84 §1][RGPD-cons-94 §1].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 41.2 s

> Las empresas y organizaciones que están obligadas a designar un delegado de protección de datos (DPO) son aquellas que cumplen con los supuestos previstos en el artículo 37.1 del Reglamento (UE) 2016/679[LOPDGDD-art-34 §1][RGPD-art-37 §1]. Estos supuestos incluyen a las autoridades u organismos públicos (excepto los tribunales en funciones judiciales), así como a quienes realicen actividades principales de tratamiento que requieran una observación habitual y sistemática de interesados a gran escala, o que impliquen el tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §2][RGPD-art-37 §3][RGPD-art-37 §4].
> 
> Además, la ley española establece que la designación es obligatoria en todos los casos en que se trate de las siguientes entidades: colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], centros docentes de todos los niveles y universidades públicas y privadas[LOPDGDD-art-34 §3], entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten datos a gran escala[LOPDGDD-art-34 §4], prestadores de servicios de la sociedad de la información que elaboren perfiles de usuarios a gran escala[LOPDGDD-art-34 §5], entidades de crédito[LOPDGDD-art-34 §6], establecimientos financieros de crédito[LOPDGDD-art-34 §7], entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], empresas de servicios de inversión[LOPDGDD-art-34 §9], distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], entidades responsables de ficheros comunes de solvencia o prevención de fraude[LOPDGDD-art-34 §11], entidades de publicidad y prospección comercial que realicen perfiles o tratamientos basados en preferencias[LOPDGDD-art-34 §12], centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], operadores de juegos por canales electrónicos[LOPDGDD-art-34 §16], empresas de seguridad privada[LOPDGDD-art-34 §17] y federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].
> 
> Es importante notar que, mientras el Reglamento General de Protección de Datos (RGPD) establece los criterios generales de obligatoriedad basados en la naturaleza y escala del tratamiento, la Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD) amplía esta obligación incluyendo específicamente a los sectores mencionados anteriormente, como el educativo, el financiero, el de energía o el de seguridad privada.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: yes · 33.0 s

Agent:
- `buscar` consulta: transferencia internacional de datos terceros países → RGPD-cons-101, LOPDGDD-da-13, RGPD-cons-102, RGPD-art-45, RGPD-cons-115, LOPDGDD-art-40
- `leer` ids: ['RGPD-art-45', 'LOPDGDD-art-40'] → RGPD-art-45, LOPDGDD-art-40
- `terminar` articulos: ['RGPD-art-45', 'LOPDGDD-art-40'], regla: RGPD-art-45.1 → regla: RGPD-art-45.1

> Puedes realizar una transferencia de datos personales a un tercer país, como Estados Unidos, siempre que la Comisión haya decidido que dicho país garantiza un nivel de protección adecuado[RGPD-art-45 §1]. En este caso, no necesitarías solicitar ninguna autorización específica para realizar la transferencia[RGPD-art-45 §1].
> 
> Para determinar si un país ofrece ese nivel de protección, la Comisión evalúa factores como el Estado de Derecho, el respeto a los derechos humanos, la legislación vigente sobre seguridad y protección de datos, y la existencia de autoridades de control independientes con poderes de ejecución[RGPD-art-45 §3][RGPD-art-45 §4][RGPD-art-45 §5].
> 
> La Comisión publica una lista oficial de los países, territorios o sectores que cumplen con estos requisitos en el Diario Oficial de la Unión Europea y en su página web[RGPD-art-45 §12]. Además, la Comisión supervisa continuamente esta situación y puede retirar la decisión de adecuación si el país deja de cumplir con los estándares exigidos[RGPD-art-45 §7][RGPD-art-45 §8].
> 
> Por otro lado, la normativa española establece que estas transferencias deben cumplir con el Reglamento (UE) 2016/679 (RGPD), la Ley Orgánica de Protección de Datos y Garantías de los Derechos Digitales (LOPDGDD), y las normas de desarrollo y circulares de las autoridades de protección de datos[LOPDGDD-art-40 §1]. Es fundamental que, independientemente de la transferencia, el tratamiento de esos datos cumpla siempre con los principios de protección de datos establecidos en dichas normas[LOPDGDD-art-40 §2].
> 
> Los apartados proporcionados no indican si Estados Unidos está actualmente en esa lista de países con nivel de protección adecuado, por lo que deberías consultar la lista oficial mencionada en el[RGPD-art-45 §12].

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 53.2 s

> Las multas administrativas por infracciones de protección de datos se determinan en función de las circunstancias de cada caso individual[RGPD-art-83 §2]. Para decidir la cuantía, la autoridad de control debe tener en cuenta factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para paliar los daños, el grado de responsabilidad del responsable o encargado, las infracciones anteriores, el grado de cooperación con la autoridad, las categorías de datos afectados, la forma en que la autoridad tuvo conocimiento de la infracción, el cumplimiento de medidas previas, la adhesión a códigos de conducta o certificaciones, y cualquier otro factor agravante o atenuante como los beneficios financieros obtenidos[RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> Para ciertas infracciones, la multa puede ser de hasta 10.000.000 de euros o, en el caso de empresas, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §15]. Estas incluyen las obligaciones del responsable y encargado, las de los organismos de certificación y las de la autoridad de control[RGPD-art-83 §16][RGPD-art-83 §17][RGPD-art-83 §18].
> 
> Otras infracciones se sancionarán con multas de hasta 20.000.000 de euros o, para empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, optándose por la mayor cuantía[RGPD-art-83 §19]. Esto incluye los principios básicos de tratamiento, los derechos de los interesados, las transferencias internacionales de datos, cualquier obligación del Derecho de los Estados miembros y el incumplimiento de resoluciones de la autoridad de control[RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §23][RGPD-art-83 §24]. El incumplimiento de las resoluciones de la autoridad de control también se sanciona bajo este mismo límite de 20 millones de euros o el 4 % del volumen de negocio[RGPD-art-83 §25].
> 
> La ley española (LOPDGDD) establece que estas sanciones se aplicarán siguiendo los criterios de graduación del Reglamento[LOPDGDD-art-76 §1]. Además, la normativa española añade criterios específicos para la graduación de la multa, como el carácter continuado de la infracción, la vinculación de la actividad del infractor con el tratamiento de datos, los beneficios obtenidos por la infracción, la posibilidad de que la conducta del afectado indujera a la infracción, la existencia de procesos de fusión posteriores, la afectación a menores, la falta de delegado de protección de datos (cuando no sea obligatorio) y el uso voluntario de mecanismos de resolución alternativa de conflictos[LOPDGDD-art-76 §2][LOPDGDD-art-76 §3][LOPDGDD-art-76 §4][LOPDGDD-art-76 §5][LOPDGDD-art-76 §6][LOPDGDD-art-76 §7][LOPDGDD-art-76 §8][LOPDGDD-art-76 §9][LOPDGDD-art-76 §10].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 25.0 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales derivados de la infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, si la empresa demuestra que no es responsable del hecho que causó el daño, quedará exenta de responsabilidad.[RGPD-art-82 §3]
> 
> En situaciones donde participen varios responsables o encargados en la misma operación, cada uno de ellos será considerado responsable de la totalidad de los daños para asegurar que tú puedas recibir una indemnización efectiva.[RGPD-art-82 §4] Si uno de ellos paga la indemnización completa, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5]
> 
> Para ejercer este derecho, las acciones judiciales deben presentarse ante los tribunales competentes según la ley del Estado miembro que se indica en el artículo 79, apartado 2.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 20.0 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos en servicios de la sociedad de la información (como las redes sociales) sin necesidad de autorización de sus padres cuando tenga 14 años o más[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la regla general del Reglamento General de Protección de Datos (RGPD), que establece inicialmente una edad de 16 años para que el consentimiento sea válido sin intervención de los padres[RGPD-art-8 §1]. No obstante, el RGPD permite que cada país fije una edad menor, siempre que no sea inferior a los 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, la ley española ha optado por fijar el límite en los 14 años[LOPDGDD-art-7 §1]. Si el menor tiene menos de esa edad, el tratamiento de sus datos solo será legal si el consentimiento lo otorga el titular de la patria potestad o tutela[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 22.9 s

> Tu empleador puede acceder a los contenidos derivados del uso de los medios digitales que te ha facilitado, pero solo con dos objetivos específicos: controlar el cumplimiento de tus obligaciones laborales o estatutarias y garantizar la integridad de los dispositivos[LOPDGDD-art-87 §2].
> 
> Sin embargo, para que este acceso sea legal, la empresa debe establecer criterios de uso de los dispositivos que respeten tu intimidad y se ajusten a los estándares mínimos de protección y a los derechos constitucionales[LOPDGDD-art-87 §3]. Además, es obligatorio que se te informe sobre estos criterios de utilización[LOPDGDD-art-87 §5].
> 
> Si la empresa permite que uses el dispositivo para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo determinar en qué períodos puedes usar el dispositivo para fines personales[LOPDGDD-art-87 §4].
> 
> La normativa española garantiza específicamente tu derecho a la protección de la intimidad en el uso de los dispositivos digitales que te proporciona el empleador[LOPDGDD-art-87 §1] y establece tu derecho a la desconexión digital para proteger tu tiempo de descanso y tu intimidad personal y familiar[LOPDGDD-art-88 §1].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 28.2 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan ciertas condiciones. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el artículo 20.3 del Estatuto de los Trabajadores y en la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites inherentes[LOPDGDD-art-89 §1].
> 
> Para que esta vigilancia sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma expresa, clara y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el tratamiento de imágenes por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la LOPDGDD[LOPDGDD-art-22 §12].
> 
> La ley también permite el tratamiento de imágenes mediante cámaras con la finalidad de preservar la seguridad de las personas, bienes e instalaciones[LOPDGDD-art-22 §1]. No obstante, si se trata de captar imágenes de la vía pública, esto solo puede hacerse en la medida en que resulte imprescindible para dicha finalidad[LOPDGDD-art-22 §2], salvo que sea necesario para garantizar la seguridad de bienes o infraestructuras estratégicas, sin que en ningún caso se puedan captar imágenes del interior de un domicilio privado[LOPDGDD-art-22 §3].
> 
> Es importante destacar que los trabajadores tienen derecho a la intimidad frente al uso de dispositivos de videovigilancia[LOPDGDD-df-13 §3]. Por ello, está estrictamente prohibida la instalación de sistemas de videovigilancia en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 29.8 s

> No, no pueden obligarte a contestar mensajes de trabajo fuera de tu horario laboral. Los trabajadores y empleados públicos tienen derecho a la desconexión digital para asegurar que se respete su tiempo de descanso, permisos, vacaciones y su intimidad personal y familiar fuera del tiempo de trabajo legal o convencional[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá de la naturaleza de tu relación laboral y se buscará favorecer la conciliación entre la vida laboral y personal[LOPDGDD-art-88 §2]. Para garantizar esto, el empleador debe crear una política interna que defina cómo se aplica la desconexión y ofrecer formación sobre el uso razonable de las herramientas tecnológicas para evitar la fatiga informática[LOPDGDD-art-88 §3]. Esta protección se mantiene incluso si trabajas a distancia o si usas herramientas de trabajo en tu domicilio[LOPDGDD-art-88 §3].
> 
> En cuanto a la normativa general, el RGPD permite que los Estados miembros establezcan normas más específicas para proteger los derechos de los trabajadores en el ámbito laboral, como la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los derechos fundamentales de los trabajadores[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 33.6 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, así como su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, los herederos solo podrían acceder a los datos de carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si el fallecido había designado específicamente a personas o instituciones para estas tareas, estas podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de menores fallecidos, estas facultades pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5]. Si se trata de personas con discapacidad, también pueden ejercer estas facultades quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades estén incluidas en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Respecto a los contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas legitimadas (familiares, de hecho o herederos) pueden solicitar el acceso y dar instrucciones sobre el uso, destino o supresión de dichos contenidos[LOPDGDD-art-96 §2]. Al igual que en el caso general, esto no será posible si el fallecido lo prohibió expresamente o por ley[LOPDGDD-art-96 §3].
> 
> Las personas legitimadas pueden decidir sobre el mantenimiento o la eliminación de los perfiles de personas fallecidas en redes sociales o servicios equivalentes, a menos que el fallecido hubiera dado instrucciones específicas sobre esta cuestión[LOPDGDD-art-96 §7]. En ese caso, el responsable del servicio debe proceder a la eliminación sin demora[LOPDGDD-art-96 §8].
> 
> El albacea testamentario y la persona o institución designada por el fallecido también tienen derecho a solicitar el acceso a los contenidos para cumplir con las instrucciones recibidas[LOPDGDD-art-96 §4].
> 
> Si el fallecido vivía en una comunidad autónoma con derecho civil, foral o especial propio, lo establecido en este artículo se regirá por lo dispuesto por dicha comunidad[LOPDGDD-art-96 §10].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 21.0 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este establezca[LOPDGDD-art-90 §1].
> 
> Para que esto sea válido, la empresa tiene la obligación de informarte de forma previa, clara e inequívoca sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 37.7 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para demostrar la comisión de actos que afecten a la integridad de personas, bienes o instalaciones, se podrán mantener más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que la grabación existe[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 30.1 s

> Puedes dejar de recibir publicidad mediante el uso de sistemas de exclusión publicitaria, los cuales permiten el tratamiento de tus datos para evitar que se te envíen comunicaciones comerciales si has manifestado tu negativa u oposición a recibirlas[LOPDGDD-art-23 §1]. Estos sistemas pueden ser generales o sectoriales, y pueden incluir servicios de preferencia para limitar la recepción de mensajes de empresas específicas[LOPDGDD-art-23 §2].
> 
> Tienes derecho a oponerte en cualquier momento al tratamiento de tus datos para fines de mercadotecnia directa, lo que incluye la elaboración de perfiles relacionados con dicha publicidad[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho de oposición, el responsable del tratamiento debe dejar de tratar tus datos para esos fines[RGPD-art-21 §3].
> 
> Si decides manifestar tu voluntad de no recibir publicidad a una empresa, esta tiene la obligación de informarte sobre los sistemas de exclusión existentes, pudiendo remitirte a la información que la autoridad de control publica en su sede electrónica[LOPDGDD-art-23 §5][LOPDGDD-art-23 §4]. Por su parte, las empresas que quieran realizar mercadotecnia directa deben consultar estos sistemas de exclusión antes de actuar, aunque no es necesario hacerlo si tú ya les has dado tu consentimiento para recibir la comunicación[LOPDGDD-art-23 §6][LOPDGDD-art-23 §7].
> 
> Además, si los datos que se usan para enviarte publicidad ya no son necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento, tienes derecho a que se supriman y dejen de tratarse[RGPD-cons-65 §1].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 24.1 s

> Los tratamientos de datos personales que sean necesarios para proteger a las personas que informen sobre infracciones normativas son legales[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo que establece el Reglamento (UE) 2016/679 (RGPD), a lo que indica esta ley orgánica (LOPDGDD) y a la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 60.5 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, la normativa establece que aquellas por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 25.6 s

> Puedes solicitar que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. También puedes pedir la supresión si tus circunstancias personales demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces[LOPDGDD-art-93 §2].
> 
> Este derecho se aplica incluso si la información sigue siendo legalmente válida en el sitio web original donde está publicada[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la conservación de tus datos infringe la normativa[RGPD-cons-65 §1]. Esto incluye el derecho a que se supriman tus datos si ya no son necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. El Reglamento destaca especialmente este derecho cuando el consentimiento se dio siendo menor de edad y el interesado desea suprimir los datos más tarde, incluso si ya no es un niño[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede ser lícita si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público o fines de investigación y archivo[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 23.4 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se podrán destruir los datos si existe una obligación legal para su conservación; en ese caso, deben devolverse al responsable, quien se encargará de guardarlos mientras dure dicha obligación[LOPDGDD-art-33 §5]. Por su parte, el encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
> 
> Respecto a la supresión de datos, el Reglamento establece que los interesados tienen derecho a que se supriman sus datos si ya no son necesarios para los fines originales, si retiran el consentimiento o si se oponen al tratamiento[RGPD-cons-65 §1]. Sin embargo, la retención de los datos sigue siendo lícita si es necesaria para cumplir con una obligación legal, para el ejercicio de la libertad de expresión e información, para misiones de interés público o para fines de archivo en interés público, investigación científica o estadística[RGPD-cons-65 §1].
> 
> Para los tratamientos con fines de archivo en interés público, investigación científica o histórica, el Reglamento permite que los Estados miembros establezcan garantías específicas y excepciones sobre los derechos de supresión y al olvido, siempre que se apliquen medidas para minimizar el tratamiento de datos y se respeten los principios de proporcionalidad y necesidad[RGPD-cons-156 §1].
