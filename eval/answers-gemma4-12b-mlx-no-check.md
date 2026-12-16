# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check off · no agent. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Refused by the model | 0 |
| Answered / “not enough” | 32 / 0 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 314 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 0% |
| · answered without it (may mislead) | 4 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 16.4 s / 33.5 s |
| Context check, median | — |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 19.6 s

> Un dato personal es cualquier información sobre una persona física identificada o identificable[RGPD-art-4 §2]. Se considera identificable a cualquier persona cuya identidad pueda determinarse, ya sea de forma directa o indirecta, mediante un identificador como su nombre, un número de identificación, datos de localización, un identificador en línea o elementos propios de su identidad física, fisiológica, genética, psíquica, económica, cultural o social[RGPD-art-4 §2].
> 
> Los principios de protección de datos se aplican a esta información, incluyendo los datos seudonimizados, ya que estos pueden atribuirse a una persona física mediante el uso de información adicional[RGPD-cons-26 §1]. Por el contrario, el Reglamento no se aplica a la información anónima, es decir, aquella que no guarda relación con una persona identificada o identificable, o que ha sido convertida en anónima de modo que el interesado deje de serlo[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 16.1 s

> Cualquier empresa que trate datos personales debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1]. Además, la empresa debe respetar el principio de limitación de la finalidad, asegurándose de que los datos se recojan para fines específicos, explícitos y legítimos, y que no se utilicen después para fines incompatibles[RGPD-art-5 §3][RGPD-cons-39 §1].
> 
> Es obligatorio aplicar el principio de minimización de datos, por el cual la información debe ser adecuada, pertinente y limitada estrictamente a lo necesario para los fines previstos[RGPD-art-5 §4][RGPD-cons-39 §1]. Asimismo, la empresa debe garantizar la exactitud de los datos, adoptando medidas para que los datos inexactos se rectifiquen o supriman sin demora[RGPD-art-5 §5][RGPD-cons-39 §1].
> 
> En cuanto a la conservación, la empresa debe respetar la limitación del plazo de conservación, manteniendo los datos solo durante el tiempo necesario para los fines del tratamiento y estableciendo plazos de supresión o revisión periódica[RGPD-art-5 §6][RGPD-cons-39 §1]. También debe garantizar la integridad y confidencialidad de los datos mediante medidas técnicas y organizativas que protejan la información contra accesos no autorizados, pérdidas o daños accidentales[RGPD-art-5 §7][RGPD-cons-39 §1].
> 
> Finalmente, la empresa debe cumplir con el principio de responsabilidad proactiva, lo que significa que es responsable de cumplir con todos estos principios y debe ser capaz de demostrarlo[RGPD-art-5 §8]. Para lograrlo, debe aplicar medidas de protección desde el diseño y por defecto, como reducir el tratamiento de datos al mínimo o seudonimizar la información lo antes posible[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · 15.6 s

> El tratamiento de datos puede ser legal sin consentimiento cuando sea necesario para proteger un interés vital para la vida del interesado o de otra persona física, siempre que no pueda basarse en otra base jurídica[RGPD-cons-46 §1]. Esto incluye situaciones de emergencia humanitaria, como el control de epidemias o catástrofes naturales[RGPD-cons-46 §1].
> 
> También es legal tratar datos cuando el tratamiento sea necesario para cumplir una misión de interés público, ejercer poderes públicos o por motivos de intereses legítimos del responsable o de un tercero[RGPD-cons-69 §1]. En estos casos, el responsable debe demostrar que sus intereses legítimos imperiosos prevalecen sobre los derechos del interesado, quien mantiene el derecho a oponerse[RGPD-cons-69 §1].
> 
> Existe una excepción para tratar categorías especiales de datos cuando lo establezca el Derecho de la Unión o de los Estados miembros y se den garantías adecuadas[RGPD-cons-52 §1]. Esto ocurre específicamente por motivos de interés público en ámbitos como la legislación laboral, protección social, seguridad, salud pública, prevención de enfermedades transmisibles o para fines de investigación científica, histórica o estadística[RGPD-cons-52 §1]. También se permite excepcionalmente para la formulación, ejercicio o defensa de reclamaciones judiciales o administrativas[RGPD-cons-52 §1].
> 
> Finalmente, el tratamiento ulterior de datos es legal si es compatible con los fines de la recogida inicial[RGPD-cons-50 §1]. Para determinar esta compatibilidad, se deben considerar factores como la relación entre los fines, el contexto de recogida, las expectativas del interesado y las garantías existentes[RGPD-cons-50 §1]. Además, el responsable está facultado para el tratamiento ulterior si el tratamiento original se basó en el consentimiento o en una medida necesaria y proporcionada para salvaguardar objetivos de interés público general[RGPD-cons-50 §2]. La comunicación de datos sobre actos delictivos o amenazas a la seguridad pública se considera un interés legítimo del responsable, a menos que el tratamiento no sea compatible con una obligación de secreto legal o profesional[RGPD-cons-50 §2].

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 11.6 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario se eche atrás no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, la ley exige que retirar el consentimiento sea tan fácil como darlo[RGPD-art-7 §3].
> 
> Antes de que el usuario dé su consentimiento, el responsable del tratamiento tiene la obligación de informarle de que tiene este derecho a retirarlo[RGPD-art-7 §3].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · 25.6 s

> Sí, una aplicación puede guardar datos de salud de sus usuarios, pero debe hacerlo bajo condiciones muy estrictas. El Reglamento General de Protección de Datos (RGPD) define los datos de salud como categorías especiales que requieren una protección reforzada[RGPD-cons-53 §1]. Estos datos incluyen cualquier información sobre el estado físico o mental del usuario, pasado, presente o futuro, así como identificadores únicos para fines sanitarios, resultados de exámenes, historial médico o cualquier dato derivado de muestras biológicas[RGPD-cons-35 §1].
> 
> El tratamiento de estos datos solo está permitido cuando sea necesario para lograr fines que beneficien a las personas y a la sociedad, como la gestión de servicios sanitarios, la investigación científica o la salud pública[RGPD-cons-53 §1]. Por ejemplo, el RGPD permite excepciones para el tratamiento de datos en el ámbito de la protección social, la prevención de enfermedades transmisibles o la seguridad sanitaria, siempre que se garanticen medidas adecuadas para proteger los derechos de los usuarios[RGPD-cons-52 §1].
> 
> En el ámbito de la salud pública, el tratamiento de estos datos puede realizarse sin el consentimiento del interesado por razones de interés público, siempre que se apliquen medidas específicas de protección[RGPD-cons-54 §1]. No obstante, el RGPD prohíbe estrictamente que estos datos se utilicen para fines ajenos a la salud, como por ejemplo para fines de empresas, compañías de seguros o entidades bancarias[RGPD-cons-54 §1].
> 
> La normativa española (LOPDGDD) complementa y especifica que los tratamientos de datos de salud y genéticos están amparados por el RGPD cuando se ajusten a leyes específicas, como la Ley General de Sanidad o la Ley de Prevención de Riesgos Laborales[LOPDGDD-da-17 §1][LOPDGDD-da-17 §2][LOPDGDD-da-17 §3]. Además, la LOPDGDD establece reglas claras para la investigación en salud, permitiendo el uso de datos seudonimizados y exigiendo medidas de seguridad como la separación técnica entre el equipo investigador y quienes gestionan la identificación de los datos[LOPDGDD-da-17 §18][LOPDGDD-da-17 §19][LOPDGDD-da-17 §20].
> 
> Finalmente, los usuarios tienen derecho a acceder a sus datos de salud, como diagnósticos o resultados de exámenes, y la aplicación debe permitirles conocer los fines del tratamiento, el plazo de conservación y los destinatarios de la información[RGPD-cons-63 §1]. Si la aplicación gestiona una gran cantidad de información, debe permitir que el usuario especifique qué datos desea consultar antes de facilitar la información[RGPD-cons-63 §1].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 21.1 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle en ese mismo momento información detallada sobre quién es el responsable del tratamiento y cómo contactar con él o con su representante[RGPD-art-13 §2]. También debes indicar los datos de contacto del delegado de protección de datos, si existe[RGPD-art-13 §3].
> 
> Es obligatorio informar sobre los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4]. Si el tratamiento se basa en intereses legítimos, debes especificar cuáles son esos intereses[RGPD-art-13 §5]. Además, debes comunicar quiénes son los destinatarios o las categorías de destinatarios de los datos[RGPD-art-13 §6]. Si vas a transferir datos a un tercer país u organización internacional, debes informar sobre esa intención, la existencia de decisiones de adecuación o las garantías aplicables[RGPD-art-13 §7].
> 
> Para garantizar un tratamiento transparente, debes informar sobre el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. También debes comunicar al cliente que tiene derecho a acceder, rectificar, suprimir, limitar el tratamiento u oponerse a él, así como su derecho a la portabilidad[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11]. El cliente debe saber que puede presentar una reclamación ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la comunicación de los datos es un requisito legal o contractual, debes informar si el cliente está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-art-13 §13]. Finalmente, si existen decisiones automatizadas o perfiles, debes informar sobre la lógica aplicada y las consecuencias previstas para el interesado[RGPD-art-13 §14].
> 
> El Reglamento establece que esta información debe entregarse en el momento de la obtención de los datos[RGPD-art-13 §1], aunque el texto también aclara que no es necesario cumplir con estas obligaciones si el cliente ya dispone de dicha información[RGPD-art-13 §16].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 19.3 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de acceso a tus datos personales[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede alargarse otros dos meses si la solicitud es compleja o si hay un gran número de peticiones pendientes[RGPD-art-12 §3]. En ese caso, la empresa debe avisarte en el plazo de un mes desde que recibió tu solicitud, explicando los motivos de la demora[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, indicando las razones por las que no actúa y la posibilidad de presentar una reclamación ante una autoridad de control o acudir a la vía judicial[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 24.1 s

> Puedes solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que fueron recogidos o tratados originalmente[RGPD-art-17 §2]. También tienes derecho a que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Además, tienes derecho a solicitar la supresión de datos que tú mismo hayas facilitado para su publicación en redes sociales o servicios de la sociedad de la información[LOPDGDD-art-94 §1]. En el caso de datos que terceros hayan publicado sobre ti, puedes exigir su borrado si son inadecuados, inexactos, no pertinentes, excesivos o si han dejado de serlo por el paso del tiempo[LOPDGDD-art-94 §2]. Si tus derechos personales prevalecen sobre el mantenimiento de esos datos, también puedes solicitar su supresión[LOPDGDD-art-94 §3].
> 
> Si los datos fueron facilitados por ti durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir con los requisitos de inexactitud o exceso de información[LOPDGDD-art-94 §5].
> 
> Sin embargo, no puedes exigir el borrado en todos los casos. El derecho de supresión no se aplica si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación, o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> La normativa española aclara que el derecho a que los motores de búsqueda eliminen enlaces con tu nombre persiste incluso si la información en la web original sigue siendo legalmente válida[LOPDGDD-art-93 §3]. Por su parte, el RGPD establece que si los datos ya han sido hechos públicos, el responsable debe tomar medidas razonables para informar a otros responsables que traten esos datos sobre tu solicitud de supresión[RGPD-art-17 §8][RGPD-cons-66 §1].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 15.3 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Sin embargo, este derecho no es absoluto y solo se aplica en ciertas condiciones. Para que puedas solicitar la portabilidad, el tratamiento de tus datos debe estar basado en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1]. También es necesario que el tratamiento de esos datos se realice por medios automatizados[RGPD-art-20 §3][RGPD-cons-68 §1].
> 
> Es importante que sepas que este derecho no se aplica si los datos se tratan para cumplir una misión de interés público, para el ejercicio de poderes públicos o para cumplir una obligación legal[RGPD-art-20 §5][RGPD-cons-68 §1]. Además, el ejercicio de este derecho no puede afectar negativamente a los derechos y libertades de otras personas[RGPD-art-20 §6][RGPD-cons-68 §1].
> 
> Por último, el derecho a la portabilidad no sustituye ni afecta a tu derecho a que los datos sean suprimidos, aunque este último tiene sus propias limitaciones, como que los datos deben conservarse mientras sean necesarios para la ejecución de un contrato[RGPD-art-20 §5][RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: yes · cited: yes · 20.5 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un préstamo en línea, si esta produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1]. Esto incluye situaciones donde no intervenga ninguna persona en el proceso de decisión[RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y la entidad, si está autorizada por el Derecho de la Unión o de los Estados miembros (siempre que se garanticen tus derechos y libertades) o si tú has dado tu consentimiento explícito[RGPD-art-22 §2][RGPD-art-22 §3][RGPD-art-22 §4][RGPD-art-22 §5].
> 
> En los casos en los que se permita la decisión automatizada por las razones anteriores, la entidad debe garantizar que puedas recibir una intervención humana, expresar tu punto de vista e impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir información específica para ti y el derecho a recibir una explicación de la decisión tomada[RGPD-cons-71 §1].
> 
> Para garantizar un trato justo, la entidad debe usar procedimientos matemáticos o estadísticos adecuados, corregir errores en los datos y evitar cualquier efecto discriminatorio por motivos como la raza, la religión o la condición de salud[RGPD-cons-71 §2]. Además, el uso de categorías especiales de datos para estas decisiones solo se permite en condiciones específicas[RGPD-cons-71 §2][RGPD-art-22 §7].
> 
> En cuanto a la normativa española, la LOPDGDD establece que el derecho de oposición y los derechos relacionados con las decisiones individuales automatizadas se ejercen según lo establecido en el Reglamento Europeo[LOPDGDD-art-18 §1].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 12.5 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas desde el momento en que se determinan los medios de tratamiento y durante el propio tratamiento[RGPD-art-25 §1]. Estas medidas deben estar diseñadas para aplicar de forma efectiva los principios de protección de datos, como la minimización de datos y la seudonimización, con el objetivo de proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Esto implica que el responsable debe garantizar que, por defecto, solo se traten los datos personales que sean estrictamente necesarios para cada fin específico[RGPD-art-25 §2]. Estas medidas deben controlar la cantidad de datos recogidos, su extensión, el tiempo que se conservan y quién puede acceder a ellos, asegurando que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Para lograr esto, el responsable debe adoptar políticas internas y medidas que cumplan con los principios de protección de datos desde el diseño y por defecto[RGPD-cons-78 §1]. Estas acciones pueden incluir reducir al máximo el tratamiento de datos, seudonimizar la información lo antes posible, dar transparencia a las funciones de tratamiento y permitir que los interesados supervisen cómo se usan sus datos[RGPD-cons-78 §1]. Además, se busca que los productores de aplicaciones y servicios tengan en cuenta el derecho a la protección de datos al desarrollar sus productos, asegurando que los responsables y encargados puedan cumplir con sus obligaciones[RGPD-cons-78 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 19.5 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe ser por escrito o en formato electrónico y debe vincularlo legalmente respecto de usted[RGPD-art-28 §18][RGPD-art-28 §3].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas[RGPD-art-28 §4], garantizar que el personal autorizado cumpla con obligaciones de confidencialidad[RGPD-art-28 §5] y adoptar todas las medidas técnicas y organizativas necesarias para la seguridad[RGPD-art-28 §6].
> 
> El proveedor también debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8], ayudarle a cumplir con las obligaciones de seguridad y notificación[RGPD-art-28 §9] y, al finalizar los servicios, devolver o suprimir los datos según su elección[RGPD-art-28 §10]. Asimismo, debe poner a su disposición la información necesaria para demostrar el cumplimiento de estas obligaciones y permitir auditorías o inspecciones[RGPD-art-28 §11].
> 
> Si este proveedor decide contratar a otro subencargado, el contrato debe imponerle a este último las mismas obligaciones de protección de datos que usted le impuso al primer proveedor[RGPD-art-28 §13]. El proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese subencargado[RGPD-art-28 §13].
> 
> Para facilitar la redacción, puede utilizar las cláusulas contractuales tipo aprobadas por la Comisión o por una autoridad de control[RGPD-art-28 §15][RGPD-art-28 §16][RGPD-art-28 §17].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 14.7 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1][LOPDGDD-art-31 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> Además, el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias establecidas en el Reglamento[LOPDGDD-art-31 §2]. Si has designado a un delegado de protección de datos, debes informarle de cualquier cambio, añadido o eliminación que hagas en este registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de llevar el registro no se aplica a empresas o asociaciones que tengan menos de 250 empleados, a menos que el tratamiento no sea ocasional, implique un riesgo para los derechos de las personas o incluya categorías especiales de datos[RGPD-art-30 §5].
> 
> El registro debe estar disponible por escrito o en formato electrónico[RGPD-art-30 §14] y debes ponerlo a disposición de la autoridad de control cuando esta lo solicite[RGPD-art-30 §15]. El objetivo de mantener estos registros es demostrar que cumples con la normativa y permitir que la autoridad supervise tus operaciones[RGPD-cons-82 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 15.7 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, en un plazo máximo de 72 horas después de que el responsable haya tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas físicas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación no se puede realizar en las 72 horas, se debe indicar el motivo del retraso[RGPD-art-33 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida para que este pueda tomar las precauciones necesarias[RGPD-cons-86 §1]. Esta comunicación debe incluir la naturaleza de la violación y recomendaciones para mitigar los efectos negativos[RGPD-cons-86 §1].
> 
> En el caso de que el responsable haya designado un delegado de protección de datos, el afectado puede dirigirse a él antes de presentar una reclamación ante la autoridad[LOPDGDD-art-37 §1]. El delegado deberá comunicar la decisión adoptada en un plazo máximo de dos meses[LOPDGDD-art-37 §2].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 14.3 s

> Si la violación de la seguridad de los datos personales probablemente entrañe un alto riesgo para los derechos y libertudes de las personas, el responsable del tratamiento debe comunicárselo a los interesados sin dilación indebida[RGPD-art-34 §1][RGPD-cons-86 §1]. Esta comunicación debe hacerse en un lenguaje claro y sencillo, explicando qué ocurrió, cuáles son las posibles consecuencias y qué medidas se han tomado para solucionar el problema o mitigar sus efectos[RGPD-art-34 §2][RGPD-cons-86 §1].
> 
> No es obligatorio avisar a las personas en tres situaciones específicas: si se aplicaron medidas de seguridad adecuadas como el cifrado que impiden que los datos sean legibles para terceros[RGPD-art-34 §4], si se han tomado medidas posteriores que eliminan el riesgo para el interesado[RGPD-art-34 §5], o si comunicar el incidente supusiera un esfuerzo desproporcionado, en cuyo caso se deberá usar una comunicación pública o medida similar[RGPD-art-34 §6].
> 
> Además, el responsable debe informar a la autoridad de control en un plazo máximo de 72 horas tras conocer la violación, a menos que sea improbable que esta suponga un riesgo para las personas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación a la autoridad se retrasa más de 72 horas, se debe indicar el motivo de la demora[RGPD-art-33 §1][RGPD-cons-85 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: yes · cited: yes · 17.6 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, suponga un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la gravedad y probabilidad del riesgo considerando el contexto y los fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir una descripción de las operaciones previstas, un análisis de su necesidad y proporcionalidad, y una valoración de los riesgos para los interesados[RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. Además, se deben identificar las medidas y garantías para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> Es obligatorio evaluar los riesgos inherentes para garantizar la seguridad y evitar infracciones, considerando factores como el estado de la técnica y el coste de aplicación de las medidas de seguridad[RGPD-cons-83 §1]. En este análisis de seguridad, se deben considerar riesgos como la pérdida, destrucción o acceso no autorizado a los datos[RGPD-cons-83 §1].
> 
> Si la evaluación de impacto muestra que el tratamiento conlleva un alto riesgo que no puede mitigarse con las tecnologías y costes disponibles, el responsable debe consultar a la autoridad de control antes de empezar[RGPD-cons-84 §1][RGPD-cons-94 §1]. El responsable debe solicitar el asesoramiento del delegado de protección de datos si este ha sido nombrado[RGPD-art-35 §2].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 25.4 s

> Las empresas que están obligadas a designar un delegado de protección de datos son aquellas que cumplen con los supuestos previstos en el artículo 37.1 del Reglamento (UE) 2016/679[LOPDGDD-art-34 §1][RGPD-art-37 §1]. Estos supuestos incluyen cuando el tratamiento lo realiza una autoridad u organismo público (excepto los tribunales en funciones judiciales), o cuando las actividades principales impliquen una observación habitual y sistemática de interesados a gran escala, o el tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §2][RGPD-art-37 §3][RGPD-art-37 §4].
> 
> Además, la ley española establece que la designación es obligatoria en todos los casos en que se trate de las siguientes entidades: colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], centros docentes de todos los niveles y universidades públicas y privadas[LOPDGDD-art-34 §3], entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten datos a gran escala[LOPDGDD-art-34 §4], prestadores de servicios de la sociedad de la información que elaboren perfiles de usuarios a gran escala[LOPDGDD-art-34 §5], entidades de crédito[LOPDGDD-art-34 §6], establecimientos financieros de crédito[LOPDGDD-art-34 §7], entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], empresas de servicios de inversión[LOPDGDD-art-34 §9], distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], entidades responsables de ficheros comunes de solvencia o prevención de fraude[LOPDGDD-art-34 §11], entidades de publicidad y prospección comercial que realicen perfiles o tratamientos basados en preferencias[LOPDGDD-art-34 §12], centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], operadores de juegos por canales electrónicos[LOPDGDD-art-34 §16], empresas de seguridad privada[LOPDGDD-art-34 §17] y federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].
> 
> Es importante notar que, mientras que el Reglamento (UE) 2016/679 establece los criterios generales de obligatoriedad basados en la naturaleza de la actividad y el volumen de datos, la ley española (LOPDGDD) amplía esta obligación al incluir específicamente sectores como el educativo, el financiero, el de energía, el de salud y el de seguridad privada.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · 13.8 s

> Puedes transferir datos a Estados Unidos siempre que cumplas con las condiciones del Reglamento para transferencias a terceros países[RGPD-cons-101 §1]. Como Estados Unidos es un país fuera de la Unión, el nivel de protección de las personas no puede verse mermado por esta transferencia[RGPD-cons-101 §1].
> 
> Si no existe una decisión de adecuación que certifique que el país ofrece protección suficiente, debes aplicar garantías adecuadas para proteger al interesado[RGPD-cons-108 §1]. Estas garantías pueden incluir normas corporativas vinculantes, cláusulas tipo de la Comisión o de una autoridad de control, o cláusulas contractuales autorizadas[RGPD-cons-108 §1]. Estas deben asegurar que el interesado pueda ejercer sus derechos y obtener reparación judicial o administrativa, además de respetar los principios de protección por diseño y por defecto[RGPD-cons-108 §1].
> 
> Si tu empresa es parte de un grupo empresarial y necesitas enviar datos de clientes para fines administrativos internos a una empresa en Estados Unidos, puedes hacerlo, aunque se mantienen los principios generales de protección de datos para estas transferencias[RGPD-cons-48 §1].
> 
> Si la transferencia se debe a una orden judicial o administrativa de un tercero país que no se basa en un tratado de asistencia judicial mutua, solo podrás realizarla si se cumplen las condiciones del Reglamento, por ejemplo, si la comunicación es necesaria por una razón importante de interés público reconocida por el Derecho de la Unión o de los Estados miembros[RGPD-cons-115 §1].
> 
> Los apartados proporcionados no especifican qué medidas concretas de seguridad técnica deben implementarse en los servidores de Estados Unidos ni cuáles son las cláusulas tipo exactas que debes firmar, por lo que falta esa información detallada en el texto.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 33.5 s

> Las multas administrativas por infracciones de protección de datos se determinan en función de las circunstancias de cada caso individual[RGPD-art-83 §2]. Para decidir la cuantía, la autoridad de control debe tener en cuenta factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para paliar los daños, el grado de responsabilidad del responsable o encargado, las infracciones anteriores, el grado de cooperación con la autoridad, las categorías de datos afectados, la forma en que la autoridad tuvo conocimiento de la infracción, el cumplimiento de medidas previas, la adhesión a códigos de conducta o certificaciones y cualquier otro factor agravante o atenuante como los beneficios financieros obtenidos[RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> Para infracciones relacionadas con las obligaciones del responsable y del encargado (como los artículos 8, 11, 25 a 39, 42 y 43), las obligaciones de los organismos de certificación y las obligaciones de la autoridad de control, la multa puede ser de hasta 10.000.000 de euros o, si se trata de una empresa, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §14][RGPD-art-83 §15][RGPD-art-83 §16][RGPD-art-83 §17][RGPD-art-83 §18].
> 
> Por otro lado, las infracciones sobre los principios básicos de tratamiento, los derechos de los interesados, las transferencias internacionales de datos, cualquier obligación del Derecho de los Estados miembros del capítulo IX y el incumplimiento de resoluciones o limitaciones de la autoridad de control, se sancionarán con multas de hasta 20.000.000 de euros o, para empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, optándose por la mayor cuantía[RGPD-art-83 §19][RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §23][RGPD-art-83 §24]. El incumplimiento de las resoluciones de la autoridad de control también se sanciona con estas mismas cuantías de 20 millones de euros o el 4 % del volumen de negocio[RGPD-art-83 §25].
> 
> La ley española (LOPDGDD) establece que estas sanciones se aplicarán siguiendo los criterios de graduación del Reglamento[LOPDGDD-art-76 §1]. Además, la normativa española añade que, para la determinación de la multa, también podrán tenerse en cuenta el carácter continuado de la infracción, la vinculación de la actividad del infractor con el tratamiento de datos, los beneficios obtenidos por la infracción, la posibilidad de que la conducta del afectado haya inducido a la infracción, la existencia de un proceso de fusión por absorción posterior que no sea imputable a la entidad absorbente, la afectación a los derechos de los menores, la falta de delegado de protección de datos (cuando no sea obligatorio) y el sometimiento voluntario a mecanismos de resolución alternativa de conflictos[LOPDGDD-art-76 §2][LOPDGDD-art-76 §3][LOPDGDD-art-76 §4][LOPDGDD-art-76 §5][LOPDGDD-art-76 §6][LOPDGDD-art-76 §7][LOPDGDD-art-76 §8][LOPDGDD-art-76 §9][LOPDGDD-art-76 §10].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 15.3 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que hayan resultado de una infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, si la empresa actúa como encargada del tratamiento, solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó los daños, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno de ellos será considerado responsable de la totalidad de los daños para asegurar que tú puedas recibir una indemnización efectiva.[RGPD-art-82 §4]
> 
> En el caso de que varios responsables sean responsables de los daños, si uno de ellos paga la indemnización completa, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para ejercer este derecho a indemnización, deberás presentar las acciones judiciales ante los tribunales competentes del Estado miembro que se indique en el artículo 79, apartado 2.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 11.9 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos en servicios de la sociedad de la información (como las redes sociales) sin necesidad de autorización de sus padres cuando tenga 14 años o más[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la del Reglamento General de Protección de Datos (RGPD), que establece una edad de 16 años como estándar, aunque permite a los Estados miembros fijar una edad inferior siempre que no sea menor de 13 años[RGPD-art-8 §1][RGPD-art-8 §2]. Por tanto, mientras que el RGPD permite hasta los 16 años, la ley española concreta esta edad en los 14 años[LOPDGDD-art-7 §1].
> 
> Si el menor tiene menos de 14 años, el tratamiento de sus datos solo será legal si el consentimiento es otorgado o autorizado por el titular de la patria potestad o tutela[LOPDGDD-art-7 §3]. En estos casos, el responsable del tratamiento debe realizar esfuerzos razonables para verificar que dicha autorización se ha dado correctamente[RGPD-art-8 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 13.1 s

> Tu empleador puede acceder a los contenidos de los medios digitales que te proporciona para trabajar, pero solo con el objetivo de controlar que cumplas tus obligaciones laborales o estatutarias y para asegurar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Sin embargo, para que esto sea legal, la empresa debe establecer criterios de uso claros que respeten tu intimidad y se ajusten a los estándares sociales y legales[LOPDGDD-art-87 §3]. Además, es obligatorio que se te informe sobre estos criterios de utilización[LOPDGDD-art-87 §5].
> 
> Si la empresa permite que uses el dispositivo para fines privados, el acceso a tu contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo definir en qué momentos puedes usar el equipo para asuntos personales[LOPDGDD-art-87 §4].
> 
> En resumen, tienes derecho a la protección de tu intimidad en el uso de los dispositivos que te da la empresa[LOPDGDD-art-87 §1] y a la desconexión digital para proteger tu tiempo de descanso y vida familiar[LOPDGDD-art-88 §1].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 17.1 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan condiciones específicas. Los empleadores pueden tratar las imágenes obtenidas por cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el Estatuto de los Trabajadores y la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites[LOPDGDD-art-89 §1][LOPDGDD-art-90 §1].
> 
> Para que este tratamiento sea válido, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma expresa, clara y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, se debe informar de forma clara e inequívoca sobre la existencia y características de los dispositivos, así como sobre la posibilidad de ejercer los derechos de acceso, rectificación, limitación y supresión[LOPDGDD-art-90 §2].
> 
> La ley también establece que el tratamiento de imágenes puede realizarse con la finalidad de preservar la seguridad de las personas, bienes e instalaciones[LOPDGDD-art-22 §1]. No obstante, si se trata de captar imágenes de la vía pública, esto solo será posible en la medida en que resulte imprescindible para dicha finalidad[LOPDGDD-art-22 §2], salvo que sea necesario para garantizar la seguridad de bienes o infraestructuras estratégicas, sin que se puedan captar imágenes del interior de un domicilio privado[LOPDGDD-art-22 §3].
> 
> Es importante destacar que el tratamiento por el empleador de datos obtenidos mediante cámaras se somete específicamente a lo establecido en el artículo 89 de la LOPDGDD[LOPDGDD-art-22 §12]. Por tanto, el uso de cámaras debe respetar siempre el principio de proporcionalidad y de intervención mínima[LOPDGDD-art-89 §4].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 15.7 s

> No, no pueden obligarte a contestar mensajes de trabajo fuera de tu horario laboral. Tienes derecho a la desconexión digital para garantizar que se respete tu tiempo de descanso, permisos y vacaciones, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá del tipo de relación laboral y se decidirá mediante la negociación colectiva o, si no existe, mediante un acuerdo entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2].
> 
> Para asegurar este derecho, el empleador debe crear una política interna dirigida a todos los trabajadores, incluidos los directivos. Esta política debe definir cómo se ejerce la desconexión y establecer acciones de formación para un uso razonable de las herramientas tecnológicas que evite la fatiga informática[LOPDGDD-art-88 §3]. Además, este derecho debe respetarse especialmente cuando se trabaje a distancia o cuando se utilicen herramientas tecnológicas en el domicilio del empleado para fines laborales[LOPDGDD-art-88 §3].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 18.1 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, y también su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, existe una excepción: no podrán acceder a esos datos ni solicitar su borrado si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. Esta prohibición no afecta al derecho de los herederos a acceder a los datos de carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si su padre designó específicamente a personas o instituciones para esta tarea, estas también podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de personas con discapacidad, estas facultades también pueden ejercerse por quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades estén incluidas en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Si se trata de un menor fallecido, estas facultades pueden ser ejercidas por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5].
> 
> Además, si el objetivo es acceder a contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas legitimadas pueden solicitar el acceso e impartir instrucciones sobre su uso, destino o supresión[LOPDGDD-art-96 §2]. Estas personas pueden decidir sobre el mantenimiento o la eliminación de los perfiles en redes sociales, a menos que el fallecido hubiera decidido lo contrario[LOPDGDD-art-96 §7]. En ese caso, el responsable del servicio debe proceder a la eliminación sin demora[LOPDGDD-art-96 §8].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 12.2 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-90 §1].
> 
> Para que esto sea válido, la empresa tiene la obligación de informarte de forma previa, clara y sin ambigüedades sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].
> 
> Los apartados proporcionados no especifican si el uso de la geolocalización para localizar una furgoneta de trabajo está permitido por la ley, pero sí establecen las condiciones y obligaciones de información que la empresa debe cumplir para poder realizar ese tratamiento de datos.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 18.6 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para acreditar la comisión de actos que atenten contra la integridad de personas, bienes o instalaciones, podrán guardarse por más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que existen[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 16.8 s

> Para dejar de recibir publicidad de empresas con las que no tienes relación, puedes ejercer tu derecho de oposición al tratamiento de tus datos personales para fines de mercadotecnia directa[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho, la empresa está obligada a dejar de tratar tus datos para esos fines[RGPD-art-21 §3].
> 
> La ley española facilita este proceso mediante sistemas de exclusión publicitaria[LOPDGDD-art-23 §1]. Estos sistemas permiten que las personas manifiesten su negativa a recibir comunicaciones comerciales y que sus datos se incluyan en listas para evitar que se les envíe publicidad[LOPDGDD-art-23 §2].
> 
> Si una empresa te contacta, esta debe informarte sobre la existencia de estos sistemas de exclusión y cómo puedes unirte a ellos[LOPDGDD-art-23 §5]. Por tu parte, las empresas que quieran realizar mercadotecnia directa deben consultar estos sistemas antes de actuar para excluir a quienes hayan manifestado su oposición[LOPDGDD-art-23 §6]. No es necesario consultar estos sistemas si ya has dado tu consentimiento previo para recibir la comunicación[LOPDGDD-art-23 §7].
> 
> El derecho de oposición debe ser informado claramente y de forma explícita en el momento de la primera comunicación con el interesado[RGPD-art-21 §4][RGPD-cons-70 §1]. Además, si el tratamiento de datos para mercadotecnia incluye la elaboración de perfiles, también tienes derecho a oponerte a ello[RGPD-art-21 §2][RGPD-cons-70 §1].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 12.2 s

> Los tratamientos de datos personales que sean necesarios para proteger a las personas que informen sobre infracciones normativas son legales[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo que establece el Reglamento (UE) 2016/679 (RGPD), a lo que indica esta ley orgánica (LOPDGDD) y a la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 30.6 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> Por otro lado, la ley establece que las sanciones por un importe superior a 300.000 euros también prescriben en el plazo de tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 16.9 s

> Puedes solicitar que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva, o cuando haya dejado de serlo por el paso del tiempo[LOPDGDD-art-93 §1]. Para decidir esto, se tendrán en cuenta los fines para los que se recogieron los datos, el tiempo transcurrido y el interés público de la información[LOPDGDD-art-93 §1].
> 
> También puedes pedir la eliminación si tus circunstancias personales demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces por parte del servicio de búsqueda[LOPDGDD-art-93 §2]. Es importante saber que este derecho existe incluso si la conservación de la información en el sitio web original es legal y no se ha borrado de allí[LOPDGDD-art-93 §3].
> 
> Sin embargo, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho a que se supriman tus datos si ya no son necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, especialmente en internet, pudiendo ejercerlo incluso cuando ya no seas menor[RGPD-cons-65 §1]. No obstante, la retención de los datos puede seguir siendo legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de investigación y archivo[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 10.3 s

> El encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable del tratamiento[LOPDGDD-art-33 §6].
> 
> Por otro lado, si existe una obligación legal que obligue a su conservación, los datos no deben ser destruidos y deben ser devueltos al responsable, quien se encargará de garantizar su conservación mientras esa obligación continúe vigente[LOPDGDD-art-33 §5].
> 
> Además, el responsable del tratamiento es quien debe decidir si, al terminar los servicios del encargado, los datos deben ser destruidos, devueltos o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
