# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `fallback`. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Refused by the model | 0 |
| Answered / “not enough” | 32 / 0 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 308 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 3 |
| · “not enough” | 0% |
| · answered without it (may mislead) | 1 |
| Agent used / found a rule | 3 / 3 |
| Total time, median / max | 28.1 s / 59.1 s |
| Context check, median | 10.5 s |
| Agent, median | 11.3 s |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 33.1 s

> Un dato personal es cualquier información sobre una persona física que pueda ser identificada o identificada de forma directa o indirecta[RGPD-art-4 §2]. Para saber si una persona es identificable, se deben tener en cuenta todos los medios que razonablemente pueda usar el responsable del tratamiento o cualquier otra persona para identificarla, como por ejemplo el uso de identificadores, nombres, datos de localización, identificadores en línea o elementos propios de la identidad física, fisiológica, genética, psíquica, económica, cultural o social[RGPD-art-4 §2][RGPD-cons-26 §1].
> 
> Para determinar si existe una probabilidad razonable de que se utilicen medios para identificar a una persona, se deben considerar factores objetivos como el coste y el tiempo necesarios para la identificación, teniendo en cuenta la tecnología disponible en el momento y los avances tecnológicos[RGPD-cons-26 §1].
> 
> Por el contrario, los principios de protección de datos no se aplican a la información anónima, es decir, a la información que no guarda relación con una persona identificada o identificable, ni a los datos que se conviertan en anónimos de forma que el interesado deje de ser identificable[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 23.8 s

> Cualquier empresa que trate datos personales debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas físicas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-cons-39 §1][RGPD-art-5 §2].
> 
> Es obligatorio que los datos se recojan con fines específicos, explícitos y legítimos, y que no se utilicen después para fines incompatibles con los originales[RGPD-art-5 §3]. Además, la empresa debe aplicar el principio de minimización, asegurándose de que los datos sean adecuados, pertinentes y limitados estrictamente a lo necesario para los fines previstos[RGPD-art-5 §4][RGPD-cons-39 §1].
> 
> Los datos deben ser exactos y, si es necesario, mantenerse actualizados; cualquier dato inexacto debe ser rectificado o suprimido sin demora[RGPD-art-5 §5][RGPD-cons-39 §1]. Asimismo, se debe respetar la limitación del plazo de conservación, manteniendo los datos solo durante el tiempo necesario para su finalidad, a menos que se trate de fines de archivo en interés público, investigación o estadísticas[RGPD-art-5 §6][RGPD-cons-39 §1].
> 
> La empresa debe garantizar la integridad y confidencialidad de los datos mediante medidas de seguridad adecuadas que protejan contra el acceso no autorizado, la pérdida o el daño accidental[RGPD-art-5 §7][RGPD-cons-39 §1]. El responsable del tratamiento es el encargado de cumplir con todos estos principios y debe ser capaz de demostrar dicho cumplimiento[RGPD-art-5 §8].
> 
> Finalmente, la empresa debe aplicar los principios de protección de datos desde el diseño y por defecto, adoptando medidas técnicas y organizativas para reducir el tratamiento de datos al mínimo, como la seudonimización y la transparencia en las funciones[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: yes · 47.3 s

Initial answer discarded: it only cited recitals.

Agent:
- `buscar` consulta: bases de legitimación tratamiento datos → RGPD-cons-40, LOPDGDD-art-8, RGPD-art-6, RGPD-cons-47, LOPDGDD-art-19, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-6', 'LOPDGDD-art-8'] → RGPD-art-6, LOPDGDD-art-8
- `terminar` articulos: ['RGPD-art-6', 'LOPDGDD-art-8'], regla: RGPD-art-6.1 → regla: RGPD-art-6.1

> Es legal tratar datos personales sin pedir el consentimiento del interesado cuando el tratamiento sea necesario para ejecutar un contrato en el que la persona es parte o para aplicar medidas previas a ese contrato[RGPD-art-6 §3]. También es lícito si el tratamiento es necesario para cumplir con una obligación legal que afecte al responsable[RGPD-art-6 §4] o para proteger intereses vitales del interesado o de otra persona[RGPD-art-6 §5].
> 
> Otra situación legal es cuando el tratamiento es necesario para cumplir una misión de interés público o para ejercer poderes públicos otorgados al responsable[RGPD-art-6 §6]. Asimismo, se permite si es necesario para satisfacer intereses legítimos del responsable o de un tercero, siempre que estos intereses no sean superiores a los derechos y libertades del interesado, especialmente cuando se trate de niños[RGPD-art-6 §7].
> 
> En cuanto a la obligación legal, el RGPD establece que el tratamiento debe basarse en el Derecho de la Unión o de los Estados miembros[RGPD-art-6 §11][RGPD-art-6 §12]. La LOPDGDD concreta que esta base debe ser una norma con rango de ley, la cual puede especificar las condiciones generales, los tipos de datos y las cesiones de datos permitidas, pudiendo incluso imponer medidas de seguridad adicionales[LOPDGDD-art-8 §1].
> 
> Respecto al ejercicio de poderes públicos, el RGPD indica que el tratamiento debe basarse en el Derecho de la Unión o de los Estados miembros[RGPD-art-6 §11][RGPD-art-6 §12]. La LOPDGDD aclara que, para que el tratamiento sea legal en este caso, debe derivar específicamente de una competencia atribuida por una norma con rango de ley[LOPDGDD-art-8 §2].

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 22.6 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario se haya retractado no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, la normativa exige que retirar el consentimiento sea tan fácil como darlo[RGPD-art-7 §3].
> 
> El usuario debe haber sido informado de este derecho antes de dar su consentimiento[RGPD-art-7 §3]. Asimismo, el responsable del tratamiento debe ser capaz de demostrar que el usuario dio su consentimiento inicialmente[RGPD-art-7 §1].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: yes · 53.3 s

Agent:
- `buscar` consulta: categorías especiales de datos salud → RGPD-cons-53, RGPD-cons-54, RGPD-art-9, RGPD-cons-52, LOPDGDD-da-17, LOPDGDD-art-9
- `leer` ids: ['RGPD-art-9', 'LOPDGDD-da-17'] → RGPD-art-9, LOPDGDD-da-17
- `terminar` articulos: ['RGPD-art-9', 'LOPDGDD-da-17'], regla: RGPD-art-9.1, RGPD-art-9.2 → regla: RGPD-art-9.1, RGPD-art-9.2

> Por regla general, está prohibido el tratamiento de datos relativos a la salud[RGPD-art-9 §1]. Sin embargo, esta prohibición no se aplica si el tratamiento es necesario por razones de interés público en el ámbito de la salud pública, para fines de medicina preventiva o laboral, diagnóstico médico, o para la gestión de sistemas de asistencia sanitaria[RGPD-art-9 §10][RGPD-art-9 §11].
> 
> También es posible tratar estos datos si el interesado da su consentimiento explícito para fines específicos[RGPD-art-9 §3], si es necesario para proteger intereses vitales del interesado cuando este no pueda dar su consentimiento[RGPD-art-9 §5], o si el tratamiento se refiere a datos que el usuario ha hecho manifiestamente públicos[RGPD-art-9 §7].
> 
> En el caso de que la aplicación realice investigaciones en salud, la ley española permite que el usuario o su representante den su consentimiento para el uso de sus datos en investigación biomédica[LOPDGDD-da-17 §13]. Además, se permite el uso de datos seudonimizados para estos fines[LOPDGDD-da-17 §18], siempre que se cumplan medidas de seguridad como la separación técnica entre el equipo investigador y quienes gestionen la información de identificación [LOPDGDD-da-17.19.1] y el compromiso de confidencialidad [LOPDGDD-da-17.21.i].
> 
> La normativa española concreta que los tratamientos de salud y genéticos regulados por leyes específicas (como la Ley General de Sanidad o la Ley de Prevención de Riesgos Laborales) están amparados por las excepciones de interés público y salud pública del Reglamento[LOPDGDD-da-17 §1][LOPDGDD-da-17 §2][LOPDGDD-da-17 §3][LOPDGDD-da-17 §5][LOPDGDD-da-17 §8][LOPDGDD-da-17 §10][LOPDGDD-da-17 §11].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 36.5 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle en ese mismo momento información detallada sobre quién es el responsable del tratamiento y cómo contactar con él o con su representante[RGPD-art-13 §2]. También debes indicar los datos de contacto del delegado de protección de datos, si existe[RGPD-art-13 §3].
> 
> Es obligatorio informar sobre los fines para los que se usarán los datos y la base jurídica que justifica ese tratamiento[RGPD-art-13 §4]. Si te basas en intereses legítimos, debes especificar cuáles son[RGPD-art-13 §5]. Además, debes comunicar quiénes son los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6] y, si vas a transferir datos a un tercer país u organización internacional, debes informar sobre esa intención y las garantías aplicadas[RGPD-art-13 §7].
> 
> Para garantizar un tratamiento transparente, debes informar sobre el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. El cliente debe conocer sus derechos a acceder, rectificar, suprimir, limitar el tratamiento, oponerse y a la portabilidad de sus datos[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe saber que puede retirarlo en cualquier momento[RGPD-art-13 §11]. También debe conocer su derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la entrega de datos es obligatoria por ley o por un contrato, debes informar de ello y de las consecuencias de no facilitar los datos[RGPD-art-13 §13]. Asimismo, si existen decisiones automatizadas o perfiles, debes informar sobre la lógica aplicada y las consecuencias previstas[RGPD-art-13 §14]. El principio de transparencia exige que esta información sea la necesaria según el contexto específico[RGPD-cons-60 §1], pudiendo usar iconos para facilitar la comprensión[RGPD-cons-60 §1].
> 
> Si en el futuro planeas usar los datos para un fin distinto al original, debes informar sobre ese nuevo propósito antes de hacerlo[RGPD-art-13 §15]. Por último, si el tratamiento requiere consentimiento, este debe ser un acto afirmativo claro, libre y específico; el silencio o las casillas ya marcadas no valen como consentimiento[RGPD-cons-32 §1].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 37.0 s

> La empresa tiene un plazo de un mes para responder a tu solicitud a partir de que la recibe[RGPD-art-12 §3].
> 
> Sin embargo, este plazo puede prorrogarse otros dos meses adicionales si la solicitud es compleja o si hay un gran número de ellas[RGPD-art-12 §3]. En ese caso, la empresa debe avisarte de la prórroga en el plazo de un mes desde que recibió tu petición, explicando los motivos de la demora[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, indicando las razones por las que no actúa y la posibilidad de presentar una reclamación ante una autoridad de control o acudir a la vía judicial[RGPD-art-12 §4].
> 
> Además, el Reglamento General de Protección de Datos (RGPD) establece que la empresa debe responder sin dilación indebida y, como máximo, en un mes, explicando los motivos si no fuera a atender la solicitud[RGPD-cons-59 §1].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 38.9 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron originalmente[RGPD-art-17 §2]. También puedes pedir que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Además, tienes derecho a que se supriman los datos cuando se cumpla una obligación legal de la Unión o de los Estados miembros[RGPD-art-17 §6] o cuando se hayan obtenido en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7].
> 
> Sin embargo, este derecho no es absoluto. No podrás exigir la supresión si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación científica, o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el caso específico de redes sociales y servicios equivalentes, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1] y también aquellos que terceros hayan publicado sobre ti si son inadecuados, inexactos, no pertinentes, excesivos o han quedado desactualizados por el tiempo[LOPDGDD-art-94 §2]. Si tus derechos prevalecen sobre el mantenimiento de esos datos, también puedes solicitar su borrado[LOPDGDD-art-94 §3]. No obstante, se exceptúan de esta última regla los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Si los datos fueron facilitados durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir los requisitos de adecuación o relevancia mencionados anteriormente[LOPDGDD-art-94 §5].
> 
> Si el responsable del tratamiento ha hecho públicos tus datos y está obligado a suprimirlos, debe tomar medidas razonables, según la tecnología disponible, para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces o copias[RGPD-art-17 §8][RGPD-cons-66 §1].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 23.0 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Este derecho se aplica siempre que el tratamiento de tus datos se haya basado en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1], y que se realice por medios automatizados[RGPD-art-20 §3].
> 
> Es importante que sepas que este derecho no afecta a los derechos de otras personas[RGPD-art-20 §6] y no se aplica si el tratamiento de los datos es necesario para cumplir una misión de interés público o para el ejercicio de poderes públicos[RGPD-art-20 §5][RGPD-cons-68 §1]. Tampoco se aplica si el tratamiento tiene una base jurídica distinta al consentimiento o al contrato[RGPD-cons-68 §1].
> 
> Por otro lado, el ejercicio de este derecho no impide que puedas solicitar la supresión de tus datos[RGPD-art-20 §5], aunque esto último no implica que debas borrar los datos que sean necesarios para cumplir con un contrato mientras este siga vigente[RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: yes · cited: yes · 32.9 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta decisión produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento, o si la decisión está autorizada por el Derecho de la Unión o de los Estados miembros que establezca medidas para proteger tus derechos, o si tú has dado tu consentimiento explícito[RGPD-art-22 §2][RGPD-art-22 §3][RGPD-art-22 §4][RGPD-art-22 §5].
> 
> En los casos donde se permita el uso de algoritmos por las razones anteriores, el responsable del tratamiento debe garantizar que tengas derecho a obtener intervención humana, a expresar tu punto de vista y a impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir información específica para ti y garantías adecuadas[RGPD-cons-71 §1].
> 
> Es importante destacar que estas decisiones automatizadas no podrán basarse en categorías especiales de datos (como salud o religión), a menos que se cumplan condiciones muy específicas de autorización y se tomen medidas de protección adicionales[RGPD-art-22 §7].
> 
> Por otro lado, el responsable debe utilizar procedimientos matemáticos o estadísticos adecuados para asegurar que no haya errores, que se corrijan las inexactitudes y que se eviten efectos discriminatorios por motivos de raza, religión, orientación sexual o cualquier otra categoría protegida[RGPD-cons-71 §2].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 19.4 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe adoptar medidas técnicas y organizativas para garantizar que se cumplan los principios de protección de datos desde el inicio[RGPD-cons-78 §1]. Esto implica que, al desarrollar, diseñar o seleccionar aplicaciones y servicios basados en datos personales, se debe fomentar que los productores tengan en cuenta el derecho a la protección de datos y aseguren que los responsables y encargados puedan cumplir sus obligaciones[RGPD-cons-78 §1].
> 
> Para lograrlo, el responsable debe aplicar medidas como la seudonimización y la minimización de datos, considerando el estado de la técnica, el coste de la aplicación y los riesgos para los derechos de las personas[RGPD-art-25 §1]. Además, se debe garantizar que, por defecto, solo se traten los datos estrictamente necesarios para los fines específicos, controlando la cantidad de datos, su plazo de conservación y su accesibilidad[RGPD-art-25 §2].
> 
> Estas medidas buscan que las personas tengan el control de sus propios datos[RGPD-cons-7 §1] y que se respeten sus libertades y derechos fundamentales[RGPD-cons-2 §1]. El diseño debe permitir, por ejemplo, reducir al máximo el tratamiento de datos, dar transparencia a sus funciones y permitir que los interesados supervisen el tratamiento[RGPD-cons-78 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 31.8 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe estar por escrito o en formato electrónico y vincularlo legalmente respecto de usted[RGPD-art-28 §18][RGPD-art-28 §3]. En este documento debe especificarse claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3].
> 
> Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas, incluyendo las transferencias a terceros países o internacionales, a menos que la ley le obligue a lo contrario[RGPD-art-28 §4]. El proveedor debe garantizar que las personas autorizadas para tratar los datos se comprometan a mantener la confidencialidad[RGPD-art-28 §5] y debe tomar todas las medidas necesarias para garantizar la seguridad de los datos[RGPD-art-28 §6].
> 
> El proveedor también debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8], ayudarle a cumplir con las obligaciones de seguridad y protección de datos[RGPD-art-28 §9] y, al finalizar los servicios, devolver o suprimir los datos según usted lo solicite[RGPD-art-28 §10]. Asimismo, debe poner a su disposición toda la información necesaria para demostrar que cumple con estas obligaciones y permitirle realizar auditorías o inspecciones[RGPD-art-28 §11].
> 
> Si este proveedor decide contratar a otro subencargado, el contrato debe imponerle a este último las mismas obligaciones de protección de datos que usted le impuso al primer proveedor[RGPD-art-28 §13]. El proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese subencargado[RGPD-art-28 §13]. Para facilitar la redacción, pueden utilizarse las cláusulas tipo aprobadas por la Comisión o por una autoridad de control[RGPD-art-28 §15][RGPD-art-28 §16][RGPD-art-28 §17].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 24.1 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española refuerza esta obligación indicando que el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias que marca el Reglamento[LOPDGDD-art-31 §1][LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio, añadido o supresión que hagas en este registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de llevar el registro no se aplica a empresas o asociaciones que tengan menos de 250 empleados, a menos que el tratamiento sea recurrente, incluya categorías especiales de datos, datos de condenas penales o suponga un riesgo para los derechos de las personas[RGPD-art-30 §5].
> 
> El Reglamento también establece que el tratamiento de datos debe ser transparente y que los fines deben ser específicos y legítimos[RGPD-cons-39 §1]. Por ello, debes garantizar que los datos sean adecuados y se limiten a lo necesario, estableciendo plazos de conservación para que no se guarden más tiempo del debido[RGPD-cons-39 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 29.1 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, en un plazo máximo de 72 horas tras haber tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación no se puede hacer en las 72 horas, se debe indicar el motivo del retraso[RGPD-art-33 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible para que la persona pueda tomar medidas de protección, incluyendo la descripción de la violación y recomendaciones para mitigar efectos negativos[RGPD-cons-86 §1].
> 
> Para la notificación a la autoridad, se debe incluir la naturaleza de la violación, las categorías y número de interesados y registros afectados, los datos de contacto del delegado de protección de datos, las posibles consecuencias y las medidas adoptadas para solucionar el problema[RGPD-art-33 §4][RGPD-art-33 §5][RGPD-art-33 §6][RGPD-art-33 §7]. Si la información no está completa de inmediato, se puede facilitar por fases[RGPD-art-33 §8].
> 
> El responsable debe documentar cualquier violación, sus efectos y las medidas correctivas aplicadas para que la autoridad pueda verificar el cumplimiento de la ley[RGPD-art-33 §9]. También se debe verificar que se han aplicado las medidas técnicas y organizativas adecuadas para detectar la brecha y comunicar la noticia rápidamente[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 22.0 s

> Sí, es obligatorio avisar a las personas afectadas cuando sea probable que la violación de la seguridad de los datos personales suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, explicando qué ocurrió, cuáles son las posibles consecuencias y qué medidas se han tomado para solucionar el problema o mitigar los efectos negativos[RGPD-art-34 §2][RGPD-cons-86 §1]. Además, se debe incluir el contacto del delegado de protección de datos o de otro punto de contacto para obtener más información[RGPD-art-34 §2].
> 
> Sin embargo, no será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de seguridad adecuadas como el cifrado que impiden que los datos sean legibles[RGPD-art-34 §4], si se han tomado medidas posteriores que eliminan el riesgo para el interesado[RGPD-art-34 §5], o si comunicar el incidente supusiera un esfuerzo desproporcionado, en cuyo caso se deberá optar por una comunicación pública o medida equivalente[RGPD-art-34 §6].
> 
> Es importante tener en cuenta que la autoridad de control puede exigir que se realice la comunicación si considera que existe un alto riesgo, incluso si el responsable del tratamiento cree que no es necesario[RGPD-art-34 §7].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: yes · cited: yes · 26.9 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, conlleve un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la particular gravedad y probabilidad del riesgo considerando el contexto y los fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir una descripción de las operaciones previstas, un análisis de su necesidad y proporcionalidad, y una valoración de los riesgos para los interesados[RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. También es necesario identificar las medidas, garantías y mecanismos de seguridad para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> Además, el responsable debe evaluar los riesgos inherentes para garantizar la seguridad y evitar infracciones, considerando factores como el estado de la técnica y el coste de aplicación de las medidas de seguridad[RGPD-cons-83 §1]. En este análisis de seguridad, se deben considerar riesgos como la pérdida, destrucción o acceso no autorizado a los datos[RGPD-cons-83 §1].
> 
> Si la evaluación de impacto revela que el tratamiento implica un alto riesgo que no puede mitigarse con las tecnologías disponibles o con costes razonables, es obligatorio consultar a la autoridad de control antes de empezar[RGPD-cons-84 §1][RGPD-cons-94 §1]. Durante este proceso, el responsable puede presentar a la autoridad el resultado de la evaluación de impacto y las medidas previstas para proteger los derechos de las personas[RGPD-cons-94 §1].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 38.5 s

> Las empresas y organizaciones están obligadas a designar un delegado de protección de datos (DPO) cuando el tratamiento de datos lo realice una autoridad u organismo público, salvo los tribunales en ejercicio de su función judicial[RGPD-art-37 §2]. También es obligatorio cuando las actividades principales del responsable o encargado consistan en operaciones que, por su naturaleza, alcance o fines, requieran una observación habitual y sistemática de interesados a gran escala[RGPD-art-37 §3], o cuando se trate del tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §4].
> 
> La normativa española amplía estas obligaciones incluyendo específicamente a las siguientes entidades: los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes de todos los niveles y las universidades públicas y privadas[LOPDGDD-art-34 §3]. También están obligadas las entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten datos personales a gran escala de forma habitual y sistemática[LOPDGDD-art-34 §4], y los prestadores de servicios de la sociedad de la información que elaboren perfiles de usuarios a gran escala[LOPDGDD-art-34 §5].
> 
> Además, la obligación se extiende a las entidades de crédito[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], y las empresas de servicios de inversión reguladas por la legislación del Mercado de Valores[LOPDGDD-art-34 §9]. También deben designarlo los distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], las entidades responsables de ficheros comunes de solvencia patrimonial, crédito o prevención de fraude[LOPDGDD-art-34 §11], y las que realicen actividades de publicidad y prospección comercial que impliquen la elaboración de perfiles o se basen en las preferencias de los afectados[LOPDGDD-art-34 §12].
> 
> Finalmente, están obligadas las entidades que gestionen historias clínicas en centros sanitarios[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos mediante canales electrónicos o interactivos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas que traten datos de menores de edad[LOPDGDD-art-34 §18].

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: yes · 32.0 s

Agent:
- `buscar` consulta: transferencia internacional de datos fuera de la UE → LOPDGDD-art-40, LOPDGDD-art-42, RGPD-cons-101, LOPDGDD-da-13, LOPDGDD-da-5, RGPD-cons-102
- `leer` ids: ['LOPDGDD-art-40', 'RGPD-art-45'] → LOPDGDD-art-40, RGPD-art-45
- `terminar` articulos: ['RGPD-art-45', 'LOPDGDD-art-40'], regla: RGPD-art-45.1 → regla: RGPD-art-45.1

> Puedes realizar una transferencia de datos personales a un tercer país, como Estados Unidos, siempre que la Comisión haya decidido que dicho país garantiza un nivel de protección adecuado[RGPD-art-45 §1]. En este caso, no necesitarías pedir ninguna autorización específica para realizar la transferencia[RGPD-art-45 §1].
> 
> Para determinar si ese nivel de protección es adecuado, la Comisión evalúa factores como el Estado de Derecho, el respeto a los derechos humanos, la legislación vigente sobre seguridad y protección de datos, y si los ciudadanos tienen acceso a recursos judiciales y administrativos efectivos[RGPD-art-45 §3]. También se analiza si existe una autoridad de control independiente con poder de ejecución y si el país ha asumido compromisos internacionales en materia de protección de datos[RGPD-art-45 §4][RGPD-art-45 §5].
> 
> La Comisión comunica estas decisiones mediante actos de ejecución y publica una lista actualizada en el Diario Oficial de la Unión Europea y en su página web[RGPD-art-45 §6][RGPD-art-45 §12]. Es importante saber que la Comisión supervisa continuamente estas decisiones y puede suspender o modificar la autorización si el país deja de garantizar un nivel de protección adecuado[RGPD-art-45 §7][RGPD-art-45 §8].
> 
> Por otro lado, la normativa española establece que estas transferencias deben cumplir con el Reglamento (UE) 2016/679 (RGPD), la Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD), y las normas de desarrollo aprobadas por el Gobierno[LOPDGDD-art-40 §1]. Además, debes asegurar que el tratamiento de los datos durante la transferencia cumpla con los principios de protección de datos establecidos en estas normas[LOPDGDD-art-40 §2].
> 
> Los apartados proporcionados no indican qué sucede específicamente si Estados Unidos no cuenta con una decisión de adecuación actual, ni detallan qué otras vías existen (como cláusulas contractuales o normas corporativas) para transferir datos si no hay una decisión de la Comisión.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 46.0 s

> Las multas administrativas por incumplir la protección de datos dependen de la gravedad de la infracción cometida. El Reglamento General de Protección de Datos (RGPD) establece que las sanciones se aplicarán de forma proporcional, teniendo en cuenta factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, y las medidas tomadas para reparar los daños[RGPD-art-83 §1][RGPD-art-83 §2][RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6].
> 
> Para las infracciones más graves, como el incumplimiento de los principios básicos, los derechos de los interesados o las transferencias internacionales de datos, la multa puede alcanzar los 20.000.000 de euros o, en el caso de empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §19][RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §24][RGPD-art-83 §25].
> 
> Para otras infracciones, como las obligaciones de los responsables y encargados de tratamiento, las multas pueden llegar hasta los 10.000.000 de euros o el 2 % del volumen de negocio total anual global del ejercicio anterior, optándose por la mayor cantidad[RGPD-art-83 §14][RGPD-art-83 §16].
> 
> La Ley Orgánica de Protección de Datos y Garantías de los Derechos Digitales (LOPDGDD) identifica específicamente como infracciones muy graves (con prescripción a los tres años) aquellas que vulneren los principios del Reglamento, el consentimiento, las finalidades del tratamiento, el tratamiento de categorías especiales de datos o el incumplimiento de las resoluciones de la autoridad de control[LOPDGDD-art-72 §1][LOPDGDD-art-72 §2][LOPDGDD-art-72 §3][LOPDGDD-art-72 §4][LOPDGDD-art-72 §6][LOPDGDD-art-72 §14]. Estas infracciones se sancionarán siguiendo los criterios de graduación del RGPD[LOPDGDD-art-76 §1].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 25.0 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que resulten de una infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, si la empresa actúa como encargada del tratamiento, solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó los daños, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno de ellos será considerado responsable de la totalidad de los daños para asegurar que tú puedas recibir una indemnización efectiva.[RGPD-art-82 §4]
> 
> En el caso de que varios responsables sean responsables de los daños, si uno de ellos paga la indemnización total, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para ejercer este derecho a indemnización, deberás presentar las acciones judiciales ante los tribunales competentes según la ley del Estado miembro correspondiente.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 19.0 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años cumplidos[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la regla general del Reglamento General de Protección de Datos (RGPD), que establece inicialmente una edad de 16 años para que el consentimiento sea válido sin intervención de los padres[RGPD-art-8 §1]. Sin embargo, el RGPD permite que cada país fije una edad menor, siempre que no sea inferior a los 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, en nuestro país, el límite legal para que un menor actúe por sí mismo es de 14 años[LOPDGDD-art-7 §1]. Si el menor tiene menos de esa edad, el consentimiento debe ser otorgado o autorizado por el titular de la patria potestad o tutela[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 21.8 s

> Tu empleador puede acceder a los contenidos de los medios digitales que te proporciona para trabajar, pero solo con el objetivo de controlar que cumplas tus obligaciones laborales o estatutarias y para asegurar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Sin embargo, los trabajadores tienen derecho a la protección de su intimidad en el uso de estos dispositivos[LOPDGDD-art-87 §1]. Por ello, la empresa debe establecer criterios de uso que respeten los estándares mínimos de protección de tu intimidad, basándose en los usos sociales y los derechos legales, y en la elaboración de estas normas deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3]. Además, tú debes ser informado de cuáles son estos criterios de utilización[LOPDGDD-art-87 §5].
> 
> Si la empresa permite que uses los dispositivos para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo determinar en qué periodos puedes usarlos para fines personales[LOPDGDD-art-87 §4].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 27.3 s

> Los empleadores pueden utilizar sistemas de cámaras o videocámaras para controlar a los trabajadores o empleados públicos, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-89 §1]. Esta actividad está permitida con la finalidad de preservar la seguridad de las personas, los bienes y las instalaciones[LOPDGDD-art-22 §1].
> 
> Para que esta vigilancia sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma clara, expresa y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el responsable del tratamiento debe mantener disponible la información que exige el Reglamento (UE) 2016/679[LOPDGDD-art-22 §7].
> 
> Existen limitaciones importantes: no se puede instalar ningún sistema de grabación de sonidos o videovigilancia en lugares de descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Si se captara la comisión flagrante de un acto ilícito, se consideraría cumplido el deber de informar si existe el dispositivo de información requerido por la ley[LOPDGDD-art-89 §2].
> 
> En cuanto a la grabación de sonidos, esta solo se permite si es relevante para la seguridad de las instalaciones, bienes y personas, respetando siempre los principios de proporcionalidad e intervención mínima[LOPDGDD-art-89 §4]. Los datos captados deben suprimirse en un plazo máximo de un mes, a menos que sea necesario conservarlos para acreditar actos que atenten contra la integridad de personas o bienes[LOPDGDD-art-22 §4].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 28.8 s

> No, no pueden obligarte a contestar mensajes de trabajo fuera de tu horario laboral. Los trabajadores y empleados públicos tienen derecho a la desconexión digital para asegurar que se respete su tiempo de descanso, vacaciones y permisos, así como su intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá del tipo de relación laboral y se buscará favorecer la conciliación entre la vida laboral y personal[LOPDGDD-art-88 §2]. Para garantizar esto, el empleador debe crear una política interna que defina cómo se aplica la desconexión y ofrecer formación sobre el uso razonable de las herramientas tecnológicas para evitar la fatiga informática[LOPDGDD-art-88 §3]. Esta protección se mantiene incluso si trabajas a distancia o si usas herramientas de trabajo en tu domicilio[LOPDGDD-art-88 §3].
> 
> Además, la normativa española permite que los Estados miembros establezcan normas más específicas para proteger los derechos de los trabajadores en el ámbito laboral, incluyendo la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben garantizar la dignidad humana y la transparencia en el tratamiento de datos[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 29.6 s

> Sí, puedes solicitar el acceso a los datos de tu padre y pedir su rectificación o supresión[LOPDGDD-art-3 §1]. Esto es posible porque eres una persona vinculada al fallecido por razones familiares[LOPDGDD-art-3 §1].
> 
> Sin embargo, existe una excepción: no podrás acceder a esos datos ni solicitar su borrado si tu padre lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. No obstante, esta prohibición no te quita el derecho a acceder a los datos que tengan un carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Además, si tu padre hubiera designado específicamente a alguna persona o institución para gestionar sus datos, estas podrán solicitar el acceso y la supresión siguiendo las instrucciones que él haya dejado[LOPDGDD-art-3 §3].
> 
> En el caso de que tu padre fuera menor de edad al fallecer, estas facultades también podrían ser ejercidas por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5]. Si tuviera una discapacidad, también podrían ejercer estas funciones las personas designadas para prestarle apoyo, siempre que dichas facultades estén incluidas en las medidas de apoyo otorgadas[LOPDGDD-art-3 §6].
> 
> Respecto a los contenidos en servicios de internet, tú y otros herederos podéis dirigirse a los prestadores de servicios para acceder a los contenidos y dar instrucciones sobre su uso o supresión[LOPDGDD-art-96 §2]. Al igual que en el caso general, esto no será posible si el fallecido lo prohibió expresamente[LOPDGDD-art-96 §3]. Si el fallecido dejó instrucciones sobre el mantenimiento o eliminación de sus perfiles en redes sociales, el responsable del servicio debe borrar el perfil sin demora cuando se le comunique la solicitud[LOPDGDD-art-96 §7][LOPDGDD-art-96 §8].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 21.5 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-90 §1].
> 
> Para que esto sea legal, la empresa tiene la obligación de informarte de forma previa, clara y directa sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].
> 
> Los apartados proporcionados no especifican si el seguimiento de una furgoneta de empresa está permitido en todos los casos, pero sí establecen que el tratamiento de estos datos debe ajustarse a las funciones de control previstas en el Estatuto de los Trabajadores y la legislación de función pública[LOPDGDD-art-90 §1].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 35.6 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para demostrar la comisión de actos que afecten a la integridad de personas, bienes o instalaciones, se podrán guardar por más tiempo[LOPDGDD-art-22 §4]. En este caso específico, el responsable debe poner las imágenes a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que existen las grabaciones[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 27.2 s

> Para dejar de recibir publicidad de empresas con las que no tienes relación, puedes ejercer tu derecho de oposición al tratamiento de tus datos personales para fines de mercadotecnia directa[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho, la empresa está obligada a dejar de tratar tus datos para esos fines[RGPD-art-21 §3].
> 
> La ley española facilita este proceso mediante sistemas de exclusión publicitaria[LOPDGDD-art-23 §1]. Estos sistemas permiten que las asociaciones y organismos gestionen listas de personas que han manifestado su negativa a recibir comunicaciones comerciales[LOPDGDD-art-23 §2]. Las empresas que quieran enviar publicidad deben consultar estos sistemas antes de actuar para excluir a quienes ya hayan expresado su oposición[LOPDGDD-art-23 §6].
> 
> Si una empresa te contacta y manifiestas que no quieres recibir más publicidad, esta debe informarte sobre los sistemas de exclusión existentes y cómo puedes unirte a ellos[LOPDGDD-art-23 §5]. No es necesario consultar estos sistemas si ya has dado tu consentimiento previo para recibir esa comunicación específica[LOPDGDD-art-23 §7].
> 
> Además, el derecho de oposición debe ser informado claramente y de forma visible al momento de la primera comunicación con el interesado[RGPD-art-21 §4]. Si el tratamiento de tus datos se realiza mediante servicios de la sociedad de la información, puedes ejercer este derecho de oposición a través de medios automatizados[RGPD-art-21 §5].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 23.0 s

> Los tratamientos de datos personales que sean necesarios para garantizar la protección de las personas que informen sobre infracciones normativas son lícitos[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo establecido en el Reglamento (UE) 2016/679 (RGPD), en la propia Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD) y en la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 59.1 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> Por otro lado, la normativa establece que las sanciones por un importe superior a 300.000 euros también prescriben en el plazo de tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 23.3 s

> Tienes derecho a que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. También puedes solicitarlo si las circunstancias personales que indiques demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces[LOPDGDD-art-93 §2].
> 
> Este derecho se aplica incluso si la información publicada en el sitio web original es legalmente válida y no ha sido borrada de allí[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por su parte, el Reglamento General de Protección de Datos establece que tienes derecho al olvido si la retención de tus datos infringe la normativa, especialmente si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos[RGPD-cons-65 §1]. Sin embargo, la retención de los datos puede seguir siendo legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de investigación y archivo[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 21.5 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se deben destruir los datos si existe una obligación legal para su conservación; en ese caso, deben devolverse al responsable, quien se encargará de guardarlos mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por su parte, el encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
> 
> Respecto al derecho de supresión, los datos deben borrarse si ya no son necesarios para los fines para los que fueron recogidos, si el interesado retira su consentimiento o se opone al tratamiento, o si el tratamiento incumple el Reglamento[RGPD-cons-65 §1]. Sin embargo, la retención de los datos es lícita cuando sea necesaria para el ejercicio de la libertad de expresión e información, el cumplimiento de una obligación legal, una misión de interés público, el ejercicio de poderes públicos, razones de salud pública, fines de archivo en interés público, investigación científica o histórica, fines estadísticos, o para la defensa de reclamaciones[RGPD-cons-65 §1].
