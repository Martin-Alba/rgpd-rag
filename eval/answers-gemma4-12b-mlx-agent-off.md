# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `off`. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 30 / 2 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 282 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 50% |
| · answered without it (may mislead) | 2 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 24.7 s / 59.0 s |
| Context check, median | 10.6 s |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 32.2 s

> Un dato personal es cualquier información sobre una persona física que pueda ser identificada o identificada de forma directa o indirecta[RGPD-art-4 §2]. Para saber si una persona es identificable, se deben tener en cuenta todos los medios que el responsable del tratamiento o cualquier otra persona pueda usar razonablemente, como la singularización[RGPD-cons-26 §1].
> 
> Para determinar si existe una probabilidad razonable de que se utilicen medios para identificar a una persona, se consideran factores objetivos como el tiempo y los costes necesarios, teniendo en cuenta la tecnología disponible y los avances tecnológicos[RGPD-cons-26 §1].
> 
> Los datos personales seudonimizados también se consideran información sobre una persona identificable, ya que se pueden atribuir a una persona física mediante el uso de información adicional[RGPD-cons-26 §1]. Por el contrario, la información anónima, que no guarda relación con una persona identificada o identificable, no se considera dato personal y no está afectada por este Reglamento[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 23.2 s

> Cualquier empresa que trate datos personales debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1]. Además, la empresa debe respetar el principio de limitación de la finalidad, asegurándose de que los datos se recojan para fines específicos, explícitos y legítimos, y que no se usen después para cosas incompatibles con esos fines[RGPD-art-5 §3].
> 
> También es obligatorio aplicar el principio de minimización de datos, que obliga a que la información sea adecuada, pertinente y estrictamente necesaria para el objetivo buscado[RGPD-art-5 §4]. La empresa debe garantizar la exactitud de los datos, tomando medidas para corregir o borrar cualquier información incorrecta sin demora[RGPD-art-5 §5]. Asimismo, debe cumplir con la limitación del plazo de conservación, manteniendo los datos solo durante el tiempo necesario para su finalidad, a menos que se trate de fines de archivo o investigación[RGPD-art-5 §6].
> 
> Finalmente, la empresa debe garantizar la integridad y confidencialidad de los datos mediante medidas técnicas y organizativas que eviten su pérdida, daño o uso no autorizado[RGPD-art-5 §7]. El responsable del tratamiento es el encargado de cumplir con todos estos principios y debe ser capaz de demostrar que lo hace[RGPD-art-5 §8]. Para lograr esto, se recomienda aplicar medidas de protección desde el diseño y por defecto, como reducir al máximo el tratamiento de datos o usar seudonimización[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · 24.6 s

> El tratamiento de datos puede ser legal sin consentimiento cuando sea necesario para proteger un interés vital para la vida del interesado o de otra persona, siempre que no se pueda basar en otra base jurídica[RGPD-cons-46 §1]. Esto incluye situaciones de emergencia humanitaria, como el control de epidemias o catástrofes naturales[RGPD-cons-46 §1].
> 
> También es legal tratar datos cuando el tratamiento sea necesario para cumplir una misión de interés público, para el ejercicio de poderes públicos o por motivos de intereses legítimos del responsable o de un tercero[RGPD-cons-69 §1]. En estos casos, el responsable debe demostrar que sus intereses legítimos imperiosos prevalecen sobre los derechos del interesado, quien mantiene el derecho a oponerse[RGPD-cons-69 §1].
> 
> El tratamiento es lícito cuando se realice para fines de archivo en interés público, investigación científica, fines estadísticos o para la gestión de servicios de asistencia sanitaria y salud pública[RGPD-cons-52 §1][RGPD-cons-50 §1]. También se permite para fines de seguridad, supervisión y alerta sanitaria, o para la prevención de enfermedades transmisibles[RGPD-cons-52 §1]. Además, se autoriza excepcionalmente cuando sea necesario para la formulación, ejercicio o defensa de reclamaciones judiciales o administrativas[RGPD-cons-52 §1].
> 
> Finalmente, el tratamiento ulterior de datos es legal si es compatible con los fines de la recogida inicial[RGPD-cons-50 §1]. Para determinar esta compatibilidad, se debe considerar la relación entre los fines, el contexto de recogida, las expectativas del interesado, la naturaleza de los datos y las garantías existentes[RGPD-cons-50 §1]. No obstante, si el tratamiento se basa en el Derecho de la Unión o de los Estados miembros para salvaguardar objetivos de interés público general, el responsable puede tratar los datos independientemente de la compatibilidad de los fines, siempre que se informe al interesado y se respeten sus derechos[RGPD-cons-50 §2]. La comunicación de datos sobre actos delictivos o amenazas a la seguridad pública por parte del responsable también se considera como un interés legítimo del responsable[RGPD-cons-50 §2].
> 
> Los apartados proporcionados no mencionan explícitamente otras bases legales generales del RGPD (como el cumplimiento de una obligación legal o la ejecución de un contrato) que permitan el tratamiento sin consentimiento, por lo que falta información sobre esos supuestos específicos.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 21.0 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario retire su consentimiento no afecta a la legalidad del tratamiento de datos que se realizó antes de esa retirada[RGPD-art-7 §3]. Además, la normativa exige que sea tan fácil retirar el consentimiento como darlo y que el usuario sea informado de este derecho antes de dar su autorización[RGPD-art-7 §3].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 15.0 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 33.4 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle en ese mismo momento información detallada sobre quién es el responsable del tratamiento y cómo contactar con él o con su representante[RGPD-art-13 §2]. También debes indicar los datos de contacto del delegado de protección de datos, si existe[RGPD-art-13 §3].
> 
> Es obligatorio informar sobre los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4]. Si el tratamiento se basa en intereses legítimos, debes especificar cuáles son esos intereses[RGPD-art-13 §5]. Además, debes comunicar quiénes son los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6] y, si vas a transferir datos a un tercer país u organización internacional, debes informar sobre esa intención y las garantías aplicadas[RGPD-art-13 §7].
> 
> Para garantizar un tratamiento transparente, debes informar sobre el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. También debes comunicar al cliente que tiene derecho a acceder, rectificar, suprimir, limitar el tratamiento u oponerse a él, así como su derecho a la portabilidad[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11], y el derecho a presentar una reclamación ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la comunicación de los datos es un requisito legal, contractual o necesario para un contrato, debes informar si el cliente está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-art-13 §13]. Finalmente, si existen decisiones automatizadas o perfiles, debes informar sobre la lógica aplicada y las consecuencias previstas para el interesado[RGPD-art-13 §14].
> 
> El Reglamento establece que esta información debe entregarse en el momento de la obtención de los datos[RGPD-art-13 §1], a menos que el cliente ya disponga de ella[RGPD-art-13 §16]. Si planeas usar los datos para un fin distinto al original, debes informar sobre ese nuevo fin antes de hacerlo[RGPD-art-13 §15].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 35.8 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de información o actuación sobre tus derechos[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede prorrogarse otros dos meses en casos necesarios, teniendo en cuenta la complejidad y el número de solicitudes recibidas[RGPD-art-12 §3]. Si la empresa decide prorrogar el plazo, debe informarte de ello en el plazo de un mes desde que recibió tu solicitud, explicando los motivos de la demora[RGPD-art-12 §3].
> 
> Si la empresa no da curso a tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, sobre las razones por las que no actúa y sobre la posibilidad de presentar una reclamación ante una autoridad de control o ejercer acciones judiciales[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 42.6 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron[RGPD-art-17 §2]. También puedes pedir que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5]. Además, tienes derecho a la supresión si existe una obligación legal que así lo exija o si los datos se obtuvieron en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §6][RGPD-art-17 §7].
> 
> Sin embargo, este derecho no es absoluto. No podrás exigir la supresión si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación, o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el caso específico de redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1]. Si los datos fueron facilitados por terceros, puedes pedir su supresión cuando sean inadecuados, inexactos, no pertinentes, excesivos o hayan perdido vigencia por el paso del tiempo[LOPDGDD-art-94 §2]. Si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos, también puedes solicitar su borrado[LOPDGDD-art-94 §3]. No obstante, se exceptúan de esta regla los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Si los datos fueron facilitados durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir con los requisitos de adecuación o relevancia del apartado anterior[LOPDGDD-art-94 §5].
> 
> Si el responsable del tratamiento ha hecho públicos tus datos y está obligado a suprimirlos, debe tomar medidas razonables, según la tecnología disponible, para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces, copias o réplicas[RGPD-art-17 §8][RGPD-cons-66 §1].
> 
> En cuanto a los motores de búsqueda, tienes derecho a que eliminen de los resultados de búsqueda por tu nombre los enlaces que contengan información inadecuada, inexacta o excesiva[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información sigue siendo lícita en el sitio web original[LOPDGDD-art-93 §3], y el ejercicio de este derecho no impide que se te muestre la información si se usan otros criterios de búsqueda distintos a tu nombre[LOPDGDD-art-93 §4].
> 
> Los apartados de la LOPDGDD concretizan y refuerzan el derecho al olvido en entornos digitales específicos (redes sociales y motores de búsqueda), mientras que el RGPD establece el marco general de supresión y las excepciones legales.

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 23.0 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a transmitirlos a otra empresa sin que la que te los dio pueda impedir esta acción[RGPD-art-20 §1].
> 
> Este derecho se aplica siempre que el tratamiento de tus datos se haya basado en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1], y que se realice por medios automatizados[RGPD-art-20 §3][RGPD-cons-68 §1].
> 
> Si es técnicamente posible, tienes derecho a que esos datos se transmitan directamente de una empresa a otra[RGPD-art-20 §4][RGPD-cons-68 §1].
> 
> Es importante que sepas que este derecho no se aplica si el tratamiento de tus datos es necesario para cumplir una misión de interés público o para el ejercicio de poderes públicos[RGPD-art-20 §5][RGPD-cons-68 §1]. Además, el ejercicio de este derecho no puede perjudicar los derechos y libertades de otras personas[RGPD-art-20 §6][RGPD-cons-68 §1].
> 
> Por último, el derecho a la portabilidad no sustituye ni afecta a tu derecho a que tus datos sean suprimidos[RGPD-art-20 §5].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22, LOPDGDD-art-18 · in the search: yes · cited: yes · 33.3 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un préstamo, si esta produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y la entidad, si está autorizada por el Derecho de la Unión o de los Estados miembros (siempre que se garanticen tus derechos y libertades) o si tú has dado tu consentimiento explícito[RGPD-art-22 §2][RGPD-art-22 §3][RGPD-art-22 §4][RGPD-art-22 §5].
> 
> En los casos en que se permitan estas decisiones (por contrato o consentimiento), la entidad debe garantizar medidas para proteger tus derechos, como el derecho a obtener intervención humana, a expresar tu punto de vista y a impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir información específica para ti y el derecho a recibir una explicación de la decisión tomada[RGPD-cons-71 §1].
> 
> Es importante destacar que estas decisiones no pueden basarse en categorías especiales de datos (como salud o religión), a menos que se cumplan condiciones muy específicas de la ley[RGPD-art-22 §7]. Asimismo, el responsable del tratamiento debe usar procedimientos estadísticos adecuados para evitar errores o discriminaciones por motivos de raza, religión u orientación sexual[RGPD-cons-71 §2].
> 
> En cuanto a los sistemas de información crediticia, la ley española permite la inclusión de datos sobre incumplimientos de pagos, pero esta presunción de legalidad no se aplica si la entidad utiliza información adicional para realizar un perfilado del deudor mediante técnicas de calificación crediticia[LOPDGDD-art-20 §1][LOPDGDG-art-20.12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 18.0 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas para garantizar que se cumplan los principios de protección de datos desde el inicio[RGPD-cons-78 §1]. Esto implica que, al decidir los medios de tratamiento y durante el propio tratamiento, se deben integrar garantías como la seudonimización y la minimización de datos para proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Esta protección debe garantizar que, por defecto, solo se traten los datos que sean estrictamente necesarios para los fines específicos[RGPD-art-25 §2]. Para lograrlo, se deben adoptar medidas que controlen la cantidad de datos recogidos, el tiempo que se conservan y quién puede acceder a ellos, asegurando que la información no sea accesible a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Además, se fomenta que los productores de aplicaciones y servicios tengan en cuenta el derecho a la protección de datos durante el desarrollo de sus productos, asegurándose de que los responsables y encargados puedan cumplir con sus obligaciones legales[RGPD-cons-78 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 30.0 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe ser por escrito o en formato electrónico y debe vincularlo legalmente respecto de usted[RGPD-art-28 §3][RGPD-art-28 §18].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas, incluyendo las transferencias a terceros países o internacionales, a menos que la ley le obligue a lo contrario[RGPD-art-28 §4].
> 
> El proveedor debe garantizar que las personas autorizadas para tratar los datos se comprometan a mantener la confidencialidad[RGPD-art-28 §5] y debe tomar todas las medidas necesarias para garantizar la seguridad de los datos[RGPD-art-28 §6]. También debe ayudarle a cumplir con sus obligaciones de seguridad y a responder a las solicitudes de los interesados para ejercer sus derechos[RGPD-art-28 §8][RGPD-art-28 §9].
> 
> Finalmente, el contrato debe incluir que el proveedor suprimirá o le devolverá todos los datos al finalizar los servicios, a menos que la ley exija su conservación[RGPD-art-28 §10], y que le proporcionará toda la información necesaria para demostrar el cumplimiento de estas obligaciones y para permitir auditorías[RGPD-art-28 §11]. Si el proveedor contrata a otro subencargado, este deberá cumplir con las mismas obligaciones de protección de datos que usted le impuso al primer proveedor, y este último seguirá siendo responsable ante usted por cualquier incumplimiento del subencargado[RGPD-art-28 §13].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 23.6 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española refuerza esta obligación indicando que el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias establecidas en el Reglamento[LOPDGDD-art-31 §1][LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio, añadidura o supresión que hagas en este registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de registro no se aplica a empresas o asociaciones que empleen a menos de 250 personas, a menos que el tratamiento no sea ocasional, implique un riesgo para los derechos de las personas o incluya categorías especiales de datos[RGPD-art-30 §5].
> 
> El objetivo de mantener estos registros es demostrar que cumples con la normativa y permitir que la autoridad de control pueda supervisar tus operaciones de tratamiento[RGPD-cons-82 §1]. Por ello, debes poner estos registros a disposición de la autoridad cuando esta lo solicite[RGPD-art-30 §15].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 28.0 s

> En caso de que se haya producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido constancia de la violación[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Si no es posible realizar la notificación en ese plazo de 72 horas, se debe incluir una explicación de los motivos de la demora[RGPD-art-33 §1]. No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible para que la persona pueda tomar medidas de protección, describiendo la naturaleza de la violación y dando recomendaciones para mitigar los efectos negativos[RGPD-cons-86 §1].
> 
> Para que la notificación sea válida, debe incluir la descripción de la naturaleza de la violación, las categorías y número de interesados y registros afectados, los datos de contacto del delegado de protección de datos, las posibles consecuencias y las medidas adoptadas para solucionar el problema[RGPD-art-33 §4][RGPD-art-33 §5][RGPD-art-33 §6][RGPD-art-33 §7]. Si no se puede dar toda la información a la vez, esta se entregará de forma gradual[RGPD-art-33 §8].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 23.8 s

> Sí, es necesario avisar a las personas afectadas cuando es probable que la violación de la seguridad de los datos personales suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe hacerse sin dilación indebida[RGPD-art-34 §1] y debe redactarse en un lenguaje claro y sencillo[RGPD-art-34 §2].
> 
> En el mensaje para los interesados se debe incluir, como mínimo, el nombre y los datos de contacto del delegado de protección de datos o del punto de contacto para obtener más información, la descripción de las posibles consecuencias de la violación y las medidas adoptadas o propuestas para solucionar el problema y mitigar sus efectos[RGPD-art-34 §2][RGPD-art-33 §3]. Además, se debe informar sobre la naturaleza de la violación para que la persona pueda tomar las precauciones necesarias[RGPD-cons-86 §1].
> 
> No será necesario avisar a los interesados si se cumplen ciertas condiciones, como que se hayan aplicado medidas de protección técnicas y organizativas adecuadas (por ejemplo, el cifrado) que hagan los datos ininteligibles para terceros[RGPD-art-34 §3][RGPD-art-34 §4], si se han tomado medidas posteriores que eliminen la probabilidad de que se produzca el riesgo[RGPD-art-34 §3][RGPD-art-34 §5], o si la comunicación supusiera un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública o medida equivalente[RGPD-art-34 §3][RGPD-art-34 §6].
> 
> La autoridad de control puede exigir que se realice la comunicación si considera que existe la probabilidad de que la violación suponga un alto riesgo[RGPD-art-34 §7]. Asimismo, se debe verificar que la notificación se realice sin demora, teniendo en cuenta la gravedad de la violación y sus efectos adversos para el interesado[RGPD-cons-87 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35, LOPDGDD-art-28 · in the search: yes · cited: yes · 24.8 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, conlleve un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo esta evaluación, el responsable debe valorar la gravedad y probabilidad del riesgo considerando el contexto y los fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir una descripción de las operaciones previstas, un análisis de su necesidad y proporcionalidad, y una valoración de los riesgos para los interesados[RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. También es necesario detallar las medidas de seguridad y garantías para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> Además, el responsable debe evaluar los riesgos inherentes para garantizar la seguridad y evitar infracciones, considerando factores como el estado de la técnica y el coste de aplicación de las medidas de seguridad[RGPD-cons-83 §1]. En este proceso, se debe solicitar el asesoramiento del delegado de protección de datos si este ha sido nombrado[RGPD-art-35 §2].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 39.1 s

> Las empresas que están obligadas a designar un delegado de protección de datos son aquellas que cumplen con los supuestos previstos en el artículo 37.1 del Reglamento (UE) 2016/679[LOPDGDD-art-34 §1][RGPD-art-37 §1]. Estos supuestos incluyen cuando el tratamiento lo realiza una autoridad u organismo público (excepto los tribunales en funciones judiciales), o cuando las actividades principales del responsable o encargado impliquen una observación habitual y sistemática de interesados a gran escala, o el tratamiento a gran escala de categorías especiales de datos o datos relativos a condenas e infracciones penales[RGPD-art-37 §2][RGPD-art-37 §3][RGPD-art-37 §4].
> 
> Además, la ley española establece que la designación es obligatoria en todos los casos en que se trate de las siguientes entidades: colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], centros docentes de cualquier nivel y universidades públicas y privadas[LOPDGDD-art-34 §3], entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten datos a gran escala[LOPDGDD-art-34 §4], prestadores de servicios de la sociedad de la información que elaboren perfiles de usuarios a gran escala[LOPDGDD-art-34 §5], entidades de crédito[LOPDGDD-art-34 §6], establecimientos financieros de crédito[LOPDGDD-art-34 §7], entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], empresas de servicios de inversión[LOPDGDD-art-34 §9], distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], entidades responsables de ficheros comunes de solvencia o prevención de fraude[LOPDGDD-art-34 §11], entidades de publicidad y prospección comercial que realicen perfiles o tratamientos basados en preferencias[LOPDGDD-art-34 §12], centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], operadores de juegos por canales electrónicos[LOPDGDD-art-34 §16], empresas de seguridad privada[LOPDGDD-art-34 §17] y federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].
> 
> Es importante notar que, mientras que el Reglamento General de Protección de Datos (RGPD) se centra en la naturaleza de la actividad (como el volumen de datos o el tipo de entidad), la Ley Orgánica (LOPDGDD) amplía y concreta la obligación para sectores específicos en España, como el sector educativo, financiero, energético o de seguridad.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 6.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 46.6 s

> Las multas administrativas por infracciones de protección de datos se determinan en función de las circunstancias de cada caso individual[RGPD-art-83 §2]. Para decidir la cuantía, la autoridad de control debe tener en cuenta factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para paliar los daños, el grado de responsabilidad del responsable o encargado, las infracciones anteriores, el grado de cooperación con la autoridad, las categorías de datos afectados, la forma en que la autoridad tuvo conocimiento de la infracción, el cumplimiento de medidas previas, la adhesión a códigos de conducta o certificaciones, y cualquier otro factor agravante o atenuante como los beneficios financieros obtenidos[RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> Para infracciones relacionadas con las obligaciones de los responsables y encargados, así como de los organismos de certificación y de la autoridad de control, la multa puede ser de hasta 10.000.000 de euros o, en el caso de empresas, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §14][RGPD-art-83 §15][RGPD-art-83 §16][RGPD-art-83 §17][RGPD-art-83 §18].
> 
> Por otro lado, las infracciones sobre los principios básicos de tratamiento, los derechos de los interesados, las transferencias internacionales de datos, las obligaciones del Derecho de los Estados miembros y el incumplimiento de resoluciones de la autoridad de control se sancionarán con multas de hasta 20.000.000 de euros o, para empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, optándose por la cuantía más elevada[RGPD-art-83 §19][RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §23][RGPD-art-83 §24][RGPD-art-83 §25][RGPD-art-83 §26].
> 
> El incumplimiento de forma intencionada o negligente de varias disposiciones para las mismas operaciones de tratamiento u operaciones vinculadas no hará que la multa total supere la cuantía prevista para las infracciones más graves[RGPD-art-83 §14].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 23.7 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que hayan resultado de la infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, si la empresa demuestra que no es en modo alguno responsable del hecho que causó los daños, quedará exenta de responsabilidad.[RGPD-art-82 §3]
> 
> En situaciones donde participen varios responsables o encargados en la misma operación, cada uno de ellos será considerado responsable de todos los daños y perjuicios para asegurar que tú recibas una indemnización efectiva.[RGPD-art-82 §4] Si uno de ellos paga la indemnización total por el perjuicio, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5]
> 
> Para ejercer este derecho, las acciones judiciales deben presentarse ante los tribunales competentes según la legislación del Estado miembro que se indica en el artículo 79, apartado 2.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 19.1 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la regla general del Reglamento General de Protección de Datos (RGPD), que establece inicialmente una edad de 16 años para que el consentimiento sea válido sin intervención de los padres[RGPD-art-8 §1]. Sin embargo, el RGPD permite que cada país fije una edad menor, siempre que no sea inferior a los 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, en nuestro país, la edad mínima para que un menor actúe por sí mismo es de 14 años[LOPDGDD-art-7 §1]. Si el menor tiene menos de esa edad, el consentimiento debe ser otorgado o autorizado por el titular de la patria potestad o tutela[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 21.7 s

> Tu empleador puede acceder a los contenidos de los medios digitales que te ha facilitado para controlar el cumplimiento de tus obligaciones laborales y para asegurar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2]. Sin embargo, este derecho está limitado a esos fines específicos de control y mantenimiento de la integridad de los equipos[LOPDGDD-art-87 §2].
> 
> Si la empresa ha permitido que utilices el dispositivo para fines privados, el acceso a su contenido requiere que se especifiquen claramente qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como definir qué periodos de tiempo puedes usar el equipo para asuntos personales[LOPDGDD-art-87 §4].
> 
> Además, la empresa tiene la obligación de establecer criterios de uso para estos dispositivos que respeten los estándares mínimos de protección de tu intimidad, basándose en los usos sociales y tus derechos legales[LOPDGDD-art-87 §3]. Estos criterios deben elaborarse con la participación de los representantes de los trabajadores y tú debes ser informado de cuáles son[LOPDGDD-art-87 §3][LOPDGDD-art-87 §5].
> 
> La ley garantiza que tienes derecho a la protección de tu intimidad en el uso de los dispositivos digitales que te proporciona la empresa[LOPDGDD-art-87 §1].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 29.2 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan condiciones específicas. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-89 §1].
> 
> Para que este tratamiento sea legal, el empleador tiene la obligación de informar a los trabajadores y, si los hay, a sus representantes, de manera previa, clara, expresa y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el responsable del tratamiento debe mantener a disposición de los afectados la información necesaria sobre el tratamiento[LOPDGDD-art-22 §7].
> 
> La ley permite el uso de cámaras con la finalidad de preservar la seguridad de las personas, bienes e instalaciones[LOPDGDD-art-22 §1]. Sin embargo, si se trata de captar imágenes de la vía pública, esto solo puede hacerse en la medida en que sea imprescindible para dicha finalidad[LOPDGDD-art-22 §2], salvo que sea necesario para garantizar la seguridad de bienes o infraestructuras estratégicas, en cuyo caso la captación puede ser mayor pero nunca puede incluir el interior de un domicilio privado[LOPDGDD-art-22 §3].
> 
> Es importante destacar que el tratamiento de datos por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la LOPDGDD[LOPDGDD-art-22 §12].
> 
> Existen prohibiciones y límites estrictos: nunca se podrá instalar sistemas de videovigilancia en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Además, el tratamiento de imágenes por parte de una persona física que solo capte el interior de su propio domicilio está excluido del ámbito de aplicación de la normativa[LOPDGDD-art-22 §8], a menos que una entidad de seguridad privada contratada para la vigilancia tenga acceso a esas imágenes[LOPDGDD-art-22 §9].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 27.8 s

> No, no pueden obligarte a contestar mensajes del trabajo fuera de tu horario laboral. Tienes derecho a la desconexión digital para garantizar que se respete tu tiempo de descanso, permisos y vacaciones, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá de la naturaleza de tu relación laboral y se ajustará a lo que se acuerde en la negociación colectiva o entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2]. Además, la empresa debe elaborar una política interna que defina cómo se ejerce este derecho y que incluya acciones para evitar la fatiga informática por el uso de herramientas tecnológicas[LOPDGDD-art-88 §3].
> 
> Esta normativa española se apoya en el RGPD, el cual permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los derechos fundamentales de los empleados[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 29.5 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, y también su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, los herederos solo podrían acceder a los datos que formen parte del caudal relicto o patrimonio[LOPDGDD-art-3 §2].
> 
> Si su padre designó específicamente a personas o instituciones para gestionar sus datos, estas podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de personas con discapacidad, estas facultades también pueden ser ejercidas por quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades estén incluidas en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Si se trata de menores fallecidos, estas facultades pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5].
> 
> Respecto a los contenidos en servicios de la sociedad de la información, las personas legitimadas pueden solicitar el acceso y dar instrucciones sobre el uso, destino o supresión de los contenidos[LOPDGDD-art-96 §2]. Además, pueden decidir sobre el mantenimiento o eliminación de los perfiles en redes sociales, a menos que el fallecido haya dejado instrucciones específicas sobre esta cuestión[LOPDGDD-art-96 §7]. Si el responsable del servicio recibe la solicitud de eliminación del perfil, debe proceder a su supresión sin demora[LOPDGDD-art-96 §8].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 21.6 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-90 §1].
> 
> Para que esto sea legal, la empresa tiene la obligación de informarte de forma previa, clara e inequívoca sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].
> 
> Los apartados proporcionados no indican específicamente si el seguimiento de una furgoneta está permitido en todos los casos, pero sí establecen que el tratamiento de estos datos está condicionado a que las funciones de control se ajusten a la legislación vigente y a los límites legales establecidos[LOPDGDD-art-90 §1].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 35.7 s

> Las imágenes captadas por sistemas de cámaras o videocámaras deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las grabaciones se necesitan para demostrar la comisión de actos que afecten a la integridad de personas, bienes o instalaciones, pueden conservarse más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las imágenes deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que existen las grabaciones[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 27.1 s

> Para dejar de recibir publicidad de empresas con las que no tienes relación, puedes ejercer tu derecho de oposición al tratamiento de tus datos personales para fines de mercadotecnia directa[RGPD-art-21 §2][RGPD-cons-70 §1]. Este derecho te permite oponerte en cualquier momento, sin coste alguno y sin necesidad de justificar motivos, incluyendo la elaboración de perfiles que se utilicen para esa publicidad[RGPD-cons-70 §1][RGPD-art-21 §2].
> 
> Cuando ejerzas este derecho, la empresa está obligada a dejar de tratar tus datos para esos fines específicos[RGPD-art-21 §3]. Además, la ley exige que este derecho se te informe claramente y de forma visible en el momento de la primera comunicación contigo[RGPD-art-21 §4].
> 
> En España, la LOPDGDD facilita este proceso mediante sistemas de exclusión publicitaria[LOPDGDD-art-23 §1]. Estos sistemas permiten que las asociaciones y organismos gestionen listas de personas que han manifestado su negativa a recibir comunicaciones comerciales[LOPDGDD-art-23 §2]. Si una empresa quiere enviarte publicidad, debe consultar estos sistemas antes de actuar para asegurarse de que no estás en la lista de exclusión[LOPDGDD-art-23 §6].
> 
> Si ya has manifestado tu negativa a una empresa, esta debe informarte sobre la existencia de estos sistemas de exclusión y cómo puedes incorporarte a ellos[LOPDGDD-art-23 §5]. No es necesario consultar estos sistemas si ya has dado tu consentimiento previo para recibir la comunicación[LOPDGDD-art-23 §7].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 23.7 s

> Los tratamientos de datos personales que sean necesarios para proteger a las personas que informen sobre infracciones normativas son legales[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben realizarse siguiendo lo establecido en el Reglamento (UE) 2016/679 (RGPD), en la propia ley española (LOPDGDD) y en la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].
> 
> Los apartados proporcionados no contienen información específica sobre las medidas de seguridad, plazos de conservación o derechos específicos aplicables a los denunciantes, por lo que falta información sobre cómo se deben gestionar esos datos en la práctica.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 59.0 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, la normativa establece que las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 23.4 s

> Tienes derecho a que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. También puedes solicitarlo si las circunstancias personales que indiques demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces[LOPDGDD-art-93 §2].
> 
> Este derecho se aplica incluso si la información sigue siendo legalmente válida en el sitio web original donde está publicada[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por su parte, el Reglamento General de Protección de Datos establece que tienes derecho al olvido si la retención de tus datos infringe la normativa[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, aunque ya no seas niño[RGPD-cons-65 §1]. Sin embargo, la retención de los datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público o fines de investigación[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 18.9 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No es obligatorio destruir los datos cuando exista una obligación legal de conservarlos; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otro lado, el encargado del tratamiento tiene la posibilidad de conservar los datos, siempre que estén debidamente bloqueados, mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
