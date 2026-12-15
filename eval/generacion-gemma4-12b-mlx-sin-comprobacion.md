# Evaluación de la generación: `gemma4:12b-mlx`

Proveedor `openai-compatible` · 32 preguntas · 6 artículos de contexto · comprobación previa desactivada · sin agente. Generado con `rgpd-rag eval-answers`.

| Métrica | Valor |
|---|---|
| Respuestas con error | 0 |
| Respondidas / «no basta» | 32 / 0 |
| Respondidas con al menos una cita | 100% |
| Citas válidas / inventadas | 310 / 1 |
| **Con el artículo esperado en la búsqueda inicial (28)** | |
| · lo cita | 100% |
| · «no basta» (falsa alarma) | 0% |
| **Sin el artículo esperado en la búsqueda inicial (4)** | |
| · recuperada: lo cita igualmente (agente) | 0 |
| · «no basta» | 0% |
| · respondida sin él (puede engañar) | 4 |
| Agente usado / encontró regla | 0 / 0 |
| Tiempo total, mediana / máximo | 17.2 s / 31.4 s |
| Comprobación, mediana | — |
| Agente, mediana | — |

## Respuestas

### ¿Qué cuenta como dato personal?

Esperados: RGPD-art-4 · en la búsqueda: sí · citado: sí · 22.0 s

> Se considera dato personal toda información sobre una persona física identificada o identificable[RGPD-art-4 §2]. Una persona es identificable cuando su identidad puede determinarse, directa o indirectamente, mediante un identificador como su nombre, número de identificación, datos de localización, un identificador en línea o elementos propios de su identidad física, fisiológica, genética, psíquica, económica, cultural o social[RGPD-art-4 §2].
> 
> Los principios de protección de datos se aplican a esta información, incluyendo los datos seudonimizados, ya que estos pueden atribuirse a una persona física mediante el uso de información adicional[RGPD-cons-26 §1]. Para saber si una persona es identificable, se deben considerar todos los medios que razonablemente pueda usar el responsable del tratamiento o cualquier otra persona, teniendo en cuenta factores objetivos como el coste y el tiempo necesarios, así como la tecnología disponible y los avances tecnológicos[RGPD-cons-26 §1].
> 
> Por el contrario, el Reglamento no se aplica a la información anónima, es decir, aquella que no guarda relación con una persona identificada o identificable, ni a los datos que se conviertan en anónimos de forma que el interesado deje de ser identificable[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Esperados: RGPD-art-5 · en la búsqueda: sí · citado: sí · 15.3 s

> Cualquier empresa que trate datos debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1]. Además, los datos deben recogerse con fines específicos, explícitos y legítimos, y no pueden usarse después para fines incompatibles con los originales[RGPD-art-5 §3].
> 
> Es obligatorio aplicar el principio de minimización de datos, por lo que la información debe ser adecuada, pertinente y limitada estrictamente a lo necesario para los fines previstos[RGPD-art-5 §4]. Asimismo, la empresa debe garantizar la exactitud de los datos, adoptando medidas para que los datos inexactos se rectifiquen o supriman sin demora[RGPD-art-5 §5].
> 
> En cuanto a la conservación, los datos deben mantenerse por un periodo no mayor al necesario para los fines del tratamiento[RGPD-art-5 §6]. Para asegurar esto, el responsable debe establecer plazos de supresión o revisión periódica y garantizar que los datos no se guarden más tiempo del necesario[RGPD-cons-39 §1]. También se debe asegurar la integridad y confidencialidad de la información mediante medidas técnicas y organizativas que protejan contra el acceso no autorizado, la pérdida o el daño accidental[RGPD-art-5 §7].
> 
> Finalmente, la empresa debe cumplir con el principio de responsabilidad proactiva, lo que significa que es responsable de cumplir con todos estos principios y debe ser capaz de demostrarlo[RGPD-art-5 §8]. Para lograrlo, se recomienda aplicar medidas de protección desde el diseño y por defecto, como reducir al máximo el tratamiento de datos o seudonimizarlos lo antes posible[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Esperados: RGPD-art-6 · en la búsqueda: no · citado: no · 16.2 s

> El tratamiento de datos puede ser legal sin consentimiento cuando sea necesario para proteger un interés vital para la vida del interesado o de otra persona, siempre que no se pueda basar en otra base jurídica[RGPD-cons-46 §1]. Esto incluye situaciones de emergencia humanitaria, como el control de epidemias o catástrofes naturales[RGPD-cons-46 §1].
> 
> También es legal tratar datos cuando el tratamiento sea necesario para cumplir una misión de interés público, para el ejercicio de poderes públicos o por motivos de intereses legítimos del responsable o de un tercero[RGPD-cons-69 §1]. En estos casos, el responsable debe demostrar que sus intereses legítimos imperiosos prevalecen sobre los derechos del interesado, quien mantiene el derecho a oponerse[RGPD-cons-69 §1].
> 
> El tratamiento es lícito cuando se realice para fines de interés público, como en el ámbito de la legislación laboral, la protección social, la seguridad y la salud pública, o para la prevención de enfermedades transmisibles[RGPD-cons-52 §1]. También se permite para fines de archivo en interés público, investigación científica, fines estadísticos o para la defensa de reclamaciones judiciales o administrativas[RGPD-cons-52 §1].
> 
> Además, se puede tratar información sin consentimiento si el tratamiento es compatible con los fines originales de la recogida de datos[RGPD-cons-50 §1]. Para determinar esta compatibilidad, se debe considerar la relación entre los fines, el contexto de la recogida, las expectativas del interesado y las garantías existentes[RGPD-cons-50 §1]. Si el tratamiento se basa en el Derecho de la Unión o de los Estados miembros para salvaguardar objetivos de interés público general, el responsable puede tratar los datos independientemente de la compatibilidad de los fines, siempre que se informe al interesado y se respeten sus derechos[RGPD-cons-50 §2].
> 
> Por último, la comunicación de datos a la autoridad competente por actos delictivos o amenazas a la seguridad pública se considera un interés legítimo del responsable[RGPD-cons-50 §2].
> 
> Los apartados proporcionados no mencionan casos específicos de tratamiento sin consentimiento fuera de los ya explicados, como por ejemplo el cumplimiento de un contrato o el interés legítimo en situaciones comerciales estándar, ya que el texto se centra en intereses vitales, públicos y excepciones de categorías especiales.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Esperados: RGPD-art-7 · en la búsqueda: sí · citado: sí · 11.6 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario se eche atrás no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, la ley exige que retirar el consentimiento sea tan fácil como darlo[RGPD-art-7 §3].
> 
> Antes de que el usuario dé su consentimiento, el responsable del tratamiento tiene la obligación de informarle de que tiene este derecho a retirarlo[RGPD-art-7 §3].

### ¿Puede una app guardar datos de salud de sus usuarios?

Esperados: RGPD-art-9, LOPDGDD-art-9 · en la búsqueda: no · citado: no · 25.6 s

> Sí, una aplicación puede guardar datos de salud de sus usuarios, pero debe hacerlo bajo condiciones muy estrictas. El Reglamento General de Protección de Datos (RGPD) define los datos de salud como categorías especiales que requieren una protección reforzada[RGPD-cons-53 §1]. Estos datos incluyen cualquier información sobre el estado físico o mental pasado, presente o futuro del usuario, así como datos genéticos, muestras biológicas y cualquier dato que identifique de manera única a una persona en el ámbito sanitario[RGPD-cons-35 §1].
> 
> El tratamiento de estos datos solo está permitido cuando sea necesario para lograr fines que beneficien a las personas y a la sociedad[RGPD-cons-53 §1]. Por ejemplo, se permite su uso para la gestión de servicios sanitarios, la investigación científica, fines estadísticos o por razones de interés público en el ámbito de la salud pública[RGPD-cons-53 §1]. Además, el RGPD permite excepciones para el tratamiento de estos datos cuando se establezca en el Derecho de la Unión o de los Estados miembros, especialmente en ámbitos como la legislación laboral, la protección social o la seguridad y supervisión sanitaria[RGPD-cons-52 §1].
> 
> En el caso específico de la salud pública, el tratamiento puede realizarse sin el consentimiento del interesado por razones de interés público, siempre que se apliquen medidas específicas para proteger los derechos de las personas[RGPD-cons-54 §1]. No obstante, este tratamiento no debe permitir que terceros, como empresas de seguros o bancos, utilicen esos datos para otros fines[RGPD-cons-54 §1].
> 
> La normativa española (LOPDGDD) aclara que los tratamientos de datos de salud y genéticos están amparados por el RGPD cuando se ajusten a leyes específicas, como la Ley General de Sanidad o la Ley de Investigación Biomédica[LOPDGDD-da-17 §1][LOPDGDD-da-17 §2][LOPDGDD-da-17 §7]. Si la aplicación se usa para investigación, la ley española exige que el interesado otorgue su consentimiento, salvo en situaciones de excepcional relevancia para la salud pública[LOPDGDD-da-17 §13][LOPDGDD-da-17 §14].
> 
> Finalmente, la aplicación debe garantizar que los usuarios puedan acceder a sus datos con facilidad[RGPD-cons-63 §1]. El responsable del tratamiento debe informar sobre los fines del tratamiento, el plazo de conservación y los destinatarios de los datos[RGPD-cons-63 §1]. Si la aplicación maneja una gran cantidad de información, debe permitir que el usuario especifique qué datos desea consultar antes de que se le facilite la información[RGPD-cons-63 §1].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Esperados: RGPD-art-13, LOPDGDD-art-11 · en la búsqueda: sí · citado: sí · 21.3 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle información en el momento de la recogida[RGPD-art-13 §1][RGPD-cons-61 §1]. Esta información debe garantizar un tratamiento leal y transparente[RGPD-cons-60 §1] e incluye la identidad y datos de contacto del responsable y, si existe, del delegado de protección de datos[RGPD-art-13 §2][RGPD-art-13 §3].
> 
> También debes informar sobre los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4]. Si el tratamiento se basa en intereses legítimos, debes especificar cuáles son[RGPD-art-13 §5]. Además, debes indicar quiénes son los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6] y, si vas a transferir datos a un tercer país u organización internacional, debes informar sobre la intención de hacerlo y las garantías aplicables[RGPD-art-13 §7].
> 
> Es obligatorio informar sobre el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. El cliente debe conocer sus derechos a acceder, rectificar, suprimir, limitar el tratamiento u oponerse a él, así como el derecho a la portabilidad[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11]. También debe indicarse el derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la comunicación de los datos es un requisito legal o contractual, debes informar si el cliente está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-art-13 §13]. Asimismo, debes informar sobre la existencia de decisiones automatizadas o elaboración de perfiles, explicando la lógica aplicada y las consecuencias previstas[RGPD-art-13 §14].
> 
> Finalmente, si planeas usar los datos para un fin distinto al que se recogieron originalmente, debes informar sobre ese nuevo fin y cualquier otra información relevante antes de realizar dicho tratamiento[RGPD-art-13 §15][RGPD-cons-61 §1].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Esperados: RGPD-art-12 · en la búsqueda: sí · citado: sí · 19.7 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de información o actuación sobre tus derechos[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede ampliarse otros dos meses en casos necesarios, teniendo en cuenta la complejidad y el número de solicitudes recibidas[RGPD-art-12 §3]. Si la empresa decide prorrogar el plazo, debe informarte de ello en el plazo de un mes desde que recibió tu solicitud, explicando los motivos de la demora[RGPD-art-12 §3].
> 
> Si la empresa no da curso a tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, indicando las razones por las que no actúa y la posibilidad de presentar una reclamación ante una autoridad de control o ejercer acciones judiciales[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Esperados: RGPD-art-17, LOPDGDD-art-15 · en la búsqueda: sí · citado: sí · 24.5 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que fueron recogidos o tratados originalmente[RGPD-art-17 §2]. También puedes exigir su borrado si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Además, tienes derecho a que se supriman los datos cuando se cumpla una obligación legal de la Unión o de los Estados miembros, o cuando se hayan obtenido en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §6][RGPD-art-17 §7].
> 
> Sin embargo, existen excepciones. No puedes exigir la supresión si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación científica, o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el ámbito específico de las redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1] y también aquellos que terceros hayan publicado sobre ti si son inadecuados, inexactos, no pertinentes, excesivos o han quedado desactualizados por el paso del tiempo[LOPDGDD-art-94 §2]. Si eres menor de edad, el prestador debe borrar tus datos sin demora por tu simple solicitud[LOPDGDD-art-94 §5].
> 
> Si los datos fueron publicados por terceros, el derecho de supresión se aplica siempre que tus derechos prevalezcan sobre el mantenimiento de los datos por el servicio[LOPDGDD-art-94 §3], excepto en el caso de datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Si los datos ya han sido hechos públicos, el responsable debe tomar medidas razonables, según la tecnología disponible, para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces o copias[RGPD-art-17 §8][RGPD-cons-66 §1].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Esperados: RGPD-art-20, LOPDGDD-art-17 · en la búsqueda: sí · citado: sí · 14.8 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Este derecho de portabilidad se aplica siempre que el tratamiento de tus datos se realice por medios automatizados[RGPD-art-20 §3] y que la base legal para usarlos sea tu consentimiento o la ejecución de un contrato[RGPD-art-20 §2]. El objetivo es que puedas llevarte tus datos a otro responsable del tratamiento sin que la empresa original te lo impida[RGPD-art-20 §1].
> 
> Es importante tener en cuenta que este derecho no se aplica si el tratamiento de los datos es necesario para cumplir una misión de interés público o para el ejercicio de poderes públicos[RGPD-art-20 §5]. Además, el ejercicio de este derecho no puede afectar negativamente a los derechos y libertades de otras personas[RGPD-art-20 §6].
> 
> El Reglamento aclara que este derecho no obliga a la empresa a adoptar o mantener sistemas de tratamiento que sean técnicamente compatibles[RGPD-cons-68 §1]. Tampoco se aplica cuando el tratamiento tenga una base jurídica distinta al consentimiento o al contrato[RGPD-cons-68 §1]. Por último, el derecho a la portabilidad no sustituye ni afecta a tu derecho a que se supriman tus datos[RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Esperados: RGPD-art-22, LOPDGDD-art-18 · en la búsqueda: sí · citado: sí · 19.3 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta decisión produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento[RGPD-art-22 §3], si está autorizada por el Derecho de la Unión o de los Estados miembros[RGPD-art-22 §4] o si has dado tu consentimiento explícito[RGPD-art-22 §5].
> 
> En estos casos permitidos, el responsable del tratamiento debe garantizar que puedes recibir intervención humana, expresar tu punto de vista e impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir información específica para ti y garantizarse que se aplican medidas para corregir errores y evitar efectos discriminatorios[RGPD-cons-71 §2].
> 
> En el ámbito de los sistemas de información crediticia, se presume lícito el tratamiento de datos sobre incumplimientos de obligaciones financieras siempre que se cumplan requisitos como que los datos sean deudas ciertas y vencidas, y que el acreedor te haya informado de la posibilidad de inclusión en el sistema[LOPDGDD-art-20 §1][LOPDGDD-art-20 §2][LOPDGDD-art-20 §3][LOPDGDD-art-20 §4]. No obstante, esta presunción de legalidad no se aplica si la entidad utiliza información adicional para realizar un perfilado del deudor mediante técnicas de calificación crediticia[LOPDGDD-art-20 §12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Esperados: RGPD-art-25 · en la búsqueda: sí · citado: sí · 13.1 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas desde el momento en que se determinan los medios de tratamiento y durante el propio tratamiento[RGPD-art-25 §1]. Estas medidas deben estar diseñadas para aplicar de forma efectiva los principios de protección de datos, como la minimización de datos y la seudonimización, con el objetivo de proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Esto implica que el responsable debe garantizar que, por defecto, solo se traten los datos personales que sean estrictamente necesarios para cada fin específico[RGPD-art-25 §2]. Estas medidas deben controlar la cantidad de datos recogidos, cuánto tiempo se conservan y quién puede acceder a ellos, asegurando que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Para lograr esto, se deben adoptar políticas internas y medidas que aseguren el cumplimiento de los principios de protección de datos desde el diseño y por defecto[RGPD-cons-78 §1]. Estas acciones pueden incluir reducir al máximo el tratamiento de datos, seudonimizar la información lo antes posible, dar transparencia a las funciones de tratamiento y permitir que los interesados supervisen cómo se usan sus datos[RGPD-cons-78 §1].
> 
> Además, se fomenta que los productores de aplicaciones, servicios y productos que se basen en el tratamiento de datos tengan en cuenta el derecho a la protección de datos durante su desarrollo[RGPD-cons-78 §1]. El objetivo es que los responsables y encargados del tratamiento puedan cumplir con sus obligaciones legales gracias a que el producto ha sido diseñado considerando el estado de la técnica[RGPD-cons-78 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Esperados: RGPD-art-28, LOPDGDD-art-33 · en la búsqueda: sí · citado: sí · 20.7 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe estar por escrito o en formato electrónico y debe vincularlo legalmente respecto de usted[RGPD-art-28 §18][RGPD-art-28 §3].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas[RGPD-art-28 §4], garantizar que el personal autorizado respete la confidencialidad[RGPD-art-28 §5] y tomar todas las medidas necesarias de seguridad[RGPD-art-28 §6].
> 
> El proveedor también debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8], ayudarle a cumplir con las obligaciones de seguridad y notificación de brechas[RGPD-art-28 §9] y a proporcionarle toda la información necesaria para demostrar el cumplimiento de estas obligaciones o para permitir auditorías[RGPD-art-28 §11]. Al finalizar el servicio, el proveedor deberá devolverle o borrar los datos según usted lo solicite[RGPD-art-28 §10].
> 
> Si este proveedor decide contratar a otro subencargado, el contrato debe imponerle a este último las mismas obligaciones de protección de datos que usted le impuso al primer proveedor[RGPD-art-28 §13]. El proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese subencargado[RGPD-art-28 §13].
> 
> Para facilitar la redacción, puede utilizar las cláusulas contractuales tipo aprobadas por la Comisión o por una autoridad de control[RGPD-art-28 §15][RGPD-art-28 §16][RGPD-art-28 §17]. No obstante, el uso de estas cláusulas no le impide incluir garantías adicionales o un contrato más amplio, siempre que no contradigan las cláusulas tipo ni limiten los derechos de los interesados[RGPD-cons-109 §1].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Esperados: RGPD-art-30, LOPDGDD-art-31 · en la búsqueda: sí · citado: sí · 15.1 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española refuerza esta obligación indicando que el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias que marca el Reglamento[LOPDGDD-art-31 §1][LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio o actualización que hagas en este registro[LOPDGDD-art-31 §3].
> 
> Es importante que este registro sea transparente y claro, ya que el tratamiento de datos debe ser lícito y leal[RGPD-cons-39 §1]. Esto implica que debes determinar fines específicos y legítimos en el momento de la recogida de datos, asegurándote de que estos sean adecuados y se limiten a lo estrictamente necesario[RGPD-cons-39 §1].
> 
> Por último, debes tener en cuenta que esta obligación de registro puede no aplicarse a empresas o asociaciones que empleen a menos de 250 personas, a menos que el tratamiento sea recurrente, incluya categorías especiales de datos o suponga un riesgo para los derechos de las personas[RGPD-art-30 §5].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Esperados: RGPD-art-33 · en la búsqueda: sí · citado: sí · 17.3 s

> En caso de que se haya producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la situación a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento de la violación[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Si no es posible realizar la notificación en ese plazo de 72 horas, se debe indicar el motivo de la demora[RGPD-art-33 §1]. No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la violación al interesado sin dilación indebida[RGPD-cons-86 §1]. Esto debe hacerse para que la persona pueda tomar las precauciones necesarias, describiendo la naturaleza de la violación y dando recomendaciones para mitigar los efectos negativos[RGPD-cons-86 §1].
> 
> El responsable del tratamiento debe documentar cualquier violación de la seguridad, incluyendo los hechos, sus efectos y las medidas correctivas adoptadas[RGPD-art-33 §9]. Asimismo, se debe verificar que se han aplicado las protecciones tecnológicas y medidas organizativas adecuadas para detectar la violación e informar rápidamente[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Esperados: RGPD-art-34 · en la búsqueda: sí · citado: sí · 15.5 s

> Sí, es obligatorio comunicar la violación de la seguridad a las personas afectadas cuando sea probable que esta suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, explicando la naturaleza de la violación y detallando, como mínimo, el contacto del delegado de protección de datos o punto de contacto, las posibles consecuencias de la violación y las medidas adoptadas o propuestas para solucionar el problema y mitigar sus efectos[RGPD-art-34 §2][RGPD-cons-86 §1].
> 
> Sin embargo, no será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de protección técnicas y organizativas adecuadas (como el cifrado) que hicieron los datos ininteligibles para terceros, si se tomaron medidas posteriores que garantizan que ya no exista la probabilidad de que se produzca ese alto riesgo, o si el aviso supusiera un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública o medida equivalente[RGPD-art-34 §3][RGPD-art-34 §4][RGPD-art-34 §5][RGPD-art-34 §6].
> 
> Es importante tener en cuenta que la autoridad de control puede exigir que se realice la comunicación si considera que existe la probabilidad de un alto riesgo, incluso si el responsable cree que no es necesario[RGPD-art-34 §7]. Además, el responsable debe verificar que se han aplicado las protecciones adecuadas para detectar la violación y que la notificación se hace considerando la gravedad y las consecuencias para el interesado[RGPD-cons-87 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Esperados: RGPD-art-35, LOPDGDD-art-28 · en la búsqueda: sí · citado: sí · 16.9 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, suponga un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la particular gravedad y probabilidad del riesgo considerando la naturaleza, ámbito, contexto y fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir la descripción de las operaciones previstas, su finalidad, la necesidad y proporcionalidad del tratamiento, y una valoración de los riesgos para los interesados[RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. También es necesario identificar las medidas, garantías y mecanismos de seguridad para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> Además, el responsable debe evaluar los riesgos inherentes para garantizar la seguridad y evitar infracciones, considerando factores como el estado de la técnica y el coste de aplicación de las medidas de seguridad[RGPD-cons-83 §1]. En este proceso, el responsable debe solicitar el asesoramiento del delegado de protección de datos, si existe[RGPD-art-35 §2], y puede solicitar la opinión de los interesados o sus representantes cuando sea posible[RGPD-art-35 §16].

### ¿Qué empresas están obligadas a tener un DPO?

Esperados: RGPD-art-37, LOPDGDD-art-34 · en la búsqueda: sí · citado: sí · 24.8 s

> Las empresas y organizaciones están obligadas a designar un delegado de protección de datos (DPO) cuando el tratamiento de datos lo realice una autoridad u organismo público, salvo los tribunales en ejercicio de su función judicial[RGPD-art-37 §2]. También es obligatorio cuando las actividades principales del responsable o encargado consistan en operaciones que, por su naturaleza, alcance o fines, requieran una observación habitual y sistemática de interesados a gran escala[RGPD-art-37 §3], o cuando se trate de un tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §4].
> 
> La normativa española amplía esta obligación a entidades específicas[LOPDGDD-art-34 §1]. Entre ellas se incluyen los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes y universidades públicas y privadas[LOPDGDD-art-34 §3], y las entidades que exploten redes o presten servicios de comunicaciones electrónicas que traten datos personales a gran escala de forma habitual y sistemática[LOPDGDD-art-34 §4].
> 
> También están obligadas las entidades que elaboren perfiles de usuarios a gran escala en servicios de la sociedad de la información[LOPDGDD-art-34 §5], las entidades de crédito reguladas por la Ley 10/2014[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], y las empresas de servicios de inversión reguladas por la legislación del Mercado de Valores[LOPDGDD-art-34 §9].
> 
> La obligación se extiende a los distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], a las entidades responsables de ficheros comunes para la evaluación de solvencia o prevención de fraude[LOPDGDD-art-34 §11], y a las que realicen actividades de publicidad y prospección comercial que impliquen la elaboración de perfiles o se basen en las preferencias de los interesados[LOPDGDD-art-34 §12]. Asimismo, deben designarlo los centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos mediante canales electrónicos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Esperados: RGPD-art-44, RGPD-art-45, RGPD-art-46 · en la búsqueda: no · citado: no · 17.0 s

> Para transferir datos personales a un país fuera de la Unión Europea, como Estados Unidos, debes cumplir con las condiciones establecidas en el Reglamento para asegurar que el nivel de protección de las personas no se vea disminuido[RGPD-cons-101 §1]. Esto significa que la transferencia solo puede realizarse si cumples con las disposiciones específicas del Reglamento sobre transferencias a terceros países u organizaciones internacionales[RGPD-cons-101 §1].
> 
> Si no existe una decisión oficial que confirme que el país de destino ofrece una protección adecuada, es obligatorio que tú, como responsable o encargado del tratamiento, implementes medidas para compensar esa falta de protección[RGPD-cons-108 §1]. Estas garantías pueden incluir el uso de normas corporativas vinculantes, cláusulas tipo aprobadas por la Comisión o por una autoridad de control, o cláusulas contractuales autorizadas por una autoridad de control[RGPD-cons-108 §1].
> 
> Estas garantías deben asegurar que los interesados puedan ejercer sus derechos y tener acceso a acciones legales efectivas, incluyendo el derecho a una reparación administrativa o judicial y a reclamar una indemnización, ya sea en la Unión o en el tercer país[RGPD-cons-108 §1]. Además, las medidas deben respetar los principios generales de protección de datos, así como los principios de protección desde el diseño y por defecto[RGPD-cons-108 §1].
> 
> Si la transferencia se realiza entre entidades de un mismo grupo empresarial para fines administrativos internos, como el tratamiento de datos de clientes, puedes tener un interés legítimo en hacerlo, aunque los principios generales de protección de datos para transferencias a países terceros siguen aplicándose[RGPD-cons-48 §1].
> 
> Por otro lado, si la transferencia se debe a una orden judicial o administrativa de un tercer país que no se basa en un tratado de asistencia judicial mutua, esta solo podrá autorizarse si se cumplen las condiciones del Reglamento, por ejemplo, cuando la comunicación sea necesaria por una razón importante de interés público reconocida por el Derecho de la Unión o de los Estados miembros[RGPD-cons-115 §1].
> 
> Los apartados proporcionados no indican qué medidas específicas o cláusulas exactas debes firmar para el caso concreto de Estados Unidos, ya que el texto menciona que existen "cláusulas tipo" o "normas corporativas" sin detallar cuáles son las vigentes para ese país.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Esperados: RGPD-art-83 · en la búsqueda: sí · citado: sí · 31.4 s

> Las multas por incumplir la protección de datos dependen de la gravedad de la infracción cometida. El Reglamento General de Protección de Datos (RGPD) establece dos niveles principales de sanciones económicas.
> 
> Para las infracciones relacionadas con las obligaciones del responsable y el encargado, así como con las obligaciones de los organismos de certificación y de la autoridad de control, la multa puede ser de hasta 10.000.000 de euros o, si se trata de una empresa, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §15][RGPD-art-83 §16][RGPD-art-83 §17][RGPD-art-83 §18].
> 
> Por otro lado, las infracciones más graves, como el incumplimiento de los principios básicos de tratamiento, los derechos de los interesados, las transferencias internacionales de datos o el incumplimiento de las resoluciones de la autoridad de control, pueden alcanzar multas de hasta 20.000.000 de euros o, para las empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, optándose por la cifra más alta[RGPD-art-83 §19][RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §23][RGPD-art-83 §24][RGPD-art-83 §25][RGPD-art-83 §26].
> 
> La autoridad de control debe garantizar que estas multas sean efectivas, proporcionadas y disuasorias[RGPD-art-83 §1]. Para decidir la cantidad exacta, se tendrán en cuenta factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para reparar el daño, el grado de responsabilidad, las infracciones anteriores, la cooperación con la autoridad, las categorías de datos afectados, la forma en que la autoridad se enteró de la infracción y la adhesión a códigos de conducta[RGPD-art-83 §2][RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> Además, la ley española (LOPDGDD) añade criterios específicos para graduar estas sanciones, como el carácter continuado de la infracción, la vinculación de la actividad del infractor con el tratamiento de datos, los beneficios obtenidos por la infracción, la posibilidad de que la conducta del afectado haya inducido a la infracción, la existencia de procesos de fusión posteriores, la afectación a menores, la falta de un delegado de protección de datos cuando fuera obligatorio y el uso voluntario de mecanismos de resolución alternativa de conflictos[LOPDGDD-art-76 §2][LOPDGDD-art-76 §3][LOPDGDD-art-76 §4][LOPDGDD-art-76 §5][LOPDGDD-art-76 §6][LOPDGDD-art-76 §7][LOPDGDD-art-76 §8][LOPDGDD-art-76 §9][LOPDGDD-art-76 §10].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Esperados: RGPD-art-82 · en la búsqueda: sí · citado: sí · 14.9 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que hayan sido consecuencia de una infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, el encargado del tratamiento solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó los daños, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno de ellos será considerado responsable de todos los daños para asegurar que tú puedas recibir una indemnización efectiva.[RGPD-art-82 §4]
> 
> En el caso de que varios responsables sean responsables de los daños, cada uno será responsable de la totalidad de la indemnización, aunque si uno de ellos ya ha pagado el total del perjuicio, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Esperados: LOPDGDD-art-7, RGPD-art-8 · en la búsqueda: sí · citado: sí · 11.6 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos personales en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la del Reglamento General de Protección de Datos (RGPD), que establece inicialmente una edad de 16 años para que el consentimiento sea válido sin intervención de los padres[RGPD-art-8 §1]. Sin embargo, el RGPD permite que cada país fije una edad menor, siempre que no sea inferior a los 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, la ley española fija el límite en los 14 años[LOPDGDD-art-7 §1]. Si el menor tiene menos de esa edad, el tratamiento de sus datos solo será legal si el consentimiento lo otorga el titular de la patria potestad o tutela[LOPDGDD-art-7 §3]. En estos casos, el responsable del tratamiento debe hacer esfuerzos razonables para verificar que dicho consentimiento ha sido dado por los padres o tutores[RGPD-art-8 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Esperados: LOPDGDD-art-87 · en la búsqueda: sí · citado: sí · 12.9 s

> Tu empleador puede acceder a los contenidos de los medios digitales que te proporciona para el trabajo, pero solo con el objetivo de controlar el cumplimiento de tus obligaciones laborales o estatutarias y para asegurar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Los trabajadores tienen derecho a la protección de su intimidad en el uso de estos dispositivos[LOPDGDD-art-87 §1]. Por ello, la empresa debe establecer reglas de uso que respeten los estándares mínimos de protección de tu intimidad, basándose en los usos sociales y en tus derechos legales, y en las que deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3].
> 
> Si la empresa permite que uses el dispositivo para fines privados, el acceso a su contenido requiere que se especifiquen claramente qué usos están autorizados y que se garanticen medidas para proteger tu intimidad, como definir qué períodos puedes usar el equipo para asuntos personales[LOPDGDD-art-87 §4]. Además, la empresa tiene la obligación de informarte sobre estos criterios de uso[LOPDGDD-art-87 §5].

### ¿Es legal poner cámaras para vigilar a los empleados?

Esperados: LOPDGDD-art-89 · en la búsqueda: sí · citado: sí · 18.4 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan ciertas condiciones. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control previstas en el Estatuto de los Trabajadores y en la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites inherentes[LOPDGDD-art-89 §1].
> 
> Para que esta vigilancia sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma expresa, clara y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el tratamiento de imágenes debe tener como finalidad preservar la seguridad de las personas, bienes e instalaciones[LOPDGDD-art-22 §1].
> 
> Existen limitaciones importantes: no se pueden instalar sistemas de videovigilancia en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Asimismo, si se captan imágenes de la vía pública, estas deben ser imprescindibles para la finalidad de seguridad, salvo que sea necesario para garantizar la seguridad de bienes o infraestructuras estratégicas, y en ningún caso se puede captar el interior de un domicilio privado[LOPDGDD-art-22 §2][LOPDGDD-art-22 §3].
> 
> Los datos captados deben suprimirse en un plazo máximo de un mes, a menos que sea necesario conservarlos para acreditar la comisión de actos que atenten contra la integridad de personas, bienes o instalaciones[LOPDGDD-art-22 §4]. En ese caso especial, las imágenes deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se conozca su existencia[LOPDGDD-art-22 §4].

Citas descartadas: LOPDGDD-art-89.12

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Esperados: LOPDGDD-art-88 · en la búsqueda: sí · citado: sí · 17.1 s

> No, no pueden obligarte a contestar mensajes de trabajo fuera de tu horario laboral. Tienes derecho a la desconexión digital para garantizar que se respete tu tiempo de descanso, permisos y vacaciones, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá del tipo de relación laboral y se decidirá mediante la negociación colectiva o, si no existe, mediante un acuerdo entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2].
> 
> Para asegurar este derecho, el empleador debe crear una política interna dirigida a todos los trabajadores, incluso a los directivos. Esta política debe definir cómo se ejerce la desconexión y establecer acciones de formación para evitar la fatiga informática por el uso de herramientas tecnológicas[LOPDGDD-art-88 §3]. Esta protección se mantiene incluso si trabajas a distancia o si usas herramientas de trabajo en tu domicilio[LOPDGDD-art-88 §3].
> 
> Además, la ley española permite que los Estados miembros establezcan normas específicas para proteger los derechos de los trabajadores en el ámbito laboral, como la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben garantizar la dignidad humana y la transparencia en el tratamiento de datos[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Esperados: LOPDGDD-art-3 · en la búsqueda: sí · citado: sí · 17.2 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, y también su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, los herederos solo podrían acceder a los datos de carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si el fallecido había designado específicamente a personas o instituciones para estas tareas, estas podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de menores fallecidos, estas facultades pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5]. Si se trata de personas con discapacidad, también pueden ejercer estas facultades quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades estén incluidas en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Además, si se trata de contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas legitimadas pueden solicitar el acceso y dar instrucciones sobre el uso, destino o supresión de esos contenidos[LOPDGDD-art-96 §2]. Estas personas también pueden decidir sobre el mantenimiento o la eliminación de los perfiles en redes sociales, a menos que el fallecido haya dejado instrucciones específicas sobre esta cuestión[LOPDGDD-art-96 §7].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Esperados: LOPDGDD-art-90 · en la búsqueda: sí · citado: sí · 11.3 s

> Sí, la empresa puede tratar los datos obtenidos a través de sistemas de geolocalización para realizar funciones de control de los trabajadores[LOPDGDD-art-90 §1]. Sin embargo, estas funciones deben realizarse dentro de su marco legal y respetando los límites que este impone[LOPDGDD-art-90 §1].
> 
> Antes de empezar a usar estos sistemas, la empresa tiene la obligación de informarte de forma expresa, clara e inequívoca sobre la existencia y las características de los dispositivos de geolocalización[LOPDGDD-art-90 §2]. También deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación del tratamiento y supresión de esos datos[LOPDGDD-art-90 §2].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Esperados: LOPDGDD-art-22 · en la búsqueda: sí · citado: sí · 18.9 s

> Las imágenes captadas por sistemas de cámaras o videocámaras deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las grabaciones se necesitan para acreditar la comisión de actos que atenten contra la integridad de personas, bienes o instalaciones, podrán conservarse más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las imágenes deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que la grabación existe[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Esperados: LOPDGDD-art-23 · en la búsqueda: sí · citado: sí · 18.4 s

> Puedes dejar de recibir publicidad mediante el uso de sistemas de exclusión publicitaria, los cuales permiten el tratamiento de datos para evitar el envío de comunicaciones comerciales a quienes hayan manifestado su negativa u oposición a recibirlas[LOPDGDD-art-23 §1]. Estos sistemas pueden ser generales o sectoriales, creados por asociaciones u organismos específicos, y pueden incluir servicios de preferencia para limitar la recepción de comunicaciones de determinadas empresas[LOPDGDD-art-23 §2].
> 
> Las empresas que gestionen estos sistemas deben comunicar su creación y detalles a la autoridad de control, la cual publicará una relación de estos sistemas en su sede electrónica[LOPDGDD-art-23 §3][LOPDGDD-art-23 §4]. Si tú manifiestas a una empresa que no quieres recibir publicidad, esta debe informarte sobre la existencia de estos sistemas de exclusión, pudiendo remitirte a la información publicada por la autoridad[LOPDGDD-art-23 §5].
> 
> Quienes quieran realizar mercadotecnia directa deben consultar estos sistemas antes de actuar y excluir los datos de quienes se hayan opuesto, siendo suficiente consultar la lista publicada por la autoridad[LOPDGDD-art-23 §6]. No es necesario realizar esta consulta si ya has dado tu consentimiento para recibir la comunicación[LOPDGDD-art-23 §7].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho a oponerte en cualquier momento al tratamiento de tus datos para fines de mercadotecnia directa, incluyendo la elaboración de perfiles relacionados con dicha publicidad[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho de oposición, el tratamiento de tus datos para esos fines debe cesar inmediatamente[RGPD-art-21 §3]. Además, el responsable del tratamiento debe informarte de este derecho de manera clara y explícita en el momento de la primera comunicación[RGPD-art-21 §4].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Esperados: LOPDGDD-art-24 · en la búsqueda: sí · citado: sí · 12.2 s

> Los tratamientos de datos personales que sean necesarios para proteger a las personas que informen sobre infracciones normativas son legales[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo que establece el Reglamento (UE) 2016/679 (RGPD), a lo que indica esta ley orgánica (LOPDGDD) y a la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Esperados: LOPDGDD-art-72 · en la búsqueda: sí · citado: sí · 30.1 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> Por otro lado, la ley establece que el plazo de prescripción de las sanciones varía según su cuantía: las sanciones de más de 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Esperados: LOPDGDD-art-93, RGPD-art-17 · en la búsqueda: sí · citado: sí · 17.4 s

> Tienes derecho a que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva, o cuando haya dejado de serlo por el paso del tiempo[LOPDGDD-art-93 §1]. Para determinar esto, se tendrán en cuenta los fines para los que se recogieron los datos, el tiempo transcurrido y el interés público de la información[LOPDGDD-art-93 §1].
> 
> También puedes solicitar la eliminación si las circunstancias personales que alegues demuestren que tus derechos prevalecen sobre el mantenimiento de los enlaces por parte del servicio de búsqueda[LOPDGDD-art-93 §2].
> 
> Es importante saber que este derecho existe incluso si la conservación de la información en el sitio web original es legal y no se ha borrado de allí[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación de tus datos y a un "derecho al olvido" si la retención de los datos infringe la normativa[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, pudiendo ejercerlo incluso cuando ya no seas menor[RGPD-cons-65 §1]. Sin embargo, la retención de los datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de archivo, investigación o defensa de reclamaciones[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Esperados: LOPDGDD-art-32 · en la búsqueda: no · citado: no · 10.7 s

> El encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable del tratamiento[LOPDGDD-art-33 §6].
> 
> Por otro lado, si existe una obligación legal que obligue a su conservación, los datos no deben ser destruidos y deben ser devueltos al responsable, quien se encargará de garantizar que se conserven mientras esa obligación continúe vigente[LOPDGDD-art-33 §5].
> 
> Finalmente, el responsable del tratamiento es quien debe decidir si, al terminar los servicios del encargado, los datos deben ser destruidos, devueltos o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
