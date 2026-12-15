# Evaluación de la generación: `gemma4:12b-mlx`

Proveedor `openai-compatible` · 32 preguntas · 6 artículos de contexto · comprobación previa activada · agente `fallback`. Generado con `rgpd-rag eval-answers`.

| Métrica | Valor |
|---|---|
| Respuestas con error | 0 |
| Respondidas / «no basta» | 32 / 0 |
| Respondidas con al menos una cita | 100% |
| Citas válidas / inventadas | 304 / 0 |
| **Con el artículo esperado en la búsqueda inicial (28)** | |
| · lo cita | 100% |
| · «no basta» (falsa alarma) | 0% |
| **Sin el artículo esperado en la búsqueda inicial (4)** | |
| · recuperada: lo cita igualmente (agente) | 3 |
| · «no basta» | 0% |
| · respondida sin él (puede engañar) | 1 |
| Agente usado / encontró regla | 3 / 3 |
| Tiempo total, mediana / máximo | 29.4 s / 72.2 s |
| Comprobación, mediana | 10.9 s |
| Agente, mediana | 11.6 s |

## Respuestas

### ¿Qué cuenta como dato personal?

Esperados: RGPD-art-4 · en la búsqueda: sí · citado: sí · 34.8 s

> Un dato personal es cualquier información sobre una persona física que pueda ser identificada o identificada de forma directa o indirecta[RGPD-art-4 §2]. Para saber si una persona es identificable, se deben tener en cuenta todos los medios que razonablemente pueda usar el responsable del tratamiento o cualquier otra persona para identificarla, como por ejemplo el uso de un identificador, un nombre, un número de identificación, datos de localización, un identificador en línea o elementos propios de la identidad física, fisiológica, genética, psíquica, económica, cultural o social[RGPD-art-4 §2][RGPD-cons-26 §1].
> 
> Para determinar si existe una probabilidad razonable de que se utilicen medios para identificar a una persona, se deben considerar factores objetivos como los costes y el tiempo necesarios para la identificación, teniendo en cuenta la tecnología disponible en el momento y los avances tecnológicos[RGPD-cons-26 §1].
> 
> Por el contrario, la información anónima, es decir, aquella que no guarda relación con una persona identificada o identificable, o los datos convertidos en anónimos de forma que el interesado deje de ser identificable, no se consideran datos personales y por tanto el Reglamento no se aplica a su tratamiento[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Esperados: RGPD-art-5 · en la búsqueda: sí · citado: sí · 25.5 s

> Cualquier empresa que trate datos debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1]. Además, los datos deben recogerse con fines específicos, explícitos y legítimos, y no pueden usarse después para fines incompatibles con los originales[RGPD-art-5 §3].
> 
> Es obligatorio aplicar el principio de minimización de datos, por lo que la información debe ser adecuada, pertinente y limitada estrictamente a lo necesario para los fines previstos[RGPD-art-5 §4]. Asimismo, la empresa debe garantizar la exactitud de los datos, adoptando medidas para que los datos inexactos se rectifiquen o supriman sin demora[RGPD-art-5 §5].
> 
> En cuanto a la conservación, los datos deben mantenerse por un periodo no mayor al necesario para los fines del tratamiento[RGPD-art-5 §6]. Para asegurar esto, el responsable debe establecer plazos de supresión o revisiones periódicas, y solo tratar los datos si la finalidad no puede lograrse por otros medios[RGPD-cons-39 §1]. También se debe garantizar la integridad y confidencialidad de la información mediante medidas técnicas y organizativas que protejan contra el acceso no autorizado, la pérdida o el daño accidental[RGPD-art-5 §7].
> 
> Finalmente, la empresa debe cumplir con el principio de responsabilidad proactiva, lo que significa que es responsable de cumplir con todos estos principios y debe ser capaz de demostrarlo[RGPD-art-5 §8]. Para lograrlo, se recomienda aplicar medidas de protección desde el diseño y por defecto, como reducir al máximo el tratamiento de datos o aplicar seudonimización[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Esperados: RGPD-art-6 · en la búsqueda: no · citado: sí · 56.8 s

Respuesta inicial descartada: solo citaba considerandos.

Agente:
- `buscar` consulta: bases de legitimación tratamiento de datos → RGPD-cons-40, RGPD-art-6, RGPD-cons-47, LOPDGDD-art-8, LOPDGDD-art-19, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → RGPD-art-6, LOPDGDD-art-8
- `terminar` articulos: ['RGPD-art-6', 'LOPDGDD-art-8**'], regla: RGPD-art-6.1 → regla: RGPD-art-6.1

> El tratamiento de datos personales es legal sin necesidad de consentimiento cuando se cumpla alguna de las condiciones establecidas en el Reglamento General de Protección de Datos[RGPD-art-6 §1]. Estas incluyen que el tratamiento sea necesario para ejecutar un contrato o medidas previas solicitadas por el interesado[RGPD-art-6 §3], para cumplir una obligación legal[RGPD-art-6 §4], para proteger intereses vitales de la persona o de terceros[RGPD-art-6 §5], para cumplir una misión de interés público o ejercer poderes públicos[RGPD-art-6 §6], o por la satisfacción de intereses legítimos del responsable o de un tercero, siempre que estos no prevalezcan sobre los derechos y libertades del interesado[RGPD-art-6 §7].
> 
> En el caso de las obligaciones legales, el RGPD exige que el tratamiento sea necesario para cumplir una obligación aplicable al responsable[RGPD-art-6 §4]. La LOPDGDD concreta que esto solo es válido cuando lo prevea una norma de Derecho de la Unión o una norma con rango de ley, y aclara que dicha norma puede especificar las condiciones generales, los tipos de datos y las cesiones de datos permitidas, pudiendo incluso imponer medidas de seguridad adicionales[LOPDGDD-art-8 §1].
> 
> Para el tratamiento basado en el interés público o poderes públicos, el RGPD establece que debe ser necesario para cumplir una misión de interés público o el ejercicio de poderes conferidos[RGPD-art-6 §6]. La LOPDGDD añade que este tratamiento solo será legal cuando derive específicamente de una competencia atribuida por una norma con rango de ley[LOPDGDD-art-8 §2].
> 
> Finalmente, el RGPD señala que la base legal para estas situaciones de obligación legal o interés público debe provenir del Derecho de la Unión o del Derecho de los Estados miembros[RGPD-art-6 §11][RGPD-art-6 §12].

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Esperados: RGPD-art-7 · en la búsqueda: sí · citado: sí · 34.6 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario se eche atrás no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, la normativa exige que retirar el consentimiento sea tan fácil como darlo[RGPD-art-7 §3].
> 
> Antes de que el usuario dé su consentimiento, el responsable del tratamiento tiene la obligación de informarle de que tiene este derecho a retirarlo[RGPD-art-7 §3].

### ¿Puede una app guardar datos de salud de sus usuarios?

Esperados: RGPD-art-9, LOPDGDD-art-9 · en la búsqueda: no · citado: sí · 72.2 s

Agente:
- `buscar` consulta: categorías especiales de datos salud → RGPD-cons-53, RGPD-cons-54, RGPD-art-9, RGPD-cons-52, LOPDGDD-da-17, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-9', 'LOPDGDD-da-17'] → RGPD-art-9, LOPDGDD-da-17
- `terminar` articulos: ['RGPD-art-9', 'LOPDGDD-da-17'], regla: RGPD-art-9.1, RGPD-art-9.2, LOPDGDD-da-17.1 → regla: RGPD-art-9.1, RGPD-art-9.2, LOPDGDD-da-17.1

> Por regla general, está prohibido tratar datos personales que revelen el estado de salud de una persona[RGPD-art-9 §1]. Sin embargo, esta prohibición no se aplica si el tratamiento es necesario para fines de medicina preventiva, laboral, diagnóstico médico, asistencia sanitaria o social, o para la gestión de sistemas y servicios de asistencia sanitaria[RGPD-art-9 §10].
> 
> Para que una aplicación pueda guardar estos datos, el tratamiento debe realizarse por un profesional sujeto a la obligación de secreto profesional o bajo su responsabilidad, de acuerdo con la legislación española o las normas de los organismos nacionales competentes[RGPD-art-9 §13].
> 
> Además, la normativa española aclara que los tratamientos de datos de salud y genéticos están amparados cuando se ajusten a leyes específicas, como la Ley General de Sanidad, la Ley de Prevención de Riesgos Laborales o la Ley de Investigación Biomédica, entre otras[LOPDGDD-da-17 §1][LOPDGDD-da-17 §2] hasta[LOPDGDD-da-17 §11].
> 
> Si la aplicación se utiliza para fines de investigación en salud, el interesado puede dar su consentimiento para el uso de sus datos en áreas generales vinculadas a una especialidad médica o investigadora[LOPDGDD-da-17 §13]. En estos casos, se permite la reutilización de datos para áreas relacionadas con el estudio inicial, siempre que se publique la información de protección de datos en la web del centro de investigación y se notifique a los usuarios[LOPDGDD-da-17 §15][LOPDGDD-da-17 §16].
> 
> Para cualquier investigación en salud que utilice datos seudonimizados, es obligatorio que exista una separación técnica y funcional entre el equipo investigador y quienes gestionan la información que permite la reidentificación[LOPDGDD-da-17 §20]. Además, el equipo de investigación debe firmar un compromiso de confidencialidad y no realizar actividades de reidentificación[LOPDGDD-da-17 §22].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Esperados: RGPD-art-13, LOPDGDD-art-11 · en la búsqueda: sí · citado: sí · 38.4 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle en el momento de la recogida toda la información necesaria para garantizar un tratamiento leal y transparente[RGPD-art-13 §1][RGPD-cons-60 §1]. Esto incluye la identidad y los datos de contacto del responsable del tratamiento y, si existe, del delegado de protección de datos[RGPD-art-13 §2][RGPD-art-13 §3].
> 
> Debes informar sobre los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4]. Si el tratamiento se basa en intereses legítimos, debes especificar cuáles son[RGPD-art-13 §5]. También es obligatorio indicar quiénes son los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6], así como informar sobre la intención de transferir datos a terceros países u organizaciones internacionales, detallando las garantías aplicables[RGPD-art-13 §7].
> 
> Es necesario comunicar el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. El cliente debe conocer sus derechos a acceder, rectificar, suprimir, limitar el tratamiento, oponerse y a la portabilidad de sus datos[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11]. Además, se debe informar sobre el derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la comunicación de los datos es un requisito legal o contractual, debes informar si el cliente está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-art-13 §13]. También debes avisar si existen decisiones automatizadas, como la elaboración de perfiles, explicando la lógica aplicada y las consecuencias previstas[RGPD-art-13 §14].
> 
> Finalmente, si planeas usar los datos para un fin distinto al que se recogieron originalmente, debes informar sobre ese nuevo fin y cualquier otra información relevante antes de realizar dicho tratamiento[RGPD-art-13 §15].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Esperados: RGPD-art-12 · en la búsqueda: sí · citado: sí · 36.7 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de acceso a tus datos personales[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede alargarse otros dos meses si la solicitud es compleja o si hay un gran número de peticiones pendientes[RGPD-art-12 §3]. En ese caso, la empresa debe avisarte en el plazo de un mes desde que recibió tu solicitud, explicando los motivos de la demora[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, indicando las razones por las que no actúa y la posibilidad de presentar una reclamación ante una autoridad de control o acudir a la vía judicial[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Esperados: RGPD-art-17, LOPDGDD-art-15 · en la búsqueda: sí · citado: sí · 41.5 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron originalmente[RGPD-art-17 §2]. También puedes pedir que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Además, tienes derecho a que se supriman los datos cuando se cumpla una obligación legal de la Unión o de los Estados miembros[RGPD-art-17 §6] o cuando se hayan obtenido en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7].
> 
> Sin embargo, existen excepciones. No puedes exigir la supresión si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación científica, o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el ámbito de las redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1] y también aquellos que terceros hayan publicado sobre ti si son inadecuados, inexactos, no pertinentes, excesivos o han perdido vigencia por el paso del tiempo[LOPDGDD-art-94 §2]. En estos casos, se valorará el interés público de la información y el tiempo transcurrido[LOPDGDD-art-94 §2]. Si tus derechos personales prevalecen sobre el mantenimiento de los datos, también puedes solicitar su supresión[LOPDGDD-art-94 §3]. No obstante, se exceptúan los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Si los datos fueron facilitados durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir los requisitos de adecuación mencionados anteriormente[LOPDGDD-art-94 §5].
> 
> Si los datos ya han sido hechos públicos, el responsable debe tomar medidas razonables, según la tecnología disponible, para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces o copias[RGPD-art-17 §8][RGPD-cons-66 §1].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Esperados: RGPD-art-20, LOPDGDD-art-17 · en la búsqueda: sí · citado: sí · 25.0 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y de lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Este derecho de portabilidad se aplica siempre que el tratamiento de tus datos se realice por medios automatizados[RGPD-art-20 §3] y que la base legal para usarlos sea tu consentimiento o la ejecución de un contrato[RGPD-art-20 §2]. El texto aclara que este derecho no debe aplicarse si el tratamiento es necesario para cumplir una obligación legal, una misión de interés público o el ejercicio de poderes públicos[RGPD-art-20 §5][RGPD-cons-68 §1].
> 
> Es importante que sepas que el ejercicio de este derecho no puede perjudicar los derechos y libertades de otras personas[RGPD-art-20 §6][RGPD-cons-68 §1]. Tampoco debe obligar a la empresa a mantener sistemas que no sean compatibles técnicamente[RGPD-cons-68 §1]. Además, este derecho no sustituye tu derecho a que se supriman tus datos, aunque no debe implicar la supresión de los datos que sean necesarios para cumplir con el contrato mientras este esté vigente[RGPD-art-20 §5][RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Esperados: RGPD-art-22, LOPDGDD-art-18 · en la búsqueda: sí · citado: sí · 34.3 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un préstamo, si esta produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1]. Esto incluye situaciones donde no intervenga ninguna persona en el proceso de contratación[RGPD-cons-71 §1].
> 
> Sin embargo, existen excepciones donde esta denegación automática sí podría permitirse. Esto ocurre si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y la entidad, si está autorizada por el Derecho de la Unión o de los Estados miembros (siempre que se garanticen tus derechos y libertades), o si tú has dado tu consentimiento explícito[RGPD-art-22 §2][RGPD-art-22 §3][RGPD-art-22 §4][RGPD-art-22 §5].
> 
> En estos casos excepcionales, la entidad debe garantizar tus derechos mínimos, como el derecho a obtener intervención humana, a expresar tu punto de vista y a impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir información específica para ti y garantías adecuadas[RGPD-cons-71 §1].
> 
> Es importante notar que estas decisiones no pueden basarse en categorías especiales de datos (como salud o religión) a menos que se cumplan condiciones muy específicas y se tomen medidas de protección adicionales[RGPD-art-22 §7]. Por su parte, la ley española establece que el uso de sistemas de información crediticia para gestionar incumplimientos de deudas se presume lícito bajo ciertas condiciones, pero esta presunción no se aplica si la entidad utiliza información adicional para realizar un perfilado de tu perfil mediante técnicas de calificación crediticia[LOPDGDD-art-20 §1][LOPDGDD-art-20 §12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Esperados: RGPD-art-25 · en la búsqueda: sí · citado: sí · 20.5 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe adoptar medidas técnicas y organizativas para garantizar que se cumplan los principios de protección de datos desde el inicio[RGPD-cons-78 §1]. Esto implica que, al desarrollar, diseñar o seleccionar aplicaciones y servicios basados en datos personales, se debe fomentar que los productores tengan en cuenta el derecho a la protección de datos y aseguren que los responsables y encargados puedan cumplir sus obligaciones[RGPD-cons-78 §1].
> 
> Para lograrlo, el responsable debe aplicar medidas como la seudonimización y la minimización de datos, considerando el estado de la técnica, el coste de la aplicación y los riesgos para los derechos de las personas[RGPD-art-25 §1]. Además, se debe garantizar que, por defecto, solo se traten los datos estrictamente necesarios para los fines específicos, controlando la cantidad de datos recogidos, su plazo de conservación y su accesibilidad[RGPD-art-25 §1][RGPD-art-25 §2].
> 
> Estas medidas buscan que las personas tengan el control de sus propios datos[RGPD-cons-7 §1] y que se respeten sus libertades y derechos fundamentales[RGPD-cons-2 §1]. El objetivo es ofrecer seguridad jurídica y práctica tanto para las personas físicas como para los operadores económicos[RGPD-cons-7 §1][RGPD-cons-13 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Esperados: RGPD-art-28, LOPDGDD-art-33 · en la búsqueda: sí · citado: sí · 33.3 s

> El contrato u otro acto jurídico entre usted y el proveedor (que actúa como encargado del tratamiento) debe estar por escrito o en formato electrónico[RGPD-art-28 §18]. Este documento debe vincular al proveedor respecto de usted y establecer claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3].
> 
> Además, el contrato debe obligar específicamente al proveedor a tratar los datos siguiendo sus instrucciones documentadas[RGPD-art-28 §4], garantizar que el personal autorizado respete la confidencialidad[RGPD-art-28 §5] y tomar todas las medidas necesarias de seguridad[RGPD-art-28 §6]. El proveedor también debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8], ayudarle a cumplir con las obligaciones de seguridad y notificación[RGPD-art-28 §9] y, al finalizar el servicio, devolver o suprimir los datos según su elección[RGPD-art-28 §10].
> 
> Es fundamental que el contrato incluya la obligación del proveedor de poner a su disposición la información necesaria para demostrar el cumplimiento de estas obligaciones y para permitir auditorías o inspecciones[RGPD-art-28 §11]. Asimismo, el proveedor debe informarle inmediatamente si considera que alguna de sus instrucciones infringe el Reglamento o las leyes de protección de datos[RGPD-art-28 §12].
> 
> Si este proveedor decide contratar a otro subencargado, el contrato debe imponerle a este último las mismas obligaciones de protección de datos que usted le impuso al primer proveedor[RGPD-art-28 §13]. El proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese subencargado[RGPD-art-28 §13]. Para facilitar la redacción, pueden utilizarse las cláusulas contractuales tipo aprobadas por la Comisión o por una autoridad de control[RGPD-art-28 §15][RGPD-art-28 §16][RGPD-art-28 §17].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Esperados: RGPD-art-30, LOPDGDD-art-31 · en la búsqueda: sí · citado: sí · 25.8 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española refuerza esta obligación indicando que el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias establecidas en el Reglamento[LOPDGDD-art-31 §1][LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio, añadidura o supresión que hagas en este registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de llevar el registro no se aplica a empresas o asociaciones que tengan menos de 250 empleados, a menos que el tratamiento no sea ocasional, implique un riesgo para los derechos de las personas o incluya categorías especiales de datos[RGPD-art-30 §5].
> 
> Para que el tratamiento sea correcto, debes cumplir con el principio de transparencia, lo que implica que los fines del tratamiento deben ser específicos, legítimos y determinados en el momento de la recogida de los datos[RGPD-cons-39 §1]. Además, debes garantizar que los datos sean adecuados y pertinentes, limitándolos estrictamente a lo necesario y estableciendo plazos para su supresión o revisión[RGPD-cons-39 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Esperados: RGPD-art-33 · en la búsqueda: sí · citado: sí · 28.4 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, en un plazo máximo de 72 horas tras haber tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación no se puede realizar en las 72 horas indicadas, se debe informar de los motivos de la demora[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe incluir la naturaleza de la violación y recomendaciones para que la persona afectada pueda tomar medidas de protección[RGPD-cons-86 §1].
> 
> En el caso de que el responsable haya designado un delegado de protección de datos, el afectado puede dirigirse a él antes de presentar una reclamación ante la autoridad[LOPDGDD-art-37 §1]. El delegado deberá comunicar la decisión adoptada en un plazo máximo de dos meses[LOPDGDD-art-37 §2].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Esperados: RGPD-art-34 · en la búsqueda: sí · citado: sí · 24.1 s

> Sí, es obligatorio avisar a las personas afectadas cuando sea probable que la violación de la seguridad de los datos personales suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, explicando qué ocurrió, cuáles son las posibles consecuencias y qué medidas se han tomado para solucionar el problema o mitigar los efectos negativos[RGPD-art-34 §2][RGPD-cons-86 §1]. También se debe incluir el contacto del delegado de protección de datos o de otro punto de contacto para obtener más información[RGPD-art-33 §5].
> 
> No será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de seguridad adecuadas como el cifrado que hacen que los datos sean ininteligibles para terceros[RGPD-art-34 §4], si se han tomado medidas posteriores que eliminan el riesgo para el interesado[RGPD-art-34 §5], o si el aviso supusiera un esfuerzo desproporcionado, en cuyo caso se deberá optar por una comunicación pública o medida equivalente[RGPD-art-34 §6].
> 
> La autoridad de control puede exigir que se realice la comunicación si considera que existe un alto riesgo, o bien puede decidir que se cumplen alguna de las condiciones de exención mencionadas anteriormente[RGPD-art-34 §7]. Además, el responsable debe verificar que la notificación se haga sin demora, teniendo en cuenta la gravedad de la violación y sus efectos para el interesado[RGPD-cons-87 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Esperados: RGPD-art-35, LOPDGDD-art-28 · en la búsqueda: sí · citado: sí · 28.7 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, suponga un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la gravedad y probabilidad del riesgo considerando la naturaleza, ámbito, contexto y fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir una descripción de las operaciones previstas, un análisis de su necesidad y proporcionalidad, y una valoración de los riesgos para los interesados[RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. También es necesario identificar las medidas, garantías y mecanismos de seguridad para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> Además, el responsable debe evaluar los riesgos inherentes para garantizar la seguridad y evitar infracciones, considerando factores como el estado de la técnica y el coste de aplicación de las medidas de seguridad[RGPD-cons-83 §1]. En este análisis de seguridad, se deben tener en cuenta riesgos como la pérdida, destrucción o acceso no autorizado a los datos[RGPD-cons-83 §1].
> 
> Si la evaluación de impacto muestra que el tratamiento conlleva un alto riesgo que no puede mitigarse con las tecnologías y costes disponibles, debes consultar a la autoridad de control antes de empezar[RGPD-cons-84 §1][RGPD-cons-94 §1]. El responsable debe solicitar este asesoramiento y, si existe, solicitar la opinión del delegado de protección de datos[RGPD-art-35 §2][RGPD-art-35 §16].

### ¿Qué empresas están obligadas a tener un DPO?

Esperados: RGPD-art-37, LOPDGDD-art-34 · en la búsqueda: sí · citado: sí · 41.8 s

> Las empresas y entidades que están obligadas a designar un delegado de protección de datos son aquellas que cumplen con los supuestos previstos en el artículo 37.1 del Reglamento (UE) 2016/679[LOPDGDD-art-34 §1][RGPD-art-37 §1]. Estos supuestos incluyen cuando el tratamiento lo realiza una autoridad u organismo público (excepto los tribunales en funciones judiciales), o cuando las actividades principales impliquen una observación habitual y sistemática de interesados a gran escala, o el tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §2][RGPD-art-37 §3][RGPD-art-37 §4].
> 
> Además, la ley española establece que la designación es obligatoria en todo caso para las siguientes entidades: los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes y universidades públicas y privadas[LOPDGDD-art-34 §3], las entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten datos a gran escala[LOPDGDD-art-34 §4], los prestadores de servicios de la sociedad de la información que elaboren perfiles de usuarios a gran escala[LOPDGDD-art-34 §5], las entidades de crédito[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], las empresas de servicios de inversión[LOPDGDD-art-34 §9], los distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], las entidades responsables de ficheros comunes de solvencia o prevención de fraude[LOPDGDD-art-34 §11], las entidades de publicidad y prospección comercial que realicen perfiles o tratamientos basados en preferencias[LOPDGDD-art-34 §12], los centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos por canales electrónicos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].
> 
> Es importante notar que los profesionales de la salud que ejerzan su actividad a título individual están exceptuados de esta obligación, aunque estén obligados a mantener historias clínicas[LOPDGDD-art-34 §14]. Por el contrario, los responsables o encargados que no estén incluidos en la lista anterior pueden designar un delegado de manera voluntaria[LOPDGDD-art-34 §19].

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Esperados: RGPD-art-44, RGPD-art-45, RGPD-art-46 · en la búsqueda: no · citado: sí · 34.1 s

Agente:
- `buscar` consulta: transferencia internacional de datos terceros países → RGPD-cons-101, LOPDGDD-da-13, RGPD-cons-102, RGPD-art-45, RGPD-cons-115, LOPDGDD-art-40
- `leer` ids: ['RGPD-art-45', 'LOPDGDD-art-40'] → RGPD-art-45, LOPDGDD-art-40
- `terminar` articulos: ['RGPD-art-45', 'LOPDGDD-art-40'], regla: RGPD-art-45.1 → regla: RGPD-art-45.1

> Puedes realizar una transferencia de datos personales a un tercer país, como Estados Unidos, siempre que la Comisión haya decidido que dicho país garantiza un nivel de protección adecuado[RGPD-art-45 §1]. En este caso, no necesitarías solicitar ninguna autorización específica para realizar la transferencia[RGPD-art-45 §1].
> 
> Para determinar si un país ofrece ese nivel de protección, la Comisión evalúa factores como el Estado de Derecho, el respeto a los derechos humanos, la legislación vigente sobre seguridad y protección de datos, y la existencia de autoridades de control independientes con poderes de ejecución[RGPD-art-45 §3][RGPD-art-45 §4][RGPD-art-45 §5].
> 
> La Comisión publica una lista oficial en el Diario Oficial de la Unión Europea y en su página web con los países, territorios o sectores que cumplen con estos requisitos[RGPD-art-45 §12]. Además, la Comisión supervisa continuamente esta situación y puede retirar la decisión si el nivel de protección deja de ser adecuado[RGPD-art-45 §7][RGPD-art-45 §8].
> 
> Por otro lado, la normativa española establece que estas transferencias deben cumplir con el Reglamento (UE) 2016/679 (RGPD), la Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD), así como las normas de desarrollo del Gobierno y las circulares de la Agencia Española de Protección de Datos[LOPDGDD-art-40 §1]. Es fundamental que, independientemente de la transferencia, el tratamiento de los datos cumpla siempre con los principios de protección de datos establecidos en dichas normas[LOPDGDD-art-40 §2].
> 
> Los apartados proporcionados no indican qué sucede específicamente si Estados Unidos no está en la lista de países con nivel de protección adecuado, por lo que falta información sobre qué otras vías legales existen para transferir datos en ese caso concreto.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Esperados: RGPD-art-83 · en la búsqueda: sí · citado: sí · 51.4 s

> La cuantía de las multas depende de la gravedad de la infracción cometida. El Reglamento General de Protección de Datos (RGPD) establece que las infracciones de los principios básicos, los derechos de los interesados y las transferencias internacionales de datos pueden alcanzar multas de hasta 20.000.000 de euros o, en el caso de empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §19][RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §23][RGPD-art-83 §24][RGPD-art-83 §25].
> 
> Por otro lado, el incumplimiento de otras obligaciones, como las relativas a los artículos 8, 11, 25 a 39, 42 y 43, puede acarrear multas de hasta 10.000.000 de euros o hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, optándose por la mayor cantidad[RGPD-art-83 §15][RGPD-art-83 §16].
> 
> Para determinar la cantidad exacta de la multa en cada caso, la autoridad de control debe evaluar factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para reparar los daños, el grado de cooperación con la autoridad y las categorías de datos afectados[RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13]. Además, si un responsable incumple de forma intencionada o negligente varias disposiciones para las mismas operaciones, la multa no superará la cuantía prevista para las infracciones más graves[RGPD-art-83 §14].
> 
> La Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD) especifica que las infracciones muy graves, como el tratamiento de datos sin base legal, la vulneración de la confidencialidad o la obstrucción de la autoridad de protección de datos, se consideran como tales y prescriben a los tres años[LOPDGDD-art-72 §1][LOPDGDD-art-72 §2] hasta[LOPDGDD-art-72 §19]. Estas infracciones se sancionarán siguiendo los criterios de graduación del RGPD[LOPDGDD-art-76 §1].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Esperados: RGPD-art-82 · en la búsqueda: sí · citado: sí · 26.4 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que hayan sido consecuencia de una infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo que establece el Reglamento.[RGPD-art-82 §2] Por el contrario, un encargado del tratamiento solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó los daños, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno de ellos será considerado responsable de la totalidad de los daños para asegurar que tú recibas una indemnización efectiva.[RGPD-art-82 §4]
> 
> Si uno de los responsables paga la indemnización total por el perjuicio, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para ejercer este derecho a indemnización, deberás presentar las acciones judiciales ante los tribunales competentes del Estado miembro que se indica en el artículo 79, apartado 2.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Esperados: LOPDGDD-art-7, RGPD-art-8 · en la búsqueda: sí · citado: sí · 20.1 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos personales en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la regla general del Reglamento General de Protección de Datos (RGPD), que establece inicialmente una edad de 16 años para que el consentimiento sea válido sin intervención de los padres[RGPD-art-8 §1]. Sin embargo, el RGPD permite que cada país establezca una edad menor, siempre que no sea inferior a los 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, en nuestro país se ha fijado la edad de 14 años como el límite para que el menor actúe por sí mismo[LOPDGDD-art-7 §1]. Si el menor tiene menos de 14 años, el tratamiento de sus datos solo será legal si el consentimiento lo otorga el titular de la patria potestad o tutela[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Esperados: LOPDGDD-art-87 · en la búsqueda: sí · citado: sí · 22.2 s

> Tu empleador puede acceder a los contenidos derivados del uso de los medios digitales que te ha facilitado, pero únicamente con dos objetivos específicos: controlar el cumplimiento de tus obligaciones laborales o estatutarias y garantizar la integridad de los dispositivos[LOPDGDD-art-87 §2].
> 
> Sin embargo, para que este acceso sea legal, la empresa debe establecer criterios de uso de los dispositivos que respeten tu intimidad y se ajusten a los estándares mínimos de protección y a los derechos constitucionales y legales[LOPDGDD-art-87 §3]. Además, en la elaboración de estos criterios debe participar la representación de los trabajadores[LOPDGDD-art-87 §3].
> 
> Si la empresa permite que utilices los dispositivos para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo determinar en qué períodos puedes usarlos para fines personales[LOPDGDD-art-87 §4]. Finalmente, tú tienes derecho a ser informado sobre estos criterios de utilización[LOPDGDD-art-87 §5].

### ¿Es legal poner cámaras para vigilar a los empleados?

Esperados: LOPDGDD-art-89 · en la búsqueda: sí · citado: sí · 29.1 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan condiciones específicas. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el Estatuto de los Trabajadores y en la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites inherentes[LOPDGDD-art-89 §1].
> 
> Para que este tratamiento sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma expresa, clara y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el tratamiento de datos personales obtenidos por cámaras y videocámaras por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la ley[LOPDGDD-art-22 §12].
> 
> Sin embargo, existen prohibiciones y límites estrictos. Por ejemplo, nunca se permite la instalación de sistemas de videovigilancia en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Asimismo, la captación de imágenes en la vía pública solo es permitida en la medida en que resulte imprescindible para preservar la seguridad de las personas y bienes[LOPDGDD-art-22 §2].
> 
> En cuanto a la conservación de los datos, los registros deben suprimirse en un plazo máximo de un mes, a menos que sea necesario conservarlos para acreditar la comisión de actos que atenten contra la integridad de personas, bienes o instalaciones[LOPDGDD-art-22 §4]. En ese caso especial, las imágenes deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se conozca su existencia[LOPDGDD-art-22 §4].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Esperados: LOPDGDD-art-88 · en la búsqueda: sí · citado: sí · 30.4 s

> No, no pueden obligarte a contestar mensajes de trabajo fuera de tu horario laboral. Tienes derecho a la desconexión digital para asegurar que se respete tu tiempo de descanso, permisos y vacaciones, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá del tipo de relación laboral y se decidirá mediante la negociación colectiva o, si no existe, mediante un acuerdo entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2].
> 
> Para garantizar este derecho, el empleador debe crear una política interna dirigida a todos los trabajadores, incluso a los directivos. Esta política debe definir cómo se ejerce la desconexión y establecer acciones de formación para evitar la fatiga informática por el uso de herramientas tecnológicas[LOPDGDD-art-88 §3]. Esta protección se mantiene incluso si trabajas a distancia o si usas herramientas de la empresa en tu domicilio[LOPDGDD-art-88 §3].
> 
> Además, la ley española permite que los Estados miembros establezcan normas más específicas para proteger los derechos de los trabajadores en el ámbito laboral, como la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben incluir medidas para proteger la dignidad humana y los derechos fundamentales, prestando especial atención a la transparencia y a los sistemas de supervisión en el trabajo[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Esperados: LOPDGDD-art-3 · en la búsqueda: sí · citado: sí · 29.7 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, y también su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida lo prohibió expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, no podrán acceder a los datos, aunque los herederos mantienen su derecho a acceder a los datos de carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si su padre designó específicamente a personas o instituciones para esta tarea, estas podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de personas con discapacidad, estas facultades también pueden ser ejercidas por quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades se incluyan en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Además, si se trata de contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas legitimadas pueden dar instrucciones sobre el uso, destino o supresión de dichos contenidos[LOPDGDD-art-96 §2]. Estas personas también pueden decidir sobre el mantenimiento o la eliminación de los perfiles en redes sociales, a menos que el fallecido haya dejado instrucciones específicas sobre esta cuestión[LOPDGDD-art-96 §7].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Esperados: LOPDGDD-art-90 · en la búsqueda: sí · citado: sí · 20.7 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-90 §1].
> 
> Para que esto sea válido, la empresa tiene la obligación de informarte de forma previa, clara e inequívoca sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Esperados: LOPDGDD-art-22 · en la búsqueda: sí · citado: sí · 36.2 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para demostrar la comisión de actos que atenten contra la integridad de personas, bienes o instalaciones, se podrán guardar por más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que existen[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Esperados: LOPDGDD-art-23 · en la búsqueda: sí · citado: sí · 27.4 s

> Para dejar de recibir publicidad de empresas con las que no tienes relación, puedes ejercer tu derecho de oposición al tratamiento de tus datos para fines de mercadotecnia directa[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho, la empresa está obligada a dejar de tratar tus datos para esos fines[RGPD-art-21 §3].
> 
> La ley española facilita este proceso mediante sistemas de exclusión publicitaria[LOPDGDD-art-23 §1]. Estos sistemas permiten que las personas manifiesten su negativa a recibir comunicaciones comerciales[LOPDGDD-art-23 §1]. Las empresas que quieran realizar publicidad directa deben consultar estos sistemas antes de actuar para excluir a quienes hayan manifestado su oposición[LOPDGDD-art-23 §6].
> 
> Si una empresa te contacta y manifiestas que no quieres recibir más publicidad, esta debe informarte sobre los sistemas de exclusión existentes y cómo puedes incorporarte a ellos[LOPDGDD-art-23 §5]. No es necesario consultar estos sistemas si ya has dado tu consentimiento previo para recibir esa comunicación específica[LOPDGDD-art-23 §7].
> 
> Además, el derecho de oposición debe ser informado claramente y de forma destacada en el momento de la primera comunicación con el interesado[RGPD-art-21 §4].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Esperados: LOPDGDD-art-24 · en la búsqueda: sí · citado: sí · 23.4 s

> Los tratamientos de datos personales que sean necesarios para garantizar la protección de las personas que informen sobre infracciones normativas son lícitos[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo que establece el Reglamento (UE) 2016/679 (RGPD), a lo que indica la ley española (LOPDGDD) y a la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Esperados: LOPDGDD-art-72 · en la búsqueda: sí · citado: sí · 60.2 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, la normativa establece que las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Esperados: LOPDGDD-art-93, RGPD-art-17 · en la búsqueda: sí · citado: sí · 27.3 s

> Tienes derecho a que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. Esto se debe tener en cuenta considerando los fines para los que se recogieron los datos, el tiempo pasado y el interés público de la información[LOPDGDD-art-93 §1].
> 
> También puedes solicitar la eliminación si las circunstancias personales que alegues demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces por parte del servicio de búsqueda[LOPDGDD-art-93 §2].
> 
> Es importante saber que este derecho existe incluso si la conservación de la información en el sitio web original es legal y no se ha borrado de allí[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impide que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la retención de tus datos infringe la normativa[RGPD-cons-65 §1]. Esto incluye la supresión de datos cuando ya no sean necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. El Reglamento destaca que este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, pudiendo ejercerlo incluso cuando ya seas mayor[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede seguir siendo legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de investigación y archivo[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Esperados: LOPDGDD-art-32 · en la búsqueda: no · citado: no · 20.5 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No es obligatorio destruir los datos cuando exista una obligación legal de conservarlos; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otro lado, el encargado del tratamiento tiene la posibilidad de conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
> 
> Los apartados proporcionados no indican qué sucede específicamente con los datos una vez que el interesado ha ejercido su derecho de rectificación o supresión, sino que se centran en la gestión de los datos entre el responsable y el encargado o en las obligaciones de conservación legal.
