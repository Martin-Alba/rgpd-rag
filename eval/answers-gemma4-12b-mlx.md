# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `fallback`. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 32 / 0 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 307 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 3 |
| · “not enough” | 0% |
| · answered without it (may mislead) | 1 |
| Agent used / found a rule | 3 / 3 |
| Total time, median / max | 26.9 s / 59.2 s |
| Context check, median | 10.4 s |
| Agent, median | 11.3 s |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 32.0 s

> Un dato personal es cualquier información sobre una persona física que pueda ser identificada o identificada de forma directa o indirecta[RGPD-art-4 §2]. Para saber si una persona es identificable, se deben tener en cuenta todos los medios que el responsable del tratamiento o cualquier otra persona puedan usar razonablemente, como la singularización[RGPD-cons-26 §1].
> 
> Para determinar si existe una probabilidad razonable de que se utilicen medios para identificar a una persona, se consideran factores objetivos como el tiempo y los costes necesarios, teniendo en cuenta la tecnología disponible en el momento y los avances tecnológicos[RGPD-cons-26 §1].
> 
> Por el contrario, los principios de protección de datos no se aplican a la información anónima, que es aquella que no guarda relación con una persona identificada o identificable, o que ha sido convertida en anónima de forma que el interesado deje de serlo[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 23.8 s

> Cualquier empresa que trate datos personales debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas físicas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-cons-39 §1][RGPD-art-5 §2].
> 
> Los datos deben recogerse con fines específicos, explícitos y legítimos, y no pueden usarse después para fines incompatibles con los originales[RGPD-art-5 §3]. Además, la empresa debe aplicar el principio de minimización, asegurándose de que los datos sean adecuados, pertinentes y limitados estrictamente a lo necesario para los fines previstos[RGPD-art-5 §4][RGPD-cons-39 §1].
> 
> Es obligatorio garantizar la exactitud de los datos, adoptando medidas para rectificar o suprimir sin demora cualquier información inexacta[RGPD-art-5 §5][RGPD-cons-39 §1]. Asimismo, la empresa debe respetar la limitación del plazo de conservación, manteniendo los datos solo durante el tiempo necesario y estableciendo plazos de supresión o revisión periódica[RGPD-art-5 §6][RGPD-cons-39 §1].
> 
> La seguridad y confidencialidad son fundamentales, por lo que se deben aplicar medidas técnicas y organizativas para evitar el acceso no autorizado, la pérdida o el daño accidental de los datos[RGPD-art-5 §7][RGPD-cons-39 §1]. La empresa es responsable de cumplir estos principios y debe ser capaz de demostrarlo[RGPD-art-5 §8].
> 
> Finalmente, la empresa debe integrar la protección de datos desde el diseño y por defecto, adoptando políticas internas que reduzcan el tratamiento de datos al mínimo, utilicen seudonimización y garanticen la transparencia[RGPD-cons-78 §1]. Estos principios se aplican a cualquier información relativa a una persona identificada o identificable, incluyendo los datos seudonimizados[RGPD-cons-26 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: yes · 47.4 s

Initial answer discarded: it only cited recitals.

Agent:
- `buscar` consulta: bases de legitimación tratamiento de datos → RGPD-cons-40, RGPD-art-6, RGPD-cons-47, LOPDGDD-art-8, LOPDGDD-art-19, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → RGPD-art-6, LOPDGDD-art-8
- `terminar` articulos: ['RGPD-art-6', 'LOPDGDD-art-8'], regla: RGPD-art-6.1 → regla: RGPD-art-6.1

> El tratamiento de datos personales es legal sin necesidad de consentimiento cuando se cumpla alguna de las condiciones establecidas en el Reglamento General de Protección de Datos. Estas incluyen que el tratamiento sea necesario para ejecutar un contrato o medidas precontractuales[RGPD-art-6 §3], para cumplir con una obligación legal que afecte al responsable[RGPD-art-6 §4], para proteger intereses vitales de la persona o de terceros[RGPD-art-6 §5], para cumplir una misión de interés público o ejercer poderes públicos[RGPD-art-6 §6], o por la satisfacción de intereses legítimos del responsable o de un tercero, siempre que estos no prevalezcan sobre los derechos y libertades del interesado[RGPD-art-6 §7].
> 
> En el caso de las obligaciones legales, el RGPD exige que el tratamiento se base en el Derecho de la Unión o de los Estados miembros[RGPD-art-6 §11][RGPD-art-6 §12]. La LOPDGDD aclara y especifica que esto debe basarse en una norma con rango de ley, la cual puede determinar las condiciones generales, los tipos de datos y las cesiones de información, pudiendo incluso imponer medidas de seguridad adicionales[LOPDGDD-art-8 §1].
> 
> Para el tratamiento basado en misiones de interés público o poderes públicos, el RGPD señala que la base jurídica debe ser el Derecho de la Unión o de los Estados miembros[RGPD-art-6 §11][RGPD-art-6 §12]. La LOPDGDD concreta que, en este caso específico, el tratamiento debe derivar obligatoriamente de una competencia atribuida por una norma con rango de ley[LOPDGDD-art-8 §2].

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 22.8 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario se haya echado atrás no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, la ley exige que retirar el consentimiento sea tan fácil como darlo[RGPD-art-7 §3].
> 
> También existe el derecho a que los datos dejen de tratarse si el usuario retira su consentimiento o se opone al tratamiento[RGPD-cons-65 §1]. No obstante, la retención de los datos podría seguir siendo legal si es necesaria para cumplir con una obligación legal, para el ejercicio de la libertad de expresión o para fines de interés público como la salud pública o la investigación científica[RGPD-cons-65 §1].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: yes · 50.8 s

Agent:
- `buscar` consulta: categorías especiales de datos salud → RGPD-cons-53, RGPD-cons-54, RGPD-art-9, RGPD-cons-52, LOPDGDD-da-17, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-9', 'LOPDGDD-da-17'] → RGPD-art-9, LOPDGDD-da-17
- `terminar` articulos: ['RGPD-art-9', 'LOPDGDD-da-17'], regla: RGPD-art-9.1, RGPD-art-9.2, LOPDGDD-da-17.1 → regla: RGPD-art-9.1, RGPD-art-9.2, LOPDGDD-da-17.1

> Por regla general, está prohibido tratar datos personales que revelen el estado de salud de una persona[RGPD-art-9 §1]. Sin embargo, esta prohibición no se aplica si el usuario da su consentimiento explícito para que la aplicación trate esos datos con fines específicos[RGPD-art-9 §3].
> 
> También es posible guardar estos datos si el tratamiento es necesario para fines de medicina preventiva, laboral, diagnóstico médico o para la gestión de servicios de asistencia sanitaria y social, siempre que se haga sobre la base de una ley de la Unión o de los Estados miembros o mediante un contrato con un profesional sanitario[RGPD-art-9 §10]. Además, el tratamiento es permitido si es necesario por razones de interés público en el ámbito de la salud pública, como la protección frente a amenazas transfronterizas graves[RGPD-art-9 §11].
> 
> En el caso de que el tratamiento sea realizado por un profesional sujeto a la obligación de secreto profesional, o bajo su responsabilidad, se permite el tratamiento de datos de salud para los fines de medicina preventiva o laboral[RGPD-art-9 §13].
> 
> La normativa española (LOPDGDD) aclara que los tratamientos de datos de salud y genéticos están amparados por las excepciones de interés público, medicina preventiva y fines de investigación que establece el Reglamento[LOPDGDD-da-17 §1]. Esto incluye específicamente los tratamientos regulados por leyes españolas como la General de Sanidad, la de Prevención de Riesgos Laborales o la de Investigación Biomédica[LOPDGDD-da-17 §2][LOPDGDD-da-17 §3][LOPDGDD-da-17 §7].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 34.8 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle en ese mismo momento información detallada sobre quién es el responsable del tratamiento y cómo contactar con él o con su representante[RGPD-art-13 §2]. También debes indicar los datos de contacto del delegado de protección de datos, si existe[RGPD-art-13 §3].
> 
> Es obligatorio informar sobre los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4]. Si el tratamiento se basa en intereses legítimos, debes especificar cuáles son[RGPD-art-13 §5]. Además, debes comunicar quiénes son los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6] y, si vas a transferir datos a un tercer país u organización internacional, debes informar sobre esa intención, la existencia de decisiones de adecuación o las garantías aplicables[RGPD-art-13 §7].
> 
> Para garantizar un tratamiento transparente, debes informar sobre el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. El cliente debe conocer sus derechos a acceder, rectificar, suprimir, limitar el tratamiento, oponerse y a la portabilidad de sus datos[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11]. También debe conocerse el derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la entrega de datos es obligatoria por ley o contrato, debes informar si el cliente está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-art-13 §13]. Finalmente, si existen decisiones automatizadas o perfiles, debes informar sobre la lógica aplicada y las consecuencias previstas para el interesado[RGPD-art-13 §14].
> 
> Si en el futuro planeas usar esos datos para un fin distinto al original, debes informar sobre ese nuevo objetivo antes de hacerlo[RGPD-art-13 §15]. El principio de transparencia exige que esta información sea necesaria según el contexto y circunstancias específicas[RGPD-cons-60 §1].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 35.9 s

> La empresa tiene un plazo de un mes para responder a tu solicitud a partir de que la recibe[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede ampliarse otros dos meses en casos necesarios, teniendo en cuenta la complejidad y el número de solicitudes que tenga la empresa[RGPD-art-12 §3]. Si la empresa decide ampliar el plazo, debe informarte en el plazo de un mes desde que recibió tu solicitud, explicando los motivos de la demora[RGPD-art-12 §3].
> 
> Si la empresa no da curso a tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes desde la recepción de la misma, indicando las razones por las que no actúa y la posibilidad de presentar una reclamación ante una autoridad de control o ejercer acciones judiciales[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 39.4 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron[RGPD-art-17 §2]. También puedes pedir que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Además, tienes derecho a que se supriman los datos cuando se cumpla una obligación legal de la Unión o de los Estados miembros[RGPD-art-17 §6] o cuando se hayan obtenido en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7].
> 
> Sin embargo, no puedes exigir el borrado en todos los casos. El derecho de supresión no se aplica si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación científica, o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el contexto de redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1] y también aquellos que terceros hayan publicado sobre ti si son inadecuados, inexactos, no pertinentes, excesivos o han quedado desactualizados por el tiempo[LOPDGDD-art-94 §2]. Si tus derechos prevalecen sobre el mantenimiento de esos datos, también puedes solicitar su supresión[LOPDGDD-art-94 §3]. Si eres menor de edad, el prestador debe borrar tus datos sin demora por tu simple solicitud[LOPDGDD-art-94 §5].
> 
> La normativa española aclara que el derecho a la supresión de datos por terceros en redes sociales no incluye los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4]. Asimismo, si se trata de motores de búsqueda, tienes derecho a que eliminen de los resultados de búsqueda los enlaces que contengan información tuya que sea inadecuada o excesiva[LOPDGDD-art-93 §1], incluso si la información sigue siendo legal en el sitio web original[LOPDGDD-art-93 §3].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 24.2 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y de lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a transmitirlos a otra empresa sin que la que te los dio pueda impedir esta acción[RGPD-art-20 §1].
> 
> Este derecho se aplica siempre que el tratamiento de tus datos se base en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1], y que se realice por medios automatizados[RGPD-art-20 §3][RGPD-cons-68 §1].
> 
> Si es técnicamente posible, tienes derecho a que los datos se transmitan directamente de una empresa a otra[RGPD-art-20 §4][RGPD-cons-68 §1].
> 
> Es importante que sepas que este derecho no se aplica si el tratamiento de los datos es necesario para cumplir una misión de interés público, para el ejercicio de poderes públicos o para cumplir una obligación legal[RGPD-art-20 §5][RGPD-cons-68 §1]. Además, el ejercicio de este derecho no puede perjudicar los derechos y libertades de otras personas[RGPD-art-20 §6][RGPD-cons-68 §1].
> 
> Este derecho a la portabilidad no sustituye ni afecta a tu derecho a que se supriman tus datos[RGPD-art-20 §5], aunque el texto aclara que no debe implicar la supresión de datos que sean necesarios para la ejecución de un contrato durante el tiempo que sean necesarios para ello[RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22, LOPDGDD-art-18 · in the search: yes · cited: yes · 32.8 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1].
> 
> Sin embargo, esta protección no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento[RGPD-art-22 §3], si está autorizada por el Derecho de la Unión o de los Estados miembros[RGPD-art-22 §4] o si has dado tu consentimiento explícito[RGPD-art-22 §5].
> 
> En estos casos permitidos, el responsable del tratamiento debe garantizar que puedes recibir intervención humana, expresar tu punto de vista e impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir garantías como la información específica y el derecho a recibir una explicación de la decisión tomada[RGPD-cons-71 §1].
> 
> Es importante destacar que estas decisiones no pueden basarse en categorías especiales de datos (como salud o religión) a menos que se cumplan condiciones muy específicas y se tomen medidas de protección adecuadas[RGPD-art-22 §7]. Asimismo, el responsable debe usar procedimientos estadísticos adecuados para evitar errores o efectos discriminatorios[RGPD-cons-71 §2].
> 
> En cuanto a los sistemas de información crediticia en España, la ley permite la inclusión de datos por incumplimiento de obligaciones financieras bajo condiciones estrictas, como que la deuda sea cierta y exigible[LOPDGDD-art-20 §1][LOPDGDD-art-20 §3]. No obstante, la presunción de legalidad no se aplica si la entidad utiliza información adicional para realizar un perfilado del deudor mediante técnicas de calificación crediticia[LOPDGDD-art-20 §12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 20.8 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas desde el momento en que se determinan los medios de tratamiento y durante el propio tratamiento[RGPD-art-25 §1]. El objetivo es garantizar que se cumplan los principios de protección de datos, como la minimización de datos y la seudonimización, para proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Esto implica que el sistema debe estar configurado por defecto para que solo se traten los datos estrictamente necesarios para cada fin específico[RGPD-art-25 §2]. Estas medidas deben controlar la cantidad de datos recogidos, cuánto tiempo se conservan y quién puede acceder a ellos, asegurando que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Para lograr esto, el responsable debe adoptar políticas internas y medidas que aseguren la protección desde el diseño y por defecto[RGPD-cons-78 §1]. Estas acciones pueden incluir reducir al máximo el tratamiento de datos, seudonimizar la información lo antes posible, dar transparencia a las funciones del tratamiento y permitir que los interesados supervisen cómo se usan sus datos[RGPD-cons-78 §1]. Además, se debe fomentar que los productores de aplicaciones y servicios tengan en cuenta el derecho a la protección de datos al desarrollar sus productos, asegurando que los responsables y encargados puedan cumplir con sus obligaciones[RGPD-cons-78 §1].
> 
> Este enfoque busca garantizar un marco sólido y coherente que permita a las personas tener el control de sus propios datos personales[RGPD-cons-7 §1]. El reglamento busca respetar las libertades y derechos fundamentales de las personas, independientemente de su nacionalidad o residencia[RGPD-cons-2 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 31.1 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe ser por escrito o en formato electrónico y debe vincularlo legalmente respecto de usted[RGPD-art-28 §18][RGPD-art-28 §3].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas, incluyendo las transferencias a terceros países o internacionales, a menos que la ley le obligue a lo contrario[RGPD-art-28 §4].
> 
> El proveedor debe garantizar que las personas autorizadas para tratar los datos se comprometan a mantener la confidencialidad[RGPD-art-28 §5]. También debe comprometerse a adoptar todas las medidas técnicas y organizativas necesarias para la seguridad de los datos[RGPD-art-28 §6] y a respetar las condiciones para contratar a otros subencargados[RGPD-art-28 §7].
> 
> Para ayudarle a cumplir con sus obligaciones, el proveedor debe asistirle para responder a las solicitudes de los interesados sobre sus derechos y ayudarle a garantizar el cumplimiento de las medidas de seguridad y de notificación de brechas[RGPD-art-28 §8][RGPD-art-28 §9]. Al finalizar el servicio, el proveedor debe devolverle o borrar los datos según usted decida, eliminando también sus copias, salvo que la ley exija conservarlos[RGPD-art-28 §10].
> 
> Finalmente, el proveedor debe poner a su disposición toda la información necesaria para demostrar que cumple con estas obligaciones y permitirle realizar auditorías o inspecciones[RGPD-art-28 §11]. Si el proveedor detecta que una de sus instrucciones infringe el Reglamento o las leyes de protección de datos, debe informárselo de inmediato[RGPD-art-28 §12].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 24.5 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española refuerza esta obligación indicando que el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias que marca el Reglamento[LOPDGDD-art-31 §1][LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio, añadido o supresión que hagas en este registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de llevar el registro no se aplica a empresas o asociaciones que tengan menos de 250 empleados, a menos que el tratamiento no sea ocasional, implique un riesgo para los derechos de las personas o incluya categorías especiales de datos[RGPD-art-30 §5].
> 
> Para que el tratamiento sea correcto, debes cumplir con el principio de transparencia, lo que implica que los fines del tratamiento deben ser específicos, legítimos y estar determinados en el momento de la recogida de los datos[RGPD-cons-39 §1]. Además, debes garantizar que los datos sean adecuados y pertinentes, limitándolos estrictamente a lo necesario y estableciendo plazos para su supresión o revisión[RGPD-cons-39 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 26.9 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación no se puede realizar en las 72 horas indicadas, se debe informar de los motivos de la demora[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esto debe hacerse para que la persona pueda tomar las precauciones necesarias, indicando la naturaleza de la violación y las recomendaciones para mitigar los efectos negativos[RGPD-cons-86 §1].
> 
> El responsable debe documentar cualquier violación de la seguridad, incluyendo los hechos, efectos y medidas correctivas adoptadas[RGPD-art-33 §9]. Asimismo, se debe verificar que se han aplicado las medidas tecnológicas y organizativas adecuadas para detectar la violación y comunicar la noticia rápidamente[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 22.1 s

> Sí, es obligatorio comunicar la violación de la seguridad a las personas afectadas cuando sea probable que esta suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, describiendo la naturaleza de la violación y proporcionando información sobre el contacto del delegado de protección de datos, las posibles consecuencias de la brecha y las medidas adoptadas para solucionarla o mitigar sus efectos[RGPD-art-34 §2][RGPD-cons-86 §1].
> 
> Sin embargo, no será necesario avisar a los interesados en tres casos específicos: si se aplicaron medidas de protección técnicas y organizativas adecuadas (como el cifrado) que hicieron los datos ininteligibles para terceros[RGPD-art-34 §4], si se tomaron medidas posteriores que garantizan que el riesgo ya no se vaya a materializar[RGPD-art-34 §5], o si comunicar la violación supusiera un esfuerzo desproporcionado, en cuyo caso se deberá optar por una comunicación pública o medida equivalente[RGPD-art-34 §6].
> 
> Es importante tener en cuenta que la autoridad de control puede exigir la comunicación al interesado si considera que existe un alto riesgo, incluso si el responsable no lo ha hecho voluntariamente[RGPD-art-34 §7]. Además, la notificación debe considerar la gravedad de la violación y sus efectos adversos para determinar la rapidez con la que debe realizarse[RGPD-cons-87 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35, LOPDGDD-art-28 · in the search: yes · cited: yes · 24.9 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, suponga un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la gravedad y probabilidad del riesgo considerando el contexto y los fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir una descripción de las operaciones previstas, un análisis de su necesidad y proporcionalidad, y una valoración de los riesgos para los interesados[RGPD-art-35 §10][RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. También es necesario identificar las medidas, garantías y mecanismos de seguridad para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> Además, el responsable debe evaluar los riesgos inherentes para garantizar la seguridad y evitar infracciones, considerando factores como el estado de la técnica y el coste de aplicación de las medidas de seguridad[RGPD-cons-83 §1]. En este proceso, se debe solicitar el asesoramiento del delegado de protección de datos si este ha sido nombrado[RGPD-art-35 §2].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 42.0 s

> Las empresas que están obligadas a designar un delegado de protección de datos son aquellas que cumplen con los supuestos previstos en el artículo 37.1 del Reglamento (UE) 2016/679[LOPDGDD-art-34 §1][RGPD-art-37 §1]. Estos supuestos incluyen cuando el tratamiento lo realiza una autoridad u organismo público (excepto los tribunales en funciones judiciales), o cuando las actividades principales del responsable o encargado consistan en operaciones de tratamiento que requieran una observación habitual y sistemática de interesados a gran escala[RGPD-art-37 §2][RGPD-art-37 §3], o bien cuando se trate de un tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §4].
> 
> Además, la ley española establece que la designación es obligatoria en todos los casos en que se trate de las siguientes entidades: los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes que ofrezcan enseñanzas en los niveles legales, así como las universidades públicas y privadas[LOPDGDD-art-34 §3]. También están obligadas las entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten habitualmente y sistemáticamente datos personales a gran escala[LOPDGDD-art-34 §4], y los prestadores de servicios de la sociedad de la información que elaboren a gran escala perfiles de los usuarios[LOPDGDD-art-34 §5].
> 
> La obligación se extiende a las entidades incluidas en la Ley 10/2014 de ordenación, supervisión y solvencia de entidades de crédito[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], y las empresas de servicios de inversión reguladas por la legislación del Mercado de Valores[LOPDGDD-art-34 §9]. También deben designarlo los distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], y las entidades responsables de ficheros comunes para la evaluación de la solvencia patrimonial y crédito o para la gestión y prevención del fraude, incluyendo los regulados por la legislación de prevención del blanqueo de capitales[LOPDGDD-art-34 §11].
> 
> Otras entidades obligadas son las que desarrollen actividades de publicidad y prospección comercial (incluyendo investigación de mercados) cuando realicen tratamientos basados en preferencias o elaboración de perfiles[LOPDGDD-art-34 §12], los centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos a través de canales electrónicos, informáticos, telemáticos e interactivos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas cuando traten datos de menores de edad[LOPDGDD-art-34 §18].
> 
> Es importante notar que, mientras el RGPD establece los criterios generales de obligatoriedad basados en la naturaleza de la actividad y el volumen de datos, la LOPDGDD amplía y concreta esta obligación incluyendo específicamente a sectores como el educativo, el financiero, el de energía, el de salud y el de seguridad privada.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: yes · 31.4 s

Agent:
- `buscar` consulta: transferencia internacional de datos terceros países → RGPD-cons-101, LOPDGDD-da-13, RGPD-cons-102, RGPD-art-45, RGPD-cons-115, LOPDGDD-art-40
- `leer` ids: ['RGPD-art-45', 'LOPDGDD-art-40'] → RGPD-art-45, LOPDGDD-art-40
- `terminar` articulos: ['RGPD-art-45', 'LOPDGDD-art-40'], regla: RGPD-art-45.1 → regla: RGPD-art-45.1

> Puedes realizar una transferencia de datos personales a un tercer país, como Estados Unidos, siempre que la Comisión haya determinado que ese país garantiza un nivel de protección adecuado[RGPD-art-45 §1]. En este caso, no necesitarías pedir ninguna autorización específica para realizar la transferencia[RGPD-art-45 §1].
> 
> Para decidir si un país es adecuado, la Comisión analiza factores como el Estado de Derecho, el respeto a los derechos humanos, la legislación vigente sobre seguridad y protección de datos, y si los ciudadanos tienen recursos legales efectivos[RGPD-art-45 §3]. También evalúa si existe una autoridad de control independiente con poder de ejecución y si el país ha asumido compromisos internacionales en materia de protección de datos[RGPD-art-45 §4][RGPD-art-45 §5].
> 
> La Comisión publica una lista oficial de los países, territorios o sectores que cumplen con estos requisitos en el Diario Oficial de la Unión Europea y en su página web[RGPD-art-45 §12]. Además, la Comisión supervisa continuamente esta situación y puede retirar la decisión de adecuación si el nivel de protección deja de ser suficiente[RGPD-art-45 §7][RGPD-art-45 §8].
> 
> Por otro lado, la normativa española establece que estas transferencias deben cumplir con el Reglamento (UE) 2016/679 (RGPD), la Ley Orgánica de Protección de Datos y Garantías de los Derechos Digitales (LOPDGDD), así como las normas de desarrollo y circulares de la Agencia Española de Protección de Datos[LOPDGDD-art-40 §1]. Es obligatorio que el tratamiento de los datos durante la transferencia cumpla con los principios de protección de datos establecidos en estas normas[LOPDGDD-art-40 §2].
> 
> Los apartados proporcionados no indican si Estados Unidos está actualmente en esa lista de países con nivel de protección adecuado, por lo que deberías consultar la lista oficial mencionada en el RGPD-art-45.12 para confirmar la situación actual de ese país.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 51.7 s

> Las multas administrativas se determinan en función de las circunstancias de cada caso individual[RGPD-art-83 §2]. Para decidir la cuantía, la autoridad de control debe tener en cuenta factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para paliar los daños, el grado de responsabilidad del responsable o encargado, las infracciones anteriores, el grado de cooperación con la autoridad, las categorías de datos afectados, la forma en que la autoridad tuvo conocimiento de la infracción y la adhesión a códigos de conducta o mecanismos de certificación[RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §12][RGPD-art-83 §13]. También se consideran si se cumplieron medidas ordenadas previamente y cualquier otro factor agravante o atenuante, como los beneficios financieros obtenidos o las pérdidas evitadas[RGPD-art-83 §11][RGPD-art-83 §13].
> 
> Para ciertas infracciones, la multa puede ser de hasta 10.000.000 de euros o, en el caso de empresas, hasta el 2% del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §15]. Estas incluyen las obligaciones del responsable y del encargado, las de los organismos de certificación y las de la autoridad de control[RGPD-art-83 §16][RGPD-art-83 §17][RGPD-art-83 §18].
> 
> Para otras infracciones, la multa puede alcanzar los 20.000.000 de euros o, para empresas, hasta el 4% del volumen de negocio total anual global del ejercicio anterior, optándose por la mayor cuantía[RGPD-art-83 §19]. Esto incluye los principios básicos de tratamiento, los derechos de los interesados, las transferencias internacionales de datos, cualquier obligación del Derecho de los Estados miembros y el incumplimiento de resoluciones de la autoridad de control[RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §23][RGPD-art-83 §24]. El incumplimiento de las resoluciones de la autoridad de control se sanciona específicamente bajo este tramo de 20 millones de euros o el 4% del volumen de negocio[RGPD-art-83 §25].
> 
> La ley española (LOPDGDD) establece que estas sanciones se aplicarán siguiendo los criterios de graduación del Reglamento[LOPDGDD-art-76 §1]. Además, la normativa española añade que se podrán tener en cuenta factores adicionales como el carácter continuado de la infracción, la vinculación de la actividad del infractor con el tratamiento de datos, los beneficios obtenidos por la infracción, la posibilidad de que la conducta del afectado indujera a la infracción, la existencia de procesos de fusión posteriores, la afectación a menores, la falta de delegado de protección de datos (cuando no sea obligatorio) y el uso voluntario de mecanismos de resolución alternativa de conflictos[LOPDGDD-art-76 §2][LOPDGDD-art-76 §3][LOPDGDD-art-76 §4][LOPDGDD-art-76 §5][LOPDGDD-art-76 §6][LOPDGDD-art-76 §7][LOPDGDD-art-76 §8][LOPDGDD-art-76 §9][LOPDGDD-art-76 §10].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 24.6 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que resulten de una infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, si la empresa actúa como encargada del tratamiento, solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó el daño, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno de ellos será considerado responsable de la totalidad de los daños para asegurar que tú recibas una indemnización efectiva.[RGPD-art-82 §4]
> 
> En el caso de que varios responsables sean responsables del daño, si uno de ellos paga la indemnización completa, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para ejercer este derecho a indemnización, deberás presentar las acciones judiciales ante los tribunales competentes según la normativa del Estado miembro.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 19.2 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos personales en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la regla general del Reglamento General de Protección de Datos (RGPD), que establece inicialmente una edad de 16 años para que el consentimiento sea válido sin intervención de los padres[RGPD-art-8 §1]. Sin embargo, el RGPD permite que cada país fije una edad menor, siempre que no sea inferior a los 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, en nuestro país, el límite legal para que un menor actúe por sí mismo es de 14 años[LOPDGDD-art-7 §1]. Si el menor tiene menos de esa edad, el consentimiento debe ser otorgado o autorizado por el titular de la patria potestad o tutela[RGPD-art-8 §1][LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 21.7 s

> Tu empleador puede acceder a los contenidos de los medios digitales que te proporciona para el trabajo, pero solo con el fin de controlar el cumplimiento de tus obligaciones laborales o estatutarias y para asegurar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Los trabajadores tienen derecho a la protección de su intimidad en el uso de estos dispositivos[LOPDGDD-art-87 §1]. Por ello, la empresa debe establecer criterios de uso que respeten los estándares mínimos de protección de tu intimidad, basándose en los usos sociales y los derechos legales, y en la elaboración de estas normas deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3].
> 
> Si la empresa permite que uses el dispositivo para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como determinar qué períodos puedes usar el equipo para asuntos personales[LOPDGDD-art-87 §4]. Además, la empresa tiene la obligación de informarte sobre estos criterios de utilización[LOPDGDD-art-87 §5].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 28.0 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan condiciones específicas. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el Estatuto de los Trabajadores y en la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites inherentes[LOPDGDD-art-89 §1].
> 
> Para que esta vigilancia sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma expresa, clara y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el tratamiento de imágenes por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la ley[LOPDGDD-art-22 §12].
> 
> Sin embargo, existen prohibiciones y límites estrictos. Por ejemplo, nunca se permite la instalación de sistemas de videovigilancia en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Asimismo, si la finalidad es preservar la seguridad de personas y bienes, solo se podrán captar imágenes de la vía pública en la medida en que sea imprescindible para esa finalidad[LOPDGDD-art-22 §2].
> 
> En cuanto a la conservación de los datos, los registros deben suprimirse en un plazo máximo de un mes, a menos que sea necesario conservarlos para acreditar la comisión de actos que atenten contra la integridad de personas, bienes o instalaciones[LOPDGDD-art-22 §4]. En ese caso especial, las imágenes deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas tras conocer su existencia[LOPDGDD-art-22 §4].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 27.0 s

> No, no pueden obligarte a contestar mensajes del trabajo fuera de tu horario laboral. Tienes derecho a la desconexión digital para garantizar que se respete tu tiempo de descanso, permisos y vacaciones, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá de la naturaleza de tu relación laboral y se ajustará a lo que se acuerde en la negociación colectiva o entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2]. Además, la empresa debe crear una política interna que defina cómo se aplica este derecho y que incluya medidas para evitar la fatiga informática por el uso de herramientas tecnológicas[LOPDGDD-art-88 §3].
> 
> Esta protección se aplica incluso si trabajas a distancia o si utilizas herramientas tecnológicas en tu domicilio para fines laborales[LOPDGDD-art-88 §3].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 29.0 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, y también su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, la prohibición no afectará al derecho de los herederos a acceder a los datos que formen parte del caudal relicto[LOPDGDD-art-3 §2].
> 
> Si el fallecido designó específicamente a personas o instituciones para estas tareas, estas podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de fallecimiento de menores, estas facultades pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5]. Si se trata de personas con discapacidad, también pueden ejercer estas facultades quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades estén incluidas en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Además, si se trata de contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas vinculadas por razones familiares o de hecho y los herederos pueden solicitar el acceso y dar instrucciones sobre el uso, destino o supresión de esos contenidos[LOPDGDD-art-96 §2]. También pueden decidir sobre el mantenimiento o la eliminación de los perfiles en redes sociales, a menos que el fallecido haya dejado instrucciones específicas sobre esta cuestión[LOPDGDD-art-96 §7].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 21.5 s

> Las empresas pueden tratar los datos obtenidos mediante sistemas de geolocalización para controlar a los trabajadores o empleados públicos[LOPDGDD-art-90 §1]. Sin embargo, esta actividad debe realizarse dentro del marco legal y respetando los límites que este establece[LOPDGDD-art-90 §1].
> 
> Para que esto sea legal, la empresa tiene la obligación de informarte de manera previa, clara y directa sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben avisarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].
> 
> Los apartados proporcionados no indican qué límites específicos o qué fines legales se consideran "dentro del marco legal" para el control de la furgoneta, por lo que falta información sobre qué actividades específicas están permitidas por la ley para justificar el uso del GPS.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 35.7 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para demostrar la comisión de actos que afecten a la integridad de personas, bienes o instalaciones, se podrán mantener por más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que existen[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 26.8 s

> Para dejar de recibir publicidad de empresas con las que no tienes relación, puedes ejercer tu derecho de oposición al tratamiento de tus datos para fines de mercadotecnia directa[RGPD-art-21 §2][RGPD-cons-70 §1]. Este derecho te permite oponerte en cualquier momento y sin coste alguno[RGPD-cons-70 §1], y una vez que lo hagas, la empresa debe dejar de tratar tus datos para esos fines[RGPD-art-21 §3].
> 
> La ley española facilita este proceso mediante sistemas de exclusión publicitaria[LOPDGDD-art-23 §1]. Estos sistemas permiten que las asociaciones y organismos gestionen listas de personas que han manifestado su negativa a recibir comunicaciones comerciales[LOPDGDD-art-23 §2]. Si una empresa te contacta, esta tiene la obligación de consultar estos sistemas antes de realizar cualquier acción de mercadotecnia[LOPDGDD-art-23 §6].
> 
> Si ya has manifestado tu voluntad de no recibir publicidad a una empresa, esta debe informarte sobre los sistemas de exclusión existentes para que puedas incorporarte a ellos[LOPDGDD-art-23 §5]. No es necesario consultar estos sistemas si ya has dado tu consentimiento previo para recibir la comunicación[LOPDGDD-art-23 §7].
> 
> Además, el Reglamento General de Protección de Datos establece que el responsable del tratamiento debe informarte de este derecho de manera clara y visible en el momento de la primera comunicación[RGPD-art-21 §4].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 23.0 s

> Los tratamientos de datos personales que sean necesarios para garantizar la protección de las personas que informen sobre infracciones normativas son lícitos[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo que establece el Reglamento (UE) 2016/679 (RGPD), a lo que indica esta ley orgánica (LOPDGDD) y a la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 59.2 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, la normativa establece que las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 25.1 s

> Puedes solicitar que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. También puedes pedir la eliminación si las circunstancias personales que alegues demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces por el servicio de búsqueda[LOPDGDD-art-93 §2].
> 
> Este derecho al olvido se mantiene incluso si la conservación de la información en el sitio web original es legal y no se ha borrado de allí[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación de tus datos y a un "derecho al olvido" si la retención de los datos infringe la normativa[RGPD-cons-65 §1]. Esto incluye el derecho a que se supriman los datos si ya no son necesarios para los fines originales, si retiras el consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. El Reglamento destaca que este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, pudiendo ejercerlo incluso cuando ya seas mayor[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público o fines de investigación y salud pública[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 18.8 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se podrán destruir los datos si existe una obligación legal que exija su conservación; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otro lado, el encargado del tratamiento tiene la posibilidad de conservar los datos, siempre que estén debidamente bloqueados, mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
