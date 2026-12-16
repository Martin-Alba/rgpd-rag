# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check off · no agent. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 32 / 0 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 278 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 0% |
| · answered without it (may mislead) | 4 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 16.1 s / 29.9 s |
| Context check, median | — |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 21.3 s

> Se considera dato personal toda información sobre una persona física identificada o identificable[RGPD-art-4 §2]. Esto significa que se incluye cualquier dato que permita determinar la identidad de una persona, ya sea de forma directa o indirecta, mediante identificadores como el nombre, números de identificación, datos de localización, identificadores en línea o elementos propios de la identidad física, fisiológica, genética, psíquica, económica, cultural o social[RGPD-art-4 §2].
> 
> Los datos personales seudonimizados también se consideran información sobre una persona identificable, siempre que se puedan atribuir a una persona física mediante el uso de información adicional[RGPD-cons-26 §1].
> 
> Por el contrario, la información anónima, es decir, aquella que no guarda relación con una persona identificada o identificable, o que ha sido convertida en anónima de forma que el interesado deje de ser identificable, no se considera dato personal y por lo tanto no está afectada por el Reglamento[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 14.9 s

> Cualquier empresa que trate datos debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas físicas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1].
> 
> Los datos deben recogerse con fines específicos, explícitos y legítimos, y no pueden usarse después para fines incompatibles con los originales[RGPD-art-5 §3]. Además, la empresa debe aplicar el principio de minimización, asegurándose de que los datos sean adecuados, pertinentes y limitados estrictamente a lo necesario para los fines previstos[RGPD-art-5 §4].
> 
> Es obligatorio garantizar la exactitud de los datos, adoptando medidas para que los datos inexactos se rectifiquen o supriman sin demora[RGPD-art-5 §5]. También se debe respetar la limitación del plazo de conservación, manteniendo los datos solo durante el tiempo necesario para su finalidad, a menos que se trate de fines de archivo en interés público, investigación o estadísticas[RGPD-art-5 §6].
> 
> La empresa debe garantizar la integridad y confidencialidad de los datos mediante medidas técnicas y organizativas que protejan la información contra el tratamiento no autorizado, la pérdida o el daño accidental[RGPD-art-5 §7]. El responsable del tratamiento es el encargado de cumplir con todos estos principios y debe ser capaz de demostrar que lo hace[RGPD-art-5 §8].
> 
> Finalmente, la empresa debe aplicar los principios de protección de datos desde el diseño y por defecto, lo que incluye reducir al máximo el tratamiento de datos y aplicar medidas de seguridad desde la creación de productos o servicios[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · 15.5 s

> El tratamiento de datos puede ser legal sin consentimiento cuando sea necesario para proteger un interés vital para la vida del interesado o de otra persona, siempre que no se pueda basar en otra base jurídica[RGPD-cons-46 §1]. Esto incluye situaciones de emergencia humanitaria, como el control de epidemias o catástrofes naturales[RGPD-cons-46 §1].
> 
> También es legal tratar datos cuando el tratamiento sea necesario para cumplir una misión de interés público, para el ejercicio de poderes públicos o por motivos de intereses legítimos del responsable o de un tercero[RGPD-cons-69 §1]. En estos casos, el responsable debe demostrar que sus intereses legítimos imperiosos prevalecen sobre los derechos del interesado, quien mantiene el derecho a oponerse[RGPD-cons-69 §1].
> 
> El tratamiento es lícito cuando se realice para fines de archivo en interés público, investigación científica, fines estadísticos o para la gestión de servicios de asistencia sanitaria y salud pública[RGPD-cons-52 §1][RGPD-cons-50 §1]. Asimismo, se permite el tratamiento de categorías especiales de datos cuando sea necesario para la legislación laboral, de protección social, seguridad, o para la defensa de reclamaciones judiciales o administrativas[RGPD-cons-52 §1].
> 
> Finalmente, el tratamiento ulterior de datos es legal si es compatible con los fines originales de la recogida[RGPD-cons-50 §1]. Además, si el tratamiento se basa en el Derecho de la Unión o de los Estados miembros para salvaguardar objetivos de interés público general, el responsable puede tratar los datos independientemente de la compatibilidad de los fines, siempre que se informe al interesado y se respeten sus derechos[RGPD-cons-50 §2]. La comunicación de datos sobre actos delictivos o amenazas a la seguridad pública también se considera un interés legítimo del responsable, salvo que exista una obligación de secreto legal o profesional[RGPD-cons-50 §2].
> 
> Los apartados proporcionados no mencionan explícitamente otras bases legales generales del RGPD (como el cumplimiento de una obligación legal o la ejecución de un contrato) que permitan el tratamiento sin consentimiento, por lo que falta información sobre esas vías legales adicionales.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 11.0 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario retire su consentimiento no afecta a la legalidad del tratamiento de datos que se realizó antes de esa retirada[RGPD-art-7 §3]. Además, la normativa exige que sea tan sencillo retirar el consentimiento como darlo, y que el usuario haya sido informado de este derecho antes de dar su autorización[RGPD-art-7 §3].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · 23.6 s

> Sí, una aplicación puede guardar datos de salud de sus usuarios, ya que el Reglamento General de Protección de Datos (RGPD) permite el tratamiento de estas categorías especiales de datos cuando sea necesario para lograr fines que beneficien a las personas y a la sociedad[RGPD-cons-53 §1]. Esto incluye la gestión de servicios sanitarios, la investigación científica, los fines estadísticos o la salud pública[RGPD-cons-53 §1].
> 
> El concepto de datos de salud es muy amplio y abarca cualquier información sobre el estado físico o mental del usuario, pasado, presente o futuro, incluyendo el historial médico, diagnósticos, resultados de exámenes y cualquier dato que identifique de manera unívoca a la persona en el ámbito sanitario[RGPD-cons-35 §1].
> 
> El tratamiento de estos datos puede realizarse sin el consentimiento del interesado por razones de interés público en el ámbito de la salud pública, siempre que se apliquen medidas específicas para proteger los derechos de las personas[RGPD-cons-54 §1]. Además, se autorizan excepciones para el tratamiento de estos datos en ámbitos como la legislación laboral, la protección social, la seguridad, la supervisión y alerta sanitaria, o para la prevención de enfermedades transmisibles[RGPD-cons-52 §1].
> 
> Sin embargo, el tratamiento debe cumplir con condiciones estrictas. Por ejemplo, si se trata de salud pública, el tratamiento no debe permitir que terceros, como empresas de seguros o entidades bancarias, utilicen los datos para otros fines[RGPD-cons-54 §1]. Asimismo, el Reglamento permite que los Estados miembros introduzcan condiciones adicionales o limitaciones para el tratamiento de datos genéticos o de salud[RGPD-cons-53 §1].
> 
> Los usuarios tienen derecho a acceder a sus datos de salud, como su historial clínico, para verificar la licitud del tratamiento[RGPD-cons-63 §1]. El responsable del tratamiento debe informar sobre los fines del tratamiento, el plazo de conservación y los destinatarios de los datos[RGPD-cons-63 §1]. Si la aplicación maneja una gran cantidad de información, el usuario puede solicitar que se especifique qué información o actividades de tratamiento desea consultar[RGPD-cons-63 §1].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 22.1 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle en ese mismo momento información detallada sobre quién es el responsable del tratamiento y cómo contactar con él o con su representante[RGPD-art-13 §2]. También debes indicar los datos de contacto del delegado de protección de datos, si existe[RGPD-art-13 §3].
> 
> Es obligatorio informar sobre los fines para los que se usarán los datos y la base jurídica que justifica ese tratamiento[RGPD-art-13 §4]. Si la base legal es el interés legítimo, debes especificar cuáles son esos intereses[RGPD-art-13 §5]. Además, debes comunicar quiénes serán los destinatarios o categorías de destinatarios de la información[RGPD-art-13 §6].
> 
> Si vas a enviar los datos a un país fuera de la Unión Europea o a una organización internacional, debes informar sobre esa intención, si existe una decisión de adecuación de la Comisión o, en su defecto, qué garantías se han adoptado para proteger los datos[RGPD-art-13 §7].
> 
> Para garantizar un trato transparente, debes informar sobre el plazo de conservación de los datos o los criterios para decidirlo[RGPD-art-13 §9]. También debes comunicar al cliente que tiene derecho a acceder, rectificar, suprimir, limitar o oponerse al tratamiento, así como su derecho a la portabilidad[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe saber que puede retirarlo en cualquier momento[RGPD-art-13 §11] y que tiene derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la entrega de datos es obligatoria por ley o por un contrato, debes informar de ello y de las consecuencias de no facilitar los datos[RGPD-art-13 §13]. Asimismo, si se realizan decisiones automatizadas o perfiles, debes explicar la lógica aplicada y las consecuencias previstas para el cliente[RGPD-art-13 §14].
> 
> Finalmente, si planeas usar los datos para un fin distinto al original, debes informar sobre ese nuevo objetivo antes de empezar a procesarlos[RGPD-art-13 §15]. El objetivo general es que el cliente reciba información clara y suficiente según su contexto para que el tratamiento sea leal y transparente[RGPD-cons-60 §1].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 19.2 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de información o actuación sobre tus derechos[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede alargarse otros dos meses si la solicitud es compleja o si hay muchas solicitudes pendientes, pero la empresa debe avisarte de esta demora en el plazo de un mes desde que recibió tu petición, explicando los motivos[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, indicando las razones de su decisión y cómo puedes presentar una reclamación o acudir a la vía judicial[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 23.3 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron[RGPD-art-17 §2]. También puedes pedir que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Además, tienes derecho a que se supriman los datos cuando se cumpla una obligación legal de la Unión o de los Estados miembros[RGPD-art-17 §6] o cuando se hayan obtenido en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7].
> 
> Sin embargo, no puedes exigir el borrado en todos los casos. El derecho de supresión no se aplica si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación, o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el contexto de redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1] y también aquellos que terceros hayan publicado sobre ti si son inadecuados, inexactos, no pertinentes, excesivos o han quedado desactualizados por el paso del tiempo[LOPDGDD-art-94 §2]. Si eres menor de edad, el prestador debe borrar tus datos sin demora por tu simple solicitud[LOPDGDD-art-94 §5].
> 
> Si los datos han sido publicados en internet, puedes exigir que los motores de búsqueda eliminen los enlaces que contengan información tuya cuando esta sea inadecuada o excesiva[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información sigue siendo legal en el sitio web original[LOPDGDD-art-93 §3].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 14.4 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Sin embargo, este derecho no es absoluto y solo se aplica en ciertas condiciones. Para que puedas solicitar la portabilidad, el tratamiento de tus datos debe estar basado en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1]. También es necesario que el tratamiento de esos datos se realice por medios automatizados[RGPD-art-20 §3][RGPD-cons-68 §1].
> 
> Es importante que sepas que este derecho no se aplica si los datos se tratan para cumplir una misión de interés público, para el ejercicio de poderes públicos o para cumplir una obligación legal[RGPD-art-20 §5][RGPD-cons-68 §1]. Además, el ejercicio de este derecho no puede afectar negativamente a los derechos y libertades de otras personas[RGPD-art-20 §6][RGPD-cons-68 §1].
> 
> Por último, el hecho de que tengas derecho a la portabilidad no significa que puedas exigir que la empresa cambie o mantenga sistemas de tratamiento que no sean compatibles técnicamente[RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: yes · cited: yes · 19.0 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta decisión produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1]. Esto incluye situaciones donde no intervenga ninguna persona en el proceso de contratación[RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento, o si la decisión está autorizada por el Derecho de la Unión o de los Estados miembros que establezca medidas para proteger tus derechos[RGPD-art-22 §3][RGPD-art-22 §4]. También se permite si tú has dado tu consentimiento explícito[RGPD-art-22 §5].
> 
> En los casos donde se permita el uso de algoritmos por las razones anteriores, el responsable debe garantizar que puedas obtener intervención humana, expresar tu punto de vista e impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir información específica para ti y garantizarse que se usen procedimientos matemáticos o estadísticos adecuados para evitar errores o efectos discriminatorios[RGPD-cons-71 §2].
> 
> Es importante notar que la ley española (LOPDGDD) establece que la presunción de legalidad para los sistemas de información crediticia no cubre los casos en los que la entidad utilice información adicional para realizar un perfilado del deudor mediante técnicas de calificación crediticia[LOPDGDD-art-20 §12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 11.7 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas para garantizar que el cumplimiento de la normativa se integre en el desarrollo de los productos, servicios y aplicaciones desde su creación[RGPD-cons-78 §1]. Esto implica que, al elegir los medios de tratamiento, se deben aplicar medidas como la seudonimización y la minimización de datos para proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Esta protección debe garantizar que, por defecto, solo se traten los datos que sean estrictamente necesarios para los fines específicos del tratamiento[RGPD-art-25 §2]. Para lograrlo, se deben controlar la cantidad de datos recogidos, el tiempo que se conservan y quién puede acceder a ellos, asegurando que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Además, este enfoque busca que los productores de productos y servicios tengan en cuenta el derecho a la protección de datos durante el diseño, asegurándose de que tanto responsables como encargados puedan cumplir con sus obligaciones legales[RGPD-cons-78 §1]. El objetivo final es que las personas tengan el control de sus propios datos y que se respeten sus libertades y derechos fundamentales[RGPD-cons-7 §1][RGPD-cons-2 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 19.7 s

> El contrato con el proveedor (encargado del tratamiento) debe ser por escrito o en formato electrónico y debe vincular legalmente al encargado respecto del responsable[RGPD-art-28 §18][RGPD-art-28 §3]. En este documento debe especificarse claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3].
> 
> Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas[RGPD-art-28 §4]. También debe garantizar que las personas autorizadas para tratar los datos se comprometan a respetar la confidencialidad[RGPD-art-28 §5] y que el proveedor tome todas las medidas necesarias de seguridad[RGPD-art-28 §6].
> 
> El proveedor debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8] y a ayudarle a cumplir con las obligaciones de seguridad y notificación de brechas[RGPD-art-28 §9]. Al finalizar los servicios, el proveedor debe devolver o suprimir los datos según su elección, a menos que la ley exija su conservación[RGPD-art-28 §10]. También debe poner a su disposición la información necesaria para demostrar el cumplimiento de estas obligaciones y permitir auditorías o inspecciones[RGPD-art-28 §11].
> 
> Si el proveedor decide contratar a otro subencargado, el contrato debe imponerle a este último las mismas obligaciones de protección de datos que las que usted tiene con el proveedor inicial[RGPD-art-28 §13]. El proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese subencargado[RGPD-art-28 §13].
> 
> Para facilitar la redacción, puede utilizar las cláusulas contractuales tipo aprobadas por la Comisión o por una autoridad de control[RGPD-art-28 §15][RGPD-art-28 §16][RGPD-art-28 §17].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 14.5 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1][LOPDGDD-art-31 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> Además, el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias establecidas en el Reglamento[LOPDGDD-art-31 §2]. Si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio, añadidura o supresión que hagas en este registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de llevar el registro no se aplica a empresas o asociaciones que tengan menos de 250 empleados, a menos que el tratamiento sea recurrente, incluya categorías especiales de datos, datos de condenas penales o suponga un riesgo para los derechos de las personas[RGPD-art-30 §5].
> 
> Para cumplir con el principio de transparencia, debes asegurar que los fines del tratamiento sean explícitos y se determinen en el momento de la recogida de los datos[RGPD-cons-39 §1]. También debes establecer plazos para la supresión de los datos para garantizar que no se conserven más tiempo del necesario[RGPD-cons-39 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 16.6 s

> En caso de que se haya producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la situación a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento de la violación[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> No es necesario realizar esta notificación a la autoridad si el responsable puede demostrar que es improbable que la violación suponga un riesgo para los derechos y libertades de las personas físicas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación no se puede hacer en las 72 horas previstas, se debe indicar el motivo de la demora[RGPD-art-33 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la violación al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible para que la persona pueda tomar medidas de protección, describiendo la naturaleza de la violación y dando recomendaciones para mitigar los efectos negativos[RGPD-cons-86 §1].
> 
> El responsable debe documentar cualquier violación de la seguridad, incluyendo los hechos, sus efectos y las medidas correctivas adoptadas[RGPD-art-33 §9]. Asimismo, se debe verificar que se han aplicado las protecciones tecnológicas y medidas organizativas adecuadas para detectar la violación y comunicar la noticia rápidamente[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 15.1 s

> Sí, es obligatorio comunicar la violación de la seguridad a las personas afectadas cuando sea probable que esta suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, describiendo la naturaleza de la violación y proporcionando, como mínimo, el nombre y datos de contacto del delegado de protección de datos o punto de contacto, las posibles consecuencias de la violación y las medidas adoptadas o propuestas para solucionar el problema[RGPD-art-34 §2][RGPD-art-33 §4][RGPD-art-33 §5][RGPD-art-33 §6][RGPD-art-33 §7]. Además, se deben incluir recomendaciones para que la persona afectada pueda tomar las precauciones necesarias[RGPD-cons-86 §1].
> 
> No será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de protección técnicas y organizativas adecuadas (como el cifrado) que hicieron los datos ininteligibles para terceros[RGPD-art-34 §4], si se tomaron medidas posteriores que garanticen que ya no existe la probabilidad de que se produzca el alto riesgo[RGPD-art-34 §5], o si el aviso supusiera un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública o medida equivalente[RGPD-art-34 §6].
> 
> La autoridad de control puede exigir que se realice la comunicación si considera que existe la probabilidad de un alto riesgo, o bien puede decidir que se cumple alguna de las condiciones de exención mencionadas anteriormente[RGPD-art-34 §7].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: yes · cited: yes · 16.4 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, conlleve un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto ocurre especialmente si se utilizan nuevas tecnologías[RGPD-art-35 §1].
> 
> Esta evaluación es obligatoria en casos específicos como la elaboración de perfiles basada en un tratamiento automatizado que produzca efectos jurídicos o afecte significativamente a las personas[RGPD-art-35 §4], el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales[RGPD-art-35 §5], y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la necesidad y proporcionalidad del tratamiento, identificar los riesgos para los interesados y definir las medidas para afrontar dichos riesgos, incluyendo garantías y medidas de seguridad[RGPD-art-35 §12][RGPD-art-35 §13][RGPD-art-35 §14]. Además, se debe valorar la particular gravedad y probabilidad del riesgo considerando el ámbito y fines del tratamiento[RGPD-cons-90 §1].
> 
> Si el responsable tiene un delegado de protección de datos, debe solicitarle asesoramiento para realizar esta evaluación[RGPD-art-35 §2]. También se deben tener en cuenta los códigos de conducta aprobados para evaluar las repercusiones del tratamiento[RGPD-art-35 §15].
> 
> Si la evaluación muestra que el riesgo es alto y no puede mitigarse con las tecnologías y costes disponibles, es obligatorio consultar a la autoridad de control antes de empezar[RGPD-cons-84 §1][RGPD-cons-94 §1].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 24.6 s

> Las empresas y organizaciones que están obligadas a designar un delegado de protección de datos son aquellas que cumplen con los supuestos previstos en el artículo 37.1 del Reglamento (UE) 2016/679[LOPDGDD-art-34 §1][RGPD-art-37 §1]. Estos supuestos incluyen cuando el tratamiento lo realiza una autoridad u organismo público (excepto los tribunales en funciones judiciales), o cuando las actividades principales impliquen una observación habitual y sistemática de interesados a gran escala, o el tratamiento a gran escala de categorías especiales de datos o datos de condenas e infracciones penales[RGPD-art-37 §2][RGPD-art-37 §3][RGPD-art-37 §4].
> 
> Además, la ley española establece que es obligatorio designar un delegado en los siguientes casos específicos: los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes y universidades públicas y privadas[LOPDGDD-art-34 §3], las entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten datos a gran escala[LOPDGDD-art-34 §4], los prestadores de servicios de la sociedad de la información que elaboren perfiles de usuarios a gran escala[LOPDGDD-art-34 §5], las entidades de crédito[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], las empresas de servicios de inversión[LOPDGDD-art-34 §9], los distribuidores y comercializadores de energía eléctrica y gas natural[LOPDGDD-art-34 §10], las entidades responsables de ficheros comunes de solvencia o prevención de fraude[LOPDGDD-art-34 §11], las entidades de publicidad y prospección comercial que realicen perfiles o tratamientos basados en preferencias[LOPDGDD-art-34 §12], los centros sanitarios obligados a mantener historias clínicas[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos por canales electrónicos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].
> 
> Es importante notar que, mientras el RGPD establece los criterios generales de obligatoriedad basados en la naturaleza de la actividad y el volumen de datos, la LOPDGDD amplía esta obligación incluyendo sectores específicos como el educativo, el financiero, el energético o el de seguridad privada.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · 15.5 s

> Para transferir datos personales a un país fuera de la Unión Europea, como Estados Unidos, debes cumplir con las condiciones establecidas en el Reglamento para asegurar que el nivel de protección de las personas no se vea disminuido[RGPD-cons-101 §1]. Esto significa que la transferencia solo puede realizarse si cumples con las disposiciones específicas del Reglamento sobre transferencias a terceros países u organizaciones internacionales[RGPD-cons-101 §1].
> 
> Si no existe una decisión oficial que confirme que el país de destino ofrece una protección adecuada, es obligatorio que tú, como responsable del tratamiento, tomes medidas para compensar esa falta de protección[RGPD-cons-108 §1]. Estas garantías pueden incluir el uso de normas corporativas vinculantes, cláusulas tipo aprobadas por la Comisión o por una autoridad de control, o cláusulas contractuales autorizadas por una autoridad de control[RGPD-cons-108 §1]. Estas garantías deben asegurar que los interesados puedan ejercer sus derechos y obtener acciones legales efectivas, incluyendo el derecho a una reparación administrativa o judicial y a una indemnización[RGPD-cons-108 §1]. Además, deben respetar los principios de protección de datos desde el diseño y por defecto[RGPD-cons-108 §1].
> 
> Si tu empresa forma parte de un grupo empresarial y necesitas transmitir datos de clientes para fines administrativos internos a una empresa en un país tercero, puedes hacerlo basándote en un interés legítimo[RGPD-cons-48 §1]. Sin embargo, esto no te exime de cumplir con los principios generales aplicables a la transmisión de datos personales en el extranjero[RGPD-cons-48 §1].
> 
> Por otro lado, si la transferencia de datos se debe a una orden judicial o administrativa de un país tercero que no se basa en un tratado de asistencia judicial mutua, la transferencia solo será autorizada si se cumplen las condiciones del Reglamento, por ejemplo, si la comunicación es necesaria por una razón importante de interés público reconocida por el Derecho de la Unión o de los Estados miembros[RGPD-cons-115 §1].
> 
> Los apartados proporcionados no indican qué condiciones específicas debe cumplir el país de destino para ser considerado "adecuado" ni detallan qué cláusulas tipo específicas existen actualmente para Estados Unidos.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 28.9 s

> La cuantía de las multas depende de la gravedad de la infracción cometida. El Reglamento General de Protección de Datos establece que las infracciones de los principios básicos, los derechos de los interesados y las transferencias internacionales de datos pueden alcanzar multas de hasta 20.000.000 de euros o, en el caso de empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §19].
> 
> Por otro lado, el incumplimiento de las obligaciones del responsable, del encargado y de los organismos de certificación puede acarrear multas de hasta 10.000.000 de euros o, para empresas, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, optándose por la cifra más alta[RGPD-art-83 §14].
> 
> Además, el incumplimiento de las resoluciones de la autoridad de control también se sanciona con multas de hasta 20.000.000 de euros o hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, según corresponda[RGPD-art-83 §25].
> 
> Para determinar la cantidad exacta de la multa, la autoridad de control debe evaluar factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para reparar el daño, el grado de responsabilidad, las infracciones anteriores, la cooperación con la autoridad, las categorías de datos afectados y el beneficio obtenido por la infracción[RGPD-art-83 §2][RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §13].
> 
> La ley española (LOPDGDD) añade que, para estas sanciones, también se podrán tener en cuenta criterios adicionales como el carácter continuado de la infracción, la vinculación de la actividad del infractor con el tratamiento de datos, los beneficios obtenidos, la posibilidad de que la conducta del afectado haya inducido a la infracción, la afectación a los menores o el hecho de no disponer de un delegado de protección de datos cuando fuera obligatorio[LOPDGDD-art-76 §2][LOPDGDD-art-76 §3][LOPDGDD-art-76 §4][LOPDGDD-art-76 §5][LOPDGDD-art-76 §6][LOPDGDD-art-76 §8][LOPDGDD-art-76 §9].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 15.3 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales derivados de la infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por su parte, el encargado del tratamiento solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó el daño, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno será considerado responsable de todos los daños para asegurar que tú recibas una indemnización efectiva.[RGPD-art-82 §4]
> 
> En el caso de que varios responsables sean responsables del mismo daño, si uno de ellos paga la indemnización total, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para ejercer este derecho, las acciones judiciales deben presentarse ante los tribunales competentes del Estado miembro que se indica en el artículo 79, apartado 2.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 11.5 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos personales en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la del Reglamento General de Protección de Datos (RGPD), que establece una edad de 16 años como referencia general, aunque permite a los Estados miembros fijar una edad inferior siempre que no sea menor de 13 años[RGPD-art-8 §1][RGPD-art-8 §2]. Por lo tanto, la ley española concreta la edad mínima en 14 años para que el menor pueda decidir por sí mismo[LOPDGDD-art-7 §1].
> 
> Si el menor tiene menos de 14 años, el tratamiento de sus datos solo será legal si el consentimiento es otorgado o autorizado por el titular de la patria potestad o tutela[LOPDGDD-art-7 §3]. En estos casos, el consentimiento debe ajustarse a lo que los padres o tutores determinen[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 12.4 s

> Tu empleador puede acceder a los contenidos de los medios digitales que te ha facilitado, pero solo con el objetivo de controlar el cumplimiento de tus obligaciones laborales o estatutarias y para garantizar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Sin embargo, tienes derecho a la protección de tu intimidad en el uso de esos dispositivos[LOPDGDD-art-87 §1]. Por ello, la empresa debe establecer criterios de uso que respeten los estándares mínimos de protección de tu intimidad, basándose en los usos sociales y los derechos legales, y en la elaboración de estas normas deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3]. Además, tú debes ser informado de cuáles son estos criterios de utilización[LOPDGDD-art-87 §5].
> 
> Si la empresa ha permitido que utilices el dispositivo para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo determinar en qué períodos puedes usar el dispositivo para fines personales[LOPDGDD-art-87 §4].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 17.8 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan ciertas condiciones. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el artículo 20.3 del Estatuto de los Trabajadores y en la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites inherentes[LOPDGDD-art-89 §1][LOPDGDD-art-90 §1].
> 
> Para que esta vigilancia sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma expresa, clara y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el empleador debe informar de forma expresa, clara e inequívoca sobre la existencia y características de los dispositivos, así como sobre la posibilidad de ejercer los derechos de acceso, rectificación, limitación y supresión[LOPDGDD-art-90 §2].
> 
> La finalidad de este tratamiento de imágenes debe ser la preservación de la seguridad de las personas, bienes e instalaciones[LOPDGDD-art-22 §1]. En el caso de captar imágenes de la vía pública, esto solo es posible en la medida en que resulte imprescindible para dicha finalidad, salvo que sea necesario para garantizar la seguridad de bienes o infraestructuras estratégicas, sin que se puedan captar imágenes del interior de un domicilio privado[LOPDGDD-art-22 §2][LOPDGDD-art-22 §3].
> 
> Existen prohibiciones y límites específicos: nunca se permite la instalación de cámaras en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Asimismo, el tratamiento de datos por parte del empleador se somete específicamente a lo regulado en el artículo 89 de la LOPDGDD[LOPDGDD-art-22 §12].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 17.5 s

> No, no pueden obligarte a contestar mensajes de trabajo fuera de tu horario laboral. Tienes derecho a la desconexión digital para asegurar que se respete tu tiempo de descanso, vacaciones y permisos, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá del tipo de relación laboral y se decidirá mediante la negociación colectiva o, si no existe, mediante un acuerdo entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2].
> 
> Para garantizar este derecho, el empleador debe crear una política interna dirigida a todos los trabajadores, incluso a los directivos. Esta política debe definir cómo se ejercerá la desconexión y qué medidas de formación se darán para evitar la fatiga por el uso de herramientas tecnológicas[LOPDGDD-art-88 §3]. Esta protección se mantiene incluso si trabajas a distancia o si usas herramientas de trabajo en tu domicilio[LOPDGDD-art-88 §3].
> 
> Además, la ley española permite que los Estados miembros establezcan normas más específicas para proteger los derechos de los trabajadores en el ámbito laboral, como la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben incluir medidas para proteger la dignidad humana y los derechos fundamentales, prestando especial atención a la transparencia y a los sistemas de supervisión en el trabajo[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 15.8 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, y también su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, existe una excepción: no podrán acceder a esos datos ni solicitar su modificación o eliminación si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. No obstante, esta prohibición no impide que los herederos accedan a los datos que tengan carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si su padre designó específicamente a personas o instituciones para esta tarea, estas también podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones que él haya dejado[LOPDGDD-art-3 §3].
> 
> En el caso de que se trate de personas con discapacidad, estas facultades también pueden ser ejercidas por quienes hayan sido designados para funciones de apoyo, siempre que dichas funciones incluyan estas capacidades[LOPDGDD-art-3 §6].
> 
> Además, si el fallecido era menor de edad, estas facultades pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 11.1 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-90 §1].
> 
> Para que esto sea legal, la empresa tiene la obligación de informarte de forma previa, clara e inequívoca sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 18.8 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde que se captan[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para demostrar la comisión de actos que afecten a la integridad de personas, bienes o instalaciones, se podrán guardar por más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que la grabación existe[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 18.1 s

> Puedes dejar de recibir publicidad mediante el uso de sistemas de exclusión publicitaria, los cuales permiten el tratamiento de datos para evitar el envío de comunicaciones comerciales a quienes hayan manifestado su negativa u oposición a recibirlas[LOPDGDD-art-23 §1]. Estos sistemas pueden ser generales o sectoriales, creados por asociaciones u organismos específicos, y pueden incluir servicios de preferencia para limitar la recepción de comunicaciones de determinadas empresas[LOPDGDD-art-23 §2].
> 
> Si manifiestas a una empresa tu deseo de que tus datos no se usen para enviarte publicidad comercial, esta tiene la obligación de informarte sobre los sistemas de exclusión existentes, pudiendo remitirte a la información que la autoridad de control publica en su sede electrónica[LOPDGDD-art-23 §5]. Quienes realicen mercadotecnia directa deben consultar estos sistemas antes de actuar y excluir los datos de quienes se hayan opuesto, siendo suficiente consultar la relación publicada por la autoridad[LOPDGDD-art-23 §6]. No es necesario realizar esta consulta si ya has dado tu consentimiento para recibir la comunicación[LOPDGDD-art-23 §7].
> 
> Además, tienes el derecho legal de oponerte en cualquier momento al tratamiento de tus datos para fines de mercadotecnia directa, lo que incluye la elaboración de perfiles relacionados con dicha publicidad[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho de oposición, el tratamiento de tus datos para esos fines debe detenerse inmediatamente[RGPD-art-21 §3].
> 
> Los apartados proporcionados no explican cómo acceder específicamente a estos sistemas o cómo solicitar la baja en una base de datos privada de una empresa que no es parte de un sistema de exclusión, ya que el texto se centra en la existencia y funcionamiento de los sistemas de exclusión y en el derecho de oposición general.

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 12.4 s

> Los tratamientos de datos personales que sean necesarios para garantizar la protección de las personas que informen sobre infracciones normativas son legales.[LOPDGDD-art-24 §1]
> 
> Estos tratamientos deben ajustarse a lo establecido en el Reglamento (UE) 2016/679 (RGPD), en la propia Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD), y en la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción.[LOPDGDD-art-24 §2]

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 29.9 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, la normativa establece que las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 15.8 s

> Tienes derecho a que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. Para determinar esto, se tendrá en cuenta el tiempo transcurrido, los fines para los que se recogieron los datos y el interés público de la información[LOPDGDD-art-93 §1].
> 
> También puedes solicitar la eliminación si las circunstancias personales que alegues demuestren que tus derechos prevalecen sobre el mantenimiento de esos enlaces por parte del servicio de búsqueda[LOPDGDD-art-93 §2].
> 
> Es importante saber que este derecho existe incluso si la conservación de la información en el sitio web original es legal y no se ha borrado de allí[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por su parte, el Reglamento General de Protección de Datos establece que tienes derecho al olvido si la retención de tus datos infringe la normativa[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, especialmente en internet, pudiendo ejercerlo incluso cuando ya seas mayor[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede seguir siendo legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de investigación científica o histórica[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 10.4 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se podrán destruir los datos si existe una obligación legal para su conservación; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otro lado, el encargado del tratamiento tiene la posibilidad de conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
