# Evaluación de la generación: `gemma4:12b-mlx`

Proveedor `openai-compatible` · 32 preguntas · 6 artículos de contexto · comprobación previa activada · agente `off`. Generado con `rgpd-rag eval-answers`.

| Métrica | Valor |
|---|---|
| Respuestas con error | 0 |
| Respondidas / «no basta» | 30 / 2 |
| Respondidas con al menos una cita | 100% |
| Citas válidas / inventadas | 279 / 0 |
| **Con el artículo esperado en la búsqueda inicial (28)** | |
| · lo cita | 100% |
| · «no basta» (falsa alarma) | 0% |
| **Sin el artículo esperado en la búsqueda inicial (4)** | |
| · recuperada: lo cita igualmente (agente) | 0 |
| · «no basta» | 50% |
| · respondida sin él (puede engañar) | 2 |
| Agente usado / encontró regla | 0 / 0 |
| Tiempo total, mediana / máximo | 25.0 s / 59.0 s |
| Comprobación, mediana | 10.5 s |
| Agente, mediana | — |

## Respuestas

### ¿Qué cuenta como dato personal?

Esperados: RGPD-art-4 · en la búsqueda: sí · citado: sí · 32.5 s

> Un dato personal es cualquier información sobre una persona física que pueda ser identificada o identificada de forma directa o indirecta[RGPD-art-4 §2]. Para saber si una persona es identificable, se deben tener en cuenta todos los medios que el responsable del tratamiento o cualquier otra persona pueda usar razonablemente, como la singularización[RGPD-cons-26 §1].
> 
> Para determinar si existe una probabilidad razonable de que se utilicen medios para identificar a una persona, se consideran factores objetivos como el tiempo y los costes necesarios, teniendo en cuenta la tecnología disponible y los avances tecnológicos[RGPD-cons-26 §1].
> 
> Por el contrario, los principios de protección de datos no se aplican a la información anónima, es decir, a aquella que no guarda relación con una persona identificada o identificable, o que ha sido convertida en anónima de forma que el interesado deje de serlo[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Esperados: RGPD-art-5 · en la búsqueda: sí · citado: sí · 23.5 s

> Cualquier empresa que trate datos personales debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1]. Además, la empresa debe respetar el principio de limitación de la finalidad, asegurándose de que los datos se recojan para fines específicos, explícitos y legítimos, y que no se usen después para cosas incompatibles con esos fines[RGPD-art-5 §3].
> 
> También es obligatorio aplicar el principio de minimización de datos, que obliga a que la información sea adecuada, pertinente y estrictamente necesaria para el objetivo buscado[RGPD-art-5 §4]. La empresa debe garantizar la exactitud de los datos, tomando medidas para corregir o borrar cualquier información incorrecta sin demora[RGPD-art-5 §5]. Asimismo, debe cumplir con la limitación del plazo de conservación, manteniendo los datos solo durante el tiempo necesario para su fin, a menos que se trate de fines de archivo o investigación[RGPD-art-5 §6].
> 
> Finalmente, la empresa debe garantizar la integridad y confidencialidad de los datos mediante medidas técnicas y organizativas que eviten su pérdida, daño o uso no autorizado[RGPD-art-5 §7]. La empresa es responsable de cumplir con todos estos principios y debe ser capaz de demostrar que lo hace[RGPD-art-5 §8]. Para lograrlo, se recomienda aplicar la protección de datos desde el diseño y por defecto, lo que incluye reducir al máximo el tratamiento de datos y aplicar medidas de seguridad desde el inicio del desarrollo de productos o servicios[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Esperados: RGPD-art-6 · en la búsqueda: no · citado: no · 24.5 s

> El tratamiento de datos puede ser legal sin consentimiento cuando sea necesario para proteger un interés vital para la vida del interesado o de otra persona, siempre que no se pueda basar en otra base jurídica[RGPD-cons-46 §1]. Esto incluye situaciones de emergencia humanitaria, como el control de epidemias o catástrofes naturales[RGPD-cons-46 §1].
> 
> También es legal tratar datos cuando el tratamiento es necesario para cumplir una misión de interés público, para el ejercicio de poderes públicos o por motivos de intereses legítimos del responsable o de un tercero[RGPD-cons-69 §1]. En estos casos, el responsable debe demostrar que sus intereses legítimos imperiosos prevalecen sobre los derechos del interesado, quien mantiene el derecho a oponerse[RGPD-cons-69 §1].
> 
> El tratamiento es lícito cuando se realiza para cumplir con obligaciones legales en ámbitos como la legislación laboral, la protección social, la seguridad y la salud pública, o para la prevención de enfermedades transmisibles[RGPD-cons-52 §1]. También se permite para fines de archivo en interés público, investigación científica, fines estadísticos o para la defensa de reclamaciones judiciales o administrativas[RGPD-cons-52 §1].
> 
> Además, se puede tratar información sin consentimiento si el tratamiento es compatible con los fines originales de la recogida de datos[RGPD-cons-50 §1]. Para determinar esta compatibilidad, se deben considerar factores como la relación entre los fines, el contexto de la recogida, las expectativas del interesado y las garantías aplicadas[RGPD-cons-50 §1]. Si el tratamiento se basa en el Derecho de la Unión o de los Estados miembros para salvaguardar objetivos de interés público general, el responsable puede tratar los datos independientemente de la compatibilidad de los fines, siempre que informe al interesado y respete sus derechos[RGPD-cons-50 §2].
> 
> Finalmente, la comunicación de datos a las autoridades sobre actos delictivos o amenazas a la seguridad pública se considera un interés legítimo del responsable[RGPD-cons-50 §2].
> 
> Los apartados proporcionados no mencionan casos específicos de tratamiento sin consentimiento fuera de los ya explicados, como por ejemplo el cumplimiento de un contrato (que se menciona en el contexto de cuándo el consentimiento *no* es válido, pero no se detalla como base legal independiente en el texto).

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Esperados: RGPD-art-7 · en la búsqueda: sí · citado: sí · 21.7 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario retire su consentimiento no afecta a la legalidad del tratamiento de datos que se realizó antes de esa retirada[RGPD-art-7 §3]. Además, la normativa exige que sea tan fácil retirar el consentimiento como darlo y que el usuario sea informado de este derecho antes de dar su autorización[RGPD-art-7 §3].

### ¿Puede una app guardar datos de salud de sus usuarios?

Esperados: RGPD-art-9, LOPDGDD-art-9 · en la búsqueda: no · citado: no · **«no basta»** · 15.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica la base jurídica concreta (como el consentimiento o el interés público) ni las condiciones específicas para que una aplicación privada pueda tratar estos datos. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Esperados: RGPD-art-13, LOPDGDD-art-11 · en la búsqueda: sí · citado: sí · 37.1 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle información en el momento de la recogida[RGPD-art-13 §1][RGPD-cons-61 §1]. Esta información debe garantizar un tratamiento leal y transparente[RGPD-cons-60 §1] e incluye la identidad y datos de contacto del responsable y, si existe, del delegado de protección de datos[RGPD-art-13 §2][RGPD-art-13 §3].
> 
> También debes informar sobre los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4]. Si te basas en intereses legítimos, debes especificar cuáles son[RGPD-art-13 §5]. Además, debes indicar quiénes son los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6] y, si vas a transferir datos a un tercer país u organización internacional, informar sobre la intención de hacerlo y las garantías aplicables[RGPD-art-13 §7].
> 
> Es obligatorio informar sobre el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. El cliente debe conocer sus derechos a acceder, rectificar, suprimir, limitar el tratamiento u oponerse a él, así como el derecho a la portabilidad[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11]. También debe conocerse el derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la comunicación de los datos es un requisito legal o contractual, debes informar si el cliente está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-art-13 §13]. Finalmente, si existen decisiones automatizadas o elaboración de perfiles, debes informar sobre la lógica aplicada y las consecuencias previstas para el interesado[RGPD-art-13 §14]. Si planeas usar los datos para un fin distinto al original, debes informar sobre ese nuevo fin antes de hacerlo[RGPD-art-13 §15].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Esperados: RGPD-art-12 · en la búsqueda: sí · citado: sí · 35.8 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de información o actuación sobre tus derechos[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede alargarse otros dos meses si la solicitud es compleja o si hay muchas solicitudes pendientes, pero en ese caso la empresa debe avisarte en el primer mes indicando los motivos del retraso[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, explicando las razones de su decisión y cómo puedes presentar una reclamación o acudir a la vía judicial[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Esperados: RGPD-art-17, LOPDGDD-art-15 · en la búsqueda: sí · citado: sí · 44.7 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron[RGPD-art-17 §2]. También puedes pedir que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5]. Además, tienes derecho a que se supriman los datos cuando se cumpla una obligación legal de la Unión o de los Estados miembros[RGPD-art-17 §6] o cuando se hayan obtenido en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7].
> 
> Sin embargo, existen excepciones. No puedes exigir la supresión si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para una misión de interés público, por razones de salud pública, para fines de archivo o investigación científica, o para la defensa de reclamaciones[RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el ámbito de las redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1]. También puedes solicitar la supresión de datos que terceros hayan publicado sobre ti si estos son inadecuados, inexactos, no pertinentes, excesivos o si han perdido vigencia por el paso del tiempo[LOPDGDD-art-94 §2]. Si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos, la supresión debe procederse[LOPDGDD-art-94 §3]. No obstante, se exceptúan de esta última regla los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Si los datos fueron facilitados durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir con los criterios de relevancia mencionados anteriormente[LOPDGDD-art-94 §5].
> 
> Por otro lado, si se trata de motores de búsqueda, tienes derecho a que eliminen de los resultados de búsqueda por tu nombre los enlaces que contengan información inadecuada, inexacta o excesiva[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información sigue siendo legal en el sitio web original[LOPDGDD-art-93 §3], aunque el ejercicio de este derecho no impide que se acceda a la información usando otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> El Reglamento también aclara que el derecho al olvido es pertinente especialmente cuando diste tu consentimiento siendo niño y ahora quieres suprimir esos datos, incluso si ya no eres menor[RGPD-cons-65 §1]. Para reforzar esto en internet, si los datos ya han sido hechos públicos, el responsable debe tomar medidas razonables para informar a otros responsables que traten esos datos sobre tu solicitud de supresión y para que eliminen cualquier enlace o copia[RGPD-art-17 §8][RGPD-cons-66 §1].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Esperados: RGPD-art-20, LOPDGDD-art-17 · en la búsqueda: sí · citado: sí · 23.5 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Sin embargo, este derecho no es absoluto y solo se aplica en ciertas condiciones. Para que puedas llevarte tus datos, el tratamiento de los mismos debe estar basado en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1]. También es necesario que el tratamiento de esos datos se realice por medios automatizados[RGPD-art-20 §3][RGPD-cons-68 §1].
> 
> Es importante que sepas que este derecho no se aplica si los datos se tratan para cumplir una misión de interés público, para el ejercicio de poderes públicos o para cumplir una obligación legal[RGPD-art-20 §5][RGPD-cons-68 §1]. Además, el ejercicio de este derecho no puede perjudicar los derechos y libertades de otras personas[RGPD-art-20 §6][RGPD-cons-68 §1].
> 
> Por último, el hecho de que puedas pedir la portabilidad de tus datos no significa que tengas derecho a que se borren automáticamente los datos que sean necesarios para cumplir con el contrato que tienes vigente con la empresa[RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Esperados: RGPD-art-22, LOPDGDD-art-18 · en la búsqueda: sí · citado: sí · 33.3 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento, si está autorizada por el Derecho de la Unión o de los Estados miembros, o si tú has dado tu consentimiento explícito[RGPD-art-22 §2][RGPD-art-22 §3][RGPD-art-22 §4][RGPD-art-22 §5].
> 
> En esos casos permitidos, el responsable del tratamiento debe garantizar que puedes obtener intervención humana, expresar tu punto de vista e impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir garantías como la información específica sobre la decisión y el derecho a recibir una explicación de la misma[RGPD-cons-71 §1].
> 
> Es importante notar que estas decisiones no pueden basarse en categorías especiales de datos (como salud o religión), a menos que se cumplan condiciones muy específicas y se tomen medidas para proteger tus derechos[RGPD-art-22 §7]. Asimismo, el responsable debe usar procedimientos adecuados para evitar errores o discriminaciones por motivos de raza, religión u orientación sexual[RGPD-cons-71 §2].
> 
> En cuanto a los sistemas de información crediticia, la ley española permite la inclusión de datos sobre incumplimientos de deudas, pero esta presunción de legalidad no se aplica si la entidad utiliza información adicional para realizar un perfilado del deudor mediante técnicas de calificación crediticia[LOPDGDD-art-20 §1][LOPDGDG-art-20.12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Esperados: RGPD-art-25 · en la búsqueda: sí · citado: sí · 21.2 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas desde el momento en que decide cómo tratar los datos y durante el propio tratamiento[RGPD-art-25 §1]. Estas medidas deben estar pensadas para que el sistema cumpla con los principios de protección de datos, como la minimización de la información y el uso de seudonimización[RGPD-art-25 §1].
> 
> Esto implica que el sistema debe estar configurado por defecto para que solo se traten los datos estrictamente necesarios para cada objetivo específico[RGPD-art-25 §2]. Por ejemplo, se debe controlar la cantidad de datos recogidos, cuánto tiempo se guardan y quién puede acceder a ellos, asegurando que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Para lograr esto, el responsable debe adoptar políticas internas y medidas que garanticen el cumplimiento de la normativa desde el diseño[RGPD-cons-78 §1]. Esto incluye reducir al máximo el tratamiento de datos, aplicar seudonimización lo antes posible y dar transparencia a las funciones del sistema para que los interesados puedan supervisar cómo se usan sus datos[RGPD-cons-78 §1].
> 
> Además, se busca que los productores de aplicaciones y servicios tengan en cuenta el derecho a la protección de datos al crear sus productos, asegurándose de que los responsables y encargados puedan cumplir con sus obligaciones legales[RGPD-cons-78 §1]. El objetivo final es que las personas físicas mantengan el control sobre sus propios datos personales[RGPD-cons-7 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Esperados: RGPD-art-28, LOPDGDD-art-33 · en la búsqueda: sí · citado: sí · 31.0 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe estar por escrito o en formato electrónico y vincularlo legalmente respecto de usted[RGPD-art-28 §18][RGPD-art-28 §3].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas, incluyendo las transferencias a terceros países o internacionales, a menos que la ley le obligue a lo contrario[RGPD-art-28 §4].
> 
> El proveedor debe garantizar que las personas autorizadas para tratar los datos se comprometan a mantener la confidencialidad[RGPD-art-28 §5] y que tomará todas las medidas necesarias para garantizar la seguridad de los datos[RGPD-art-28 §6]. También debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8] y a ayudarle a cumplir con las obligaciones de seguridad y notificación de brechas[RGPD-art-28 §9].
> 
> Finalmente, el contrato debe incluir que el proveedor suprimirá o le devolverá todos los datos al finalizar los servicios[RGPD-art-28 §10], y que pondrá a su disposición la información necesaria para demostrar el cumplimiento de estas obligaciones y para permitir auditorías o inspecciones[RGPD-art-28 §11]. Si el proveedor decide contratar a otro subencargado, este debe cumplir con las mismas obligaciones de protección de datos que usted le impuso a él, y el proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese tercero[RGPD-art-28 §13].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Esperados: RGPD-art-30, LOPDGDD-art-31 · en la búsqueda: sí · citado: sí · 24.3 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1][LOPDGDD-art-31 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> Además, el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias establecidas en el Reglamento[LOPDGDD-art-31 §2]. Si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio, añadir o quitar información en este registro[LOPDGDD-art-31 §3].
> 
> Es importante que este registro esté disponible para la autoridad de control cuando esta lo solicite[RGPD-art-30 §15] y que sirva para supervisar las operaciones de tratamiento[RGPD-cons-82 §1]. El registro debe constar por escrito, pudiendo ser en formato electrónico[RGPD-art-30 §14].
> 
> Existe una excepción: no estás obligado a llevar este registro si tu empresa o organización emplea a menos de 250 personas, a menos que el tratamiento no sea ocasional, implique un riesgo para los derechos de las personas, o incluya categorías especiales de datos o datos de condenas penales[RGPD-art-30 §16].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Esperados: RGPD-art-33 · en la búsqueda: sí · citado: sí · 26.9 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, en un plazo máximo de 72 horas después de que el responsable haya tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> No es obligatorio informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas físicas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación no se puede realizar en las 72 horas indicadas, se debe informar de los motivos de la demora[RGPD-art-33 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe incluir la naturaleza de la violación y recomendaciones para que la persona afectada pueda tomar medidas para mitigar posibles efectos negativos[RGPD-cons-86 §1].
> 
> En el caso de que el responsable haya designado un delegado de protección de datos, el afectado puede dirigirse a este antes de presentar una reclamación ante la autoridad de protección de datos[LOPDGDD-art-37 §1]. El delegado deberá comunicar la decisión adoptada en un plazo máximo de dos meses[LOPDGDD-art-37 §2].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Esperados: RGPD-art-34 · en la búsqueda: sí · citado: sí · 22.6 s

> Sí, es obligatorio comunicar la violación de la seguridad a las personas afectadas cuando sea probable que esta suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, explicando qué ocurrió, cuáles son las posibles consecuencias y qué medidas se han tomado para solucionar el problema o mitigar los efectos negativos[RGPD-art-34 §2][RGPD-cons-86 §1]. Además, se debe incluir el contacto del delegado de protección de datos o de otro punto de contacto para obtener más información[RGPD-art-34 §2].
> 
> No será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de seguridad adecuadas como el cifrado que impiden leer los datos[RGPD-art-34 §4], si se tomaron medidas posteriores que eliminan el riesgo para la persona[RGPD-art-34 §5], o si comunicar el incidente supone un esfuerzo desproporcionado, en cuyo caso se deberá usar una comunicación pública o medida equivalente[RGPD-art-34 §6].
> 
> Es importante recordar que, además de avisar a las personas, el responsable del tratamiento debe notificar la violación a la autoridad de control en un plazo máximo de 72 horas, a menos que sea improbable que la violación suponga un riesgo para los derechos de las personas[RGPD-art-33 §1][RGPD-cons-85 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Esperados: RGPD-art-35, LOPDGDD-art-28 · en la búsqueda: sí · citado: sí · 25.4 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, conlleve un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la gravedad y probabilidad del riesgo considerando el contexto y los fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir la descripción de las operaciones previstas, su necesidad y proporcionalidad, y las medidas de seguridad y garantías para mitigar los riesgos[RGPD-art-35 §10][RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13][RGPD-art-35 §14]. Además, se deben evaluar los riesgos de seguridad como la pérdida o alteración accidental o ilícita de datos[RGPD-cons-83 §1].
> 
> Si la evaluación muestra que el riesgo es alto y no puede mitigarse con la tecnología disponible y los costes razonables, debes consultar a la autoridad de control antes de empezar[RGPD-cons-84 §1][RGPD-cons-94 §1]. El responsable también debe solicitar el asesoramiento del delegado de protección de datos si este ha sido nombrado[RGPD-art-35 §2].

### ¿Qué empresas están obligadas a tener un DPO?

Esperados: RGPD-art-37, LOPDGDD-art-34 · en la búsqueda: sí · citado: sí · 38.7 s

> Las empresas y organizaciones están obligadas a designar un delegado de protección de datos (DPO) cuando el tratamiento de datos lo realice una autoridad u organismo público, salvo los tribunales en ejercicio de su función judicial[RGPD-art-37 §2]. También es obligatorio cuando las actividades principales del responsable o encargado consistan en operaciones que, por su naturaleza, alcance o fines, requieran una observación habitual y sistemática de interesados a gran escala[RGPD-art-37 §3], o cuando se trate del tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §4].
> 
> La normativa española amplía esta obligación a entidades específicas[LOPDGDD-art-34 §1]. Entre ellas se incluyen los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes y universidades públicas y privadas[LOPDGDD-art-34 §3], y las entidades que exploten redes o presten servicios de comunicaciones electrónicas que traten datos personales a gran escala de forma habitual y sistemática[LOPDGDD-art-34 §4].
> 
> También están obligadas las entidades que elaboren perfiles de usuarios a gran escala en servicios de la sociedad de la información[LOPDGDD-art-34 §5], las entidades de crédito reguladas por la Ley 10/2014[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], y las empresas de servicios de inversión reguladas por la legislación del Mercado de Valores[LOPDGDD-art-34 §9].
> 
> La obligación se extiende a los distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], a las entidades responsables de ficheros comunes para la evaluación de solvencia o prevención de fraude[LOPDGDD-art-34 §11], y a las entidades que realicen actividades de publicidad y prospección comercial que impliquen la elaboración de perfiles o se basen en las preferencias de los interesados[LOPDGDD-art-34 §12]. Asimismo, deben designarlo los centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos mediante canales electrónicos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Esperados: RGPD-art-44, RGPD-art-45, RGPD-art-46 · en la búsqueda: no · citado: no · **«no basta»** · 6.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Esperados: RGPD-art-83 · en la búsqueda: sí · citado: sí · 52.6 s

> Las multas administrativas se determinan en función de las circunstancias de cada caso individual[RGPD-art-83 §2]. Para decidir la cuantía de la multa, la autoridad de control debe tener en cuenta factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para paliar los daños, el grado de responsabilidad del responsable o encargado, las infracciones anteriores, el grado de cooperación con la autoridad, las categorías de datos afectados, la forma en que la autoridad tuvo conocimiento de la infracción, el cumplimiento de medidas previas, la adhesión a códigos de conducta o certificaciones y cualquier otro factor agravante o atenuante como los beneficios financieros obtenidos[RGPD-art-83 §2][RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> El Reglamento establece dos niveles principales de sanciones dependiendo de la infracción:
> 
> Para infracciones relacionadas con las obligaciones de los responsables y encargados (como los artículos 8, 11, 25 a 39, 42 y 43), la multa puede ser de hasta 10.000.000 de euros o, si se trata de una empresa, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §15][RGPD-art-83 §16].
> 
> Para infracciones más graves, como el incumplimiento de los principios básicos de tratamiento, los derechos de los interesados, las transferencias internacionales de datos o el incumplimiento de resoluciones de la autoridad de control, la multa puede alcanzar los 20.000.000 de euros o, para empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, optándose por la mayor cantidad[RGPD-art-83 §19][RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §23][RGPD-art-83 §24][RGPD-art-83 §25][RGPD-art-83 §26].
> 
> Además, si un responsable o encargado incumple de forma intencionada o negligente varias disposiciones del Reglamento para las mismas operaciones de tratamiento, la multa total no superará la cuantía prevista para las infracciones más graves[RGPD-art-83 §14].
> 
> La legislación española (LOPDGDD) establece que las sanciones previstas en los apartados 4, 5 y 6 del artículo 83 del Reglamento se aplicarán siguiendo los criterios de graduación del apartado 2 de dicho artículo[LOPDGDD-art-76 §1]. Asimismo, la LOPDGDD añade criterios específicos para la graduación de la multa, como el carácter continuado de la infracción, la vinculación de la actividad del infractor con el tratamiento de datos, los beneficios obtenidos por la infracción, la posibilidad de que la conducta del afectado haya inducido a la infracción, la existencia de procesos de fusión posteriores, la afectación a menores, la falta de delegado de protección de datos (cuando no sea obligatorio) o el uso voluntario de mecanismos de resolución alternativa de conflictos[LOPDGDD-art-76 §2][LOPDGDD-art-76 §3][LOPDGDD-art-76 §4][LOPDGDD-art-76 §5][LOPDGDD-art-76 §6][LOPDGDD-art-76 §7][LOPDGDD-art-76 §8][LOPDGDD-art-76 §9][LOPDGDD-art-76 §10].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Esperados: RGPD-art-82 · en la búsqueda: sí · citado: sí · 23.9 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido como consecuencia de una infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, si la empresa demuestra que no es responsable del hecho que causó el daño, quedará exenta de responsabilidad.[RGPD-art-82 §3]
> 
> En situaciones donde participen varios responsables o encargados en la misma operación, cada uno de ellos será considerado responsable de todos los daños y perjuicios para asegurar que tú recibas una indemnización efectiva.[RGPD-art-82 §4] Si uno de ellos paga la indemnización total, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5]
> 
> Las acciones judiciales para reclamar esta indemnización deben presentarse ante los tribunales competentes según la normativa del Estado miembro que se indique en el artículo 79, apartado 2.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Esperados: LOPDGDD-art-7, RGPD-art-8 · en la búsqueda: sí · citado: sí · 19.2 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la regla general del Reglamento General de Protección de Datos (RGPD), que establece inicialmente los 16 años como la edad mínima para que un niño pueda dar su consentimiento por sí mismo[RGPD-art-8 §1]. Sin embargo, el RGPD permite que cada país establezca una edad inferior, siempre que no sea menor de 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, en nuestro país, el límite es de 14 años[LOPDGDD-art-7 §1]. Si el menor es menor de esa edad, el tratamiento de sus datos solo será legal si el consentimiento es otorgado o autorizado por el titular de la patria potestad o tutela[RGPD-art-8 §1][LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Esperados: LOPDGDD-art-87 · en la búsqueda: sí · citado: sí · 21.8 s

> Tu empleador puede acceder a los contenidos de los medios digitales que te proporciona para trabajar, pero solo con el objetivo de controlar el cumplimiento de tus obligaciones laborales o estatutarias y para asegurar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Sin embargo, tienes derecho a la protección de tu intimidad en el uso de esos dispositivos[LOPDGDD-art-87 §1]. Por ello, la empresa debe establecer criterios de uso que respeten los estándares mínimos de protección de tu intimidad, basándose en los usos sociales y en tus derechos legales, y en la elaboración de estas normas deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3]. Además, la empresa tiene la obligación de informarte sobre estos criterios de utilización[LOPDGDD-art-87 §5].
> 
> Si la empresa permite que uses el dispositivo para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo, definir en qué periodos de tiempo puedes usar el dispositivo para fines personales[LOPDGDD-art-87 §4].

### ¿Es legal poner cámaras para vigilar a los empleados?

Esperados: LOPDGDD-art-89 · en la búsqueda: sí · citado: sí · 29.0 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan condiciones específicas. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el Estatuto de los Trabajadores y en la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites inherentes[LOPDGDD-art-89 §1].
> 
> Para que esta vigilancia sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma expresa, clara y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el tratamiento de imágenes por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la ley[LOPDGDD-art-22 §12].
> 
> Sin embargo, existen prohibiciones y límites estrictos. Por ejemplo, nunca se permite instalar sistemas de videovigilancia en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Asimismo, si se captara la comisión flagrante de un acto ilícito, se entenderá cumplido el deber de informar si existe el dispositivo de información requerido por la ley[LOPDGDD-art-89 §2].
> 
> La ley también establece que el tratamiento de imágenes puede realizarse con la finalidad de preservar la seguridad de las personas, bienes e instalaciones[LOPDGDD-art-22 §1]. En este contexto, los datos deben suprimirse en un plazo máximo de un mes, a menos que deban conservarse para acreditar actos que atenten contra la integridad de personas o bienes, en cuyo caso deben entregarse a la autoridad competente en un plazo de setenta y dos horas[LOPDGDD-art-22 §4].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Esperados: LOPDGDD-art-88 · en la búsqueda: sí · citado: sí · 31.1 s

> No, no pueden obligarte a contestar mensajes fuera de tu horario laboral porque tienes derecho a la desconexión digital. Este derecho garantiza que se respete tu tiempo de descanso, vacaciones y permisos, así como tu intimidad personal y familiar fuera del tiempo de trabajo legal o acordado[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá del tipo de relación laboral y se buscará favorecer la conciliación entre tu vida personal y profesional. Para ello, se debe seguir lo que diga la negociación colectiva o, si no existe, lo que se acuerde entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2].
> 
> Además, la empresa tiene la obligación de crear una política interna para todos los trabajadores, incluso para los directivos. Esta política debe definir cómo se ejerce la desconexión y qué medidas de formación se darán para evitar la fatiga por el uso de herramientas tecnológicas[LOPDGDD-art-88 §3]. Esta protección se mantiene incluso si trabajas a distancia o si usas herramientas de trabajo en tu domicilio[LOPDGDD-art-88 §3].
> 
> Por su parte, la normativa española permite que los Estados miembros establezcan normas más específicas para proteger tus derechos en el trabajo, especialmente en la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben asegurar tu dignidad y transparencia en el tratamiento de tus datos[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Esperados: LOPDGDD-art-3 · en la búsqueda: sí · citado: sí · 29.5 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, así como su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, la prohibición no afectará al derecho de los herederos a acceder a los datos de carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si su padre designó expresamente a personas o instituciones para estas tareas, estas podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de personas con discapacidad, estas facultades también pueden ser ejercidas por quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades se incluyan en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Además, si se trata de contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas legitimadas podrán dar instrucciones sobre la utilización, destino o supresión de dichos contenidos[LOPDGDD-art-96 §2]. Estas personas también pueden decidir sobre el mantenimiento o la eliminación de los perfiles personales del fallecido en redes sociales o servicios equivalentes, a menos que el fallecido hubiera decidido sobre esta circunstancia, en cuyo caso se seguirán sus instrucciones[LOPDGDD-art-96 §7].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Esperados: LOPDGDD-art-90 · en la búsqueda: sí · citado: sí · 22.0 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-90 §1].
> 
> Para que esto sea legal, la empresa tiene la obligación de informarte de forma previa, clara e inequívoca sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].
> 
> Los apartados proporcionados no especifican qué límites legales o funciones de control exactas están permitidas, por lo que falta información sobre qué actividades específicas de control están autorizadas por el Estatuto de los Trabajadores o la legislación de función pública para determinar qué puede y qué no puede vigilar la empresa exactamente.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Esperados: LOPDGDD-art-22 · en la búsqueda: sí · citado: sí · 36.0 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para demostrar la comisión de actos que afecten a la integridad de personas, bienes o instalaciones, se podrán guardar por más tiempo[LOPDGDD-art-22 §4]. En ese caso específico, el responsable debe poner las grabaciones a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que la grabación existe[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Esperados: LOPDGDD-art-23 · en la búsqueda: sí · citado: sí · 31.3 s

> Puedes dejar de recibir publicidad mediante el uso de sistemas de exclusión publicitaria, los cuales permiten el tratamiento de tus datos para evitar que se te envíen comunicaciones comerciales si has manifestado tu negativa u oposición a recibirlas[LOPDGDD-art-23 §1]. Estos sistemas pueden ser generales o sectoriales, y pueden incluir servicios de preferencia para limitar la recepción de mensajes de empresas específicas[LOPDGDD-art-23 §2].
> 
> Las empresas que gestionan estos sistemas deben comunicar su creación y cómo puedes unirte a ellos a la autoridad de control, la cual publicará esta información en su sede electrónica[LOPDGDD-art-23 §2][LOPDGDD-art-23 §3][LOPDGDD-art-23 §4]. Cuando manifiestes a una empresa que no quieres recibir publicidad, esta tiene la obligación de informarte sobre los sistemas de exclusión existentes, pudiendo remitirte a la información publicada por la autoridad[LOPDGDD-art-23 §5].
> 
> Quienes realicen mercadotecnia directa deben consultar estos sistemas antes de actuar y excluir tus datos si has mostrado oposición, aunque no es necesario consultar el sistema si ya has dado tu consentimiento para recibir la comunicación[LOPDGDD-art-23 §6][LOPDGDD-art-23 §7].
> 
> En cuanto a tus derechos, el RGPD establece que tienes derecho a oponerte en cualquier momento al tratamiento de tus datos para fines de mercadotecnia directa, incluida la elaboración de perfiles relacionados con dicha publicidad[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho, el tratamiento de tus datos para esos fines debe cesar inmediatamente[RGPD-art-21 §3]. Además, este derecho debe informarse claramente al interesado en el momento de la primera comunicación[RGPD-art-21 §4].
> 
> La LOPDGDD complementa y especifica estos derechos en el entorno digital al otorgarte el derecho a que los motores de búsqueda eliminen de los resultados de búsqueda por tu nombre los enlaces que contengan información tuya que sea inadecuada, inexacta, no pertinente o excesiva[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información en la página web original es legalmente conservable[LOPDGDD-art-93 §3].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Esperados: LOPDGDD-art-24 · en la búsqueda: sí · citado: sí · 22.9 s

> Los tratamientos de datos personales que sean necesarios para proteger a las personas que informen sobre infracciones normativas son legales[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben realizarse siguiendo lo establecido en el Reglamento (UE) 2016/679 (RGPD), en la propia ley española (LOPDGDD) y en la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Esperados: LOPDGDD-art-72 · en la búsqueda: sí · citado: sí · 59.0 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, la normativa establece que las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Esperados: LOPDGDD-art-93, RGPD-art-17 · en la búsqueda: sí · citado: sí · 23.8 s

> Puedes solicitar que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. También puedes pedir la supresión si tus circunstancias personales demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces[LOPDGDD-art-93 §2].
> 
> Este derecho se aplica incluso si la información sigue siendo legalmente válida en el sitio web original donde está publicada[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impide que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho al olvido si la retención de tus datos infringe la normativa, especialmente si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público o fines de investigación y archivo[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Esperados: LOPDGDD-art-32 · en la búsqueda: no · citado: no · 19.3 s

> El encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable del tratamiento[LOPDGDD-art-33 §6].
> 
> Por otro lado, si existe una obligación legal que obligue a su conservación, los datos no deben ser destruidos y deben ser devueltos al responsable, quien se encargará de garantizar que se conserven mientras esa obligación continúe vigente[LOPDGDD-art-33 §5].
> 
> El responsable del tratamiento es quien debe decidir si, al terminar los servicios del encargado, los datos deben ser destruidos, devueltos a él o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
