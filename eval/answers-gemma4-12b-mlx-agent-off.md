# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `off`. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 29 / 3 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 270 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 75% |
| · answered without it (may mislead) | 1 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 25.5 s / 59.3 s |
| Context check, median | 10.4 s |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 33.1 s

> Se considera dato personal cualquier información sobre una persona física identificada o identificable[RGPD-art-4 §2]. Esto significa que se incluye a cualquier persona cuya identidad pueda determinarse, ya sea de forma directa o indirecta, mediante un identificador como el nombre, un número de identificación, datos de localización, un identificador en línea o elementos propios de su identidad física, fisiológica, genética, psíquica, económica, cultural o social[RGPD-art-4 §2].
> 
> Los datos personales seudonimizados también se consideran información sobre una persona identificable, siempre que se puedan atribuir a un interesado mediante el uso de información adicional[RGPD-cons-26 §1]. Por el contrario, la información anónima, que no guarda relación con una persona identificada o identificable, o que ha sido convertida en anónima de forma que el interesado deje de ser identificable, no está sujeta a los principios de protección de datos[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 23.6 s

> Cualquier empresa que trate datos debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1]. Además, los datos deben recogerse con fines específicos, explícitos y legítimos, y no pueden usarse después para fines incompatibles con los originales[RGPD-art-5 §3].
> 
> Es obligatorio aplicar el principio de minimización de datos, por lo que la información debe ser adecuada, pertinente y limitada estrictamente a lo necesario para los fines previstos[RGPD-art-5 §4]. Asimismo, la empresa debe garantizar la exactitud de los datos, adoptando medidas para rectificar o suprimir sin demora cualquier información inexacta[RGPD-art-5 §5].
> 
> En cuanto a la conservación, los datos deben mantenerse por un tiempo no superior al necesario para los fines del tratamiento, a menos que se trate de fines de archivo en interés público, investigación o estadísticas[RGPD-art-5 §6]. También se debe garantizar la integridad y confidencialidad de la información mediante medidas técnicas y organizativas que protejan contra el acceso no autorizado, la pérdida o el daño accidental[RGPD-art-5 §7].
> 
> Finalmente, la empresa debe cumplir con el principio de responsabilidad proactiva, lo que significa que el responsable del tratamiento es el encargado de cumplir con todos estos principios y debe ser capaz de demostrarlo[RGPD-art-5 §8]. Para lograrlo, se recomienda aplicar medidas de protección desde el diseño y por defecto, como reducir el tratamiento de datos al mínimo o seudonimizarlos lo antes posible[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · **“not enough”** · 7.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 22.6 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario se eche atrás no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, la ley exige que sea tan fácil retirar el consentimiento como darlo[RGPD-art-7 §3].
> 
> Antes de que el usuario dé su consentimiento, el responsable debe informarle de que tiene este derecho de retirada[RGPD-art-7 §3]. También se debe asegurar que, si el consentimiento se pide en un documento escrito que incluya otros temas, la solicitud de consentimiento esté claramente separada, sea fácil de entender y utilice un lenguaje sencillo[RGPD-art-7 §2].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 15.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica la base jurídica ni las condiciones concretas para que una aplicación (como responsable del tratamiento) pueda tratar datos de salud, solo se describen las finalidades y excepciones para autoridades o investigación. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 35.7 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle información en el momento de la recogida[RGPD-art-13 §1][RGPD-cons-61 §1]. Esta información debe garantizar un tratamiento leal y transparente[RGPD-cons-60 §1] e incluye la identidad y datos de contacto del responsable[RGPD-art-13 §2], así como los de su representante y del delegado de protección de datos, si existen[RGPD-art-13 §3].
> 
> Debes indicar los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4]. Si te basas en intereses legítimos, debes especificar cuáles son[RGPD-art-13 §5]. También debes informar sobre los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6] y, si aplica, sobre la intención de transferir datos a terceros países u organizaciones internacionales, detallando las garantías y medios para obtener copias de estas[RGPD-art-13 §7].
> 
> Es obligatorio informar sobre el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. El cliente debe conocer sus derechos a acceder, rectificar, suprimir, limitar el tratamiento u oponerse a él, así como el derecho a la portabilidad[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11]. Además, debe conocer su derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la comunicación de datos es un requisito legal o contractual, debes informar si el cliente está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-art-13 §13]. También debes informar sobre la existencia de decisiones automatizadas o elaboración de perfiles, explicando la lógica aplicada y las consecuencias previstas[RGPD-art-13 §14].
> 
> Finalmente, si planeas usar los datos para un fin distinto al original, debes informar sobre ese nuevo fin y cualquier información adicional pertinente antes de realizar dicho tratamiento[RGPD-art-13 §15]. No es necesario dar esta información si el cliente ya la posee[RGPD-art-13 §16].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 35.9 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de información o actuación sobre tus derechos[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede alargarse otros dos meses si la solicitud es compleja o si hay un gran número de ellas, pero la empresa debe avisarte de esta demora en el plazo de un mes desde que recibió tu petición, explicando los motivos[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, indicando las razones por las que no actúa y cómo puedes presentar una reclamación o acudir a la vía judicial[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 43.2 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron[RGPD-art-17 §2]. También puedes pedir que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5]. Además, tienes derecho a que se supriman los datos cuando se cumpla una obligación legal de la Unión o de los Estados miembros[RGPD-art-17 §6] o cuando se hayan obtenido en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7].
> 
> Sin embargo, este derecho no es absoluto. No puedes exigir la supresión si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación científica, o para la defensa de reclamaciones[RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el contexto específico de redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1]. También puedes solicitar la supresión de datos que terceros hayan publicado sobre ti si estos son inadecuados, inexactos, no pertinentes, excesivos o han perdido vigencia por el paso del tiempo[LOPDGDD-art-94 §2]. Si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos, la supresión debe procederse[LOPDGDD-art-94 §3]. No obstante, se exceptúan de esta última regla los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Si los datos fueron facilitados durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir con los criterios de adecuación o relevancia mencionados anteriormente[LOPDGDD-art-94 §5].
> 
> El RGPD establece que, si has hecho públicos tus datos y tienes derecho a su supresión, el responsable debe tomar medidas razonables (según la tecnología y costes) para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces o copias[RGPD-art-17 §8]. Esto se refuerza en los considerandos del RGPD, donde se explica que el derecho al olvido debe ampliarse para que el responsable informe a otros tratadores sobre la supresión de enlaces o réplicas[RGPD-cons-66 §1].
> 
> Finalmente, si el responsable no cumple, la autoridad de control tiene poderes para ordenar la supresión de datos, imponer sanciones o incluso solicitar información y acceder a los locales del responsable para asegurar que se cumpla la normativa[RGPD-art-58 §1][RGPD-art-58 §11][RGPD-art-58 §12][RGPD-art-58 §15].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 22.7 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Este derecho de portabilidad se aplica siempre que el tratamiento de tus datos se realice por medios automatizados[RGPD-art-20 §3] y que la base legal para el tratamiento sea tu consentimiento o la ejecución de un contrato[RGPD-art-20 §2].
> 
> Es importante que sepas que este derecho no se aplica si el tratamiento de tus datos es necesario para cumplir una misión realizada en interés público o en el ejercicio de poderes públicos[RGPD-art-20 §5]. Tampoco puedes usar este derecho si esto afecta negativamente a los derechos y libertades de otras personas[RGPD-art-20 §6].
> 
> El Reglamento aclara que este derecho no obliga a la empresa a mantener sistemas que sean compatibles técnicamente[RGPD-cons-68 §1]. Además, el derecho a la portabilidad no sustituye ni afecta a tu derecho a que se supriman tus datos, aunque durante el tiempo que los datos sean necesarios para cumplir un contrato, estos no podrán ser borrados[RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: yes · cited: yes · 30.9 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento[RGPD-art-22 §3], si está autorizada por el Derecho de la Unión o de los Estados miembros[RGPD-art-22 §4] o si has dado tu consentimiento explícito[RGPD-art-22 §5].
> 
> En estos casos permitidos, el responsable del tratamiento debe garantizar que puedes solicitar intervención humana, expresar tu punto de vista e impugnar la decisión[RGPD-art-22 §6]. Además, el tratamiento debe incluir garantías como la información específica sobre la decisión y el derecho a recibir una explicación de la misma[RGPD-cons-71 §1].
> 
> Es importante señalar que estas decisiones no pueden basarse en categorías especiales de datos personales (como salud o religión), a menos que se cumplan condiciones muy específicas y se tomen medidas de protección adecuadas[RGPD-art-22 §7]. Asimismo, el responsable debe usar procedimientos estadísticos adecuados para evitar errores o discriminaciones por motivos de raza, religión u orientación sexual[RGPD-cons-71 §2].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 18.7 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas para garantizar que el cumplimiento de la normativa esté integrado en el desarrollo de los productos, servicios y aplicaciones desde su creación[RGPD-cons-78 §1]. Esto implica que, al determinar los medios de tratamiento, se deben aplicar medidas como la seudonimización y la minimización de datos para proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Este enfoque requiere que el sistema esté configurado por defecto para que solo se traten los datos estrictamente necesarios para los fines específicos, limitando la cantidad de datos recogidos, su duración y quién puede acceder a ellos[RGPD-art-25 §2]. Además, se busca que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Para lograrlo, se recomienda que los productores de productos y servicios tengan en cuenta el derecho a la protección de datos durante el diseño, asegurando que los responsables y encargados puedan cumplir con sus obligaciones según el estado de la técnica[RGPD-cons-78 §1]. Estas medidas incluyen reducir al máximo el tratamiento de datos, dar transparencia a sus funciones y permitir que los interesados supervisen el tratamiento[RGPD-cons-78 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 30.3 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe estar por escrito o en formato electrónico y vincularlo legalmente respecto de usted[RGPD-art-28 §18][RGPD-art-28 §3].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas, incluyendo las transferencias a terceros países o internacionales, a menos que la ley le obligue a lo contrario[RGPD-art-28 §4].
> 
> El proveedor debe garantizar que las personas autorizadas para tratar los datos se comprometan a respetar la confidencialidad[RGPD-art-28 §5] y que tomará todas las medidas necesarias de seguridad[RGPD-art-28 §6]. También debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8] y a ayudarle a cumplir con las obligaciones de seguridad y notificación de brechas[RGPD-art-28 §9].
> 
> Finalmente, el contrato debe incluir que el proveedor suprimirá o devolverá todos los datos al finalizar los servicios, a menos que la ley exija su conservación[RGPD-art-28 §10], y que pondrá a su disposición la información necesaria para demostrar el cumplimiento de estas obligaciones y para permitir auditorías o inspecciones[RGPD-art-28 §11]. Si el proveedor decide contratar a otro subencargado, este debe cumplir con las mismas obligaciones de protección de datos que usted le impuso a él, y el proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese tercero[RGPD-art-28 §13].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 23.8 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1][LOPDGDD-art-31 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española añade que este registro puede organizarse en conjuntos estructurados de datos y que debes especificar las actividades según sus finalidades[LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, es obligatorio comunicarle cualquier cambio, añadidura o supresión que hagas en dicho registro[LOPDGDD-art-31 §3].
> 
> Es importante que este registro sea transparente y claro, ya que el tratamiento de datos debe ser lícito y leal, garantizando que las personas sepan exactamente qué datos se recogen y para qué fines[RGPD-cons-39 §1]. Por ello, debes establecer plazos de conservación y asegurar que los datos sean adecuados y pertinentes para los fines previstos[RGPD-cons-39 §1].
> 
> Existen excepciones a la obligación de llevar este registro si tu empresa emplea menos de 250 personas, a menos que el tratamiento sea recurrente, incluya categorías especiales de datos o suponga un riesgo para los derechos de las personas[RGPD-art-30 §5].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 26.8 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación no se puede realizar en las 72 horas, se debe indicar el motivo del retraso[RGPD-art-33 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe incluir la naturaleza de la violación y recomendaciones para que la persona afectada pueda tomar medidas de protección[RGPD-cons-86 §1].
> 
> El responsable debe documentar cualquier violación de la seguridad, incluyendo los hechos, sus efectos y las medidas correctivas adoptadas[RGPD-art-33 §9]. Asimismo, se debe verificar que se han aplicado las protecciones tecnológicas y medidas organizativas adecuadas para detectar la violación y comunicar la noticia rápidamente[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 23.5 s

> Sí, es obligatorio comunicar la violación de la seguridad a las personas afectadas cuando sea probable que esta suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, describiendo la naturaleza de la violación y proporcionando, como mínimo, el nombre y datos de contacto del delegado de protección de datos o punto de contacto, las posibles consecuencias de la violación y las medidas adoptadas o propuestas para solucionar el problema[RGPD-art-34 §2][RGPD-art-33 §4][RGPD-art-33 §5][RGPD-art-33 §6][RGPD-art-33 §7]. El objetivo es permitir que la persona afectada tome las precauciones necesarias[RGPD-cons-86 §1].
> 
> Sin embargo, no será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de protección técnicas y organizativas adecuadas (como el cifrado) que hicieron los datos ininteligibles para terceros[RGPD-art-34 §4], si se tomaron medidas posteriores que garanticen que ya no existe la probabilidad de que se produzca ese alto riesgo[RGPD-art-34 §5], o si la comunicación supusiera un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública o medida equivalente[RGPD-art-34 §6].
> 
> Es importante tener en cuenta que la autoridad de control puede exigir la comunicación si considera que existe un alto riesgo, incluso si el responsable no la ha realizado voluntariamente[RGPD-art-34 §7]. Además, la notificación debe realizarse considerando la gravedad de la violación y sus efectos adversos para el interesado[RGPD-cons-87 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: yes · cited: yes · 26.3 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, conlleve un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la particular gravedad y probabilidad del riesgo considerando el contexto y los fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir la descripción de las operaciones previstas, su necesidad y proporcionalidad, y los riesgos para los interesados[RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. También es obligatorio incluir las medidas y garantías para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> Además, el responsable debe evaluar los riesgos inherentes para garantizar la seguridad y evitar infracciones, considerando factores como el estado de la técnica y el coste de aplicación[RGPD-cons-83 §1]. En este análisis de seguridad, se deben considerar riesgos como la pérdida, destrucción o acceso no autorizado a los datos[RGPD-cons-83 §1].
> 
> Si la evaluación muestra que el tratamiento implica un alto riesgo que no puede mitigarse con las tecnologías y costes disponibles, es obligatorio consultar a la autoridad de control antes de empezar[RGPD-cons-84 §1][RGPD-cons-94 §1]. El responsable debe solicitar este asesoramiento y, cuando sea necesario, solicitar la opinión de los interesados[RGPD-art-35 §2][RGPD-art-35 §16].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 39.0 s

> Las empresas y entidades que están obligadas a designar un delegado de protección de datos son aquellas que cumplen con los supuestos previstos en el artículo 37.1 del Reglamento (UE) 2016/679[LOPDGDD-art-34 §1][RGPD-art-37 §1]. Estos supuestos incluyen cuando el tratamiento lo realiza una autoridad u organismo público (excepto los tribunales en funciones judiciales), o cuando las actividades principales impliquen una observación habitual y sistemática de interesados a gran escala, o el tratamiento a gran escala de categorías especiales de datos o datos de condenas e infracciones penales[RGPD-art-37 §2][RGPD-art-37 §3][RGPD-art-37 §4].
> 
> Además, la ley española establece que la designación es obligatoria en todo caso para las siguientes entidades: los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes y universidades públicas y privadas[LOPDGDD-art-34 §3], las entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten datos a gran escala[LOPDGDD-art-34 §4], los prestadores de servicios de la sociedad de la información que elaboren perfiles de usuarios a gran escala[LOPDGDD-art-34 §5], las entidades de crédito[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], las empresas de servicios de inversión[LOPDGDD-art-34 §9], los distribuidores y comercializadores de energía eléctrica y gas natural[LOPDGDD-art-34 §10], las entidades responsables de ficheros comunes de solvencia o prevención de fraude[LOPDGDD-art-34 §11], las entidades de publicidad y prospección comercial que realicen perfiles o tratamientos basados en preferencias[LOPDGDD-art-34 §12], los centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos por canales electrónicos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].
> 
> Es importante notar que, mientras el Reglamento General de Protección de Datos (RGPD) se centra en la naturaleza de la actividad (como el volumen de datos o el tipo de entidad), la Ley Orgánica (LOPDGDD) amplía y concreta la obligación para sectores específicos en España, como el sector educativo, financiero, energético o de seguridad privada.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 6.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 48.1 s

> La cuantía de las multas depende de la gravedad de la infracción cometida. El Reglamento General de Protección de Datos (RGPD) establece que las infracciones de los principios básicos, los derechos de los interesados y las transferencias internacionales de datos pueden alcanzar multas de hasta 20.000.000 de euros o, en el caso de empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §19][RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22].
> 
> Por otro lado, el incumplimiento de las obligaciones del responsable, del encargado y de los organismos de certificación puede acarrear multas de hasta 10.000.000 de euros o, para empresas, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, optándose por la cifra más alta[RGPD-art-83 §15][RGPD-art-83 §16][RGPD-art-83 §17][RGPD-art-83 §18].
> 
> Asimismo, el incumplimiento de las resoluciones de la autoridad de control también se sanciona con las multas más elevadas, es decir, hasta 20.000.000 de euros o el 4 % del volumen de negocio total anual global del ejercicio anterior[RGPD-art-83 §25][RGPD-art-83 §26].
> 
> Para determinar la cantidad exacta de la multa, la autoridad de control debe evaluar factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para reparar el daño, el grado de cooperación con la autoridad y las categorías de datos afectados[RGPD-art-83 §2][RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> La Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD) añade que, además de los criterios del RGPD, se pueden tener en cuenta factores como el carácter continuado de la infracción, la vinculación de la actividad con el tratamiento de datos, los beneficios obtenidos por el infractor, la afectación a los menores o el hecho de no disponer de un delegado de protección de datos cuando fuera obligatorio[LOPDGDD-art-76 §2][LOPDGDD-art-76 §3][LOPDGDD-art-76 §4][LOPDGDD-art-76 §5][LOPDGDD-art-76 §6][LOPDGDD-art-76 §8][LOPDGDD-art-76 §9].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 24.6 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que resulten de una infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, si la empresa actúa como encargada del tratamiento, solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó los daños, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno de ellos será considerado responsable de la totalidad de los daños para asegurar que tú puedas recibir una indemnización efectiva.[RGPD-art-82 §4]
> 
> En el caso de que varios responsables sean responsables de los daños, si uno de ellos paga la indemnización total, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para ejercer este derecho a indemnización, deberás presentar las acciones judiciales ante los tribunales competentes del Estado miembro que se indique en el artículo 79, apartado 2.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 19.1 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la del Reglamento General de Protección de Datos (RGPD), que establece por defecto una edad de 16 años para que el consentimiento sea válido sin intervención de los padres[RGPD-art-8 §1]. Sin embargo, el RGPD permite que cada país fije una edad menor, siempre que no sea inferior a los 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, en nuestro país, el límite legal para que un menor actúe por sí mismo es de 14 años[LOPDGDD-art-7 §1]. Si el menor tiene menos de esa edad, el consentimiento debe ser otorgado o autorizado por el titular de la patria potestad o tutela[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 20.3 s

> Tu empleador puede acceder a los contenidos de los dispositivos digitales que te ha facilitado, pero solo con el objetivo de controlar el cumplimiento de tus obligaciones laborales o estatutarias y para garantizar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Sin embargo, para que este acceso sea legal, la empresa debe establecer criterios de uso que respeten tu intimidad y se ajusten a los estándares sociales y legales[LOPDGDD-art-87 §3]. Además, es obligatorio que se te informe sobre estos criterios de utilización[LOPDGDD-art-87 §5].
> 
> Si la empresa permite que uses el dispositivo para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo definir en qué momentos puedes usar el dispositivo para asuntos personales[LOPDGDD-art-87 §4].
> 
> En resumen, tienes derecho a la protección de tu intimidad en el uso de los dispositivos que te proporciona la empresa[LOPDGDD-art-87 §1].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 26.9 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan ciertas condiciones. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el artículo 20.3 del Estatuto de los Trabajadores y en la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites inherentes[LOPDGDD-art-89 §1].
> 
> Para que esta vigilancia sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma expresa, clara y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el tratamiento de imágenes por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la ley[LOPDGDD-art-22 §12].
> 
> Es importante destacar que la ley permite el tratamiento de imágenes mediante cámaras con la finalidad de preservar la seguridad de las personas, bienes e instalaciones[LOPDGDD-art-22 §1]. No obstante, la ley española añade una protección específica para el ámbito laboral al exigir que el empleador informe de manera expresa y clara sobre el uso de cámaras para funciones de control[LOPDGDD-art-89 §1].
> 
> Existen limitaciones importantes: nunca se podrá instalar videovigilancia en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Además, si se captara la comisión flagrante de un acto ilícito, se consideraría cumplido el deber de informar si existe el dispositivo de información requerido por la ley[LOPDGDD-art-89 §2].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 28.0 s

> No, no pueden obligarte a contestar mensajes del trabajo fuera de tu horario laboral. Tienes derecho a la desconexión digital para garantizar que se respete tu tiempo de descanso, permisos y vacaciones, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá de la naturaleza de tu relación laboral y se ajustará a lo que se acuerde en la negociación colectiva o entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2]. Además, la empresa debe elaborar una política interna que defina cómo se ejerce este derecho y que incluya acciones de formación para evitar la fatiga informática[LOPDGDD-art-88 §3].
> 
> Esta normativa española se apoya en el RGPD, el cual permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, especialmente en la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los derechos fundamentales de los trabajadores[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 32.8 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido, y también su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, la prohibición no afectará al derecho de los herederos a acceder a los datos de carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si su padre designó específicamente a personas o instituciones para estas tareas, estas podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de personas fallecidas menores de edad, estas facultades también pueden ser ejercidas por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5]. Si se trataba de personas con discapacidad, también pueden ejercer estas facultades quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades estén incluidas en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Respecto a los contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas vinculadas por razones familiares o de hecho y los herederos pueden solicitar el acceso y dar instrucciones sobre el uso, destino o supresión de dichos contenidos[LOPDGDD-art-96 §2]. Al igual que en el caso anterior, no podrán hacerlo si el fallecido lo prohibió expresamente o si la ley así lo establece, sin que esto afecte al derecho de los herederos a acceder al caudal relicto[LOPDGDD-art-96 §3].
> 
> El albacea testamentario y la persona o institución designada por el fallecido también pueden solicitar el acceso a los contenidos para cumplir con las instrucciones recibidas[LOPDGDD-art-96 §4]. Estas personas legitimadas pueden decidir sobre el mantenimiento o la eliminación de los perfiles en redes sociales o servicios equivalentes, a menos que el fallecido haya dejado instrucciones específicas sobre esta cuestión[LOPDGDD-art-96 §7]. Si se solicita la eliminación del perfil, el responsable del servicio debe proceder sin demora[LOPDGDD-art-96 §8].
> 
> En el caso de menores de edad, estas facultades también pueden ser ejercidas por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-96 §5]. Para personas con discapacidad, también pueden ejercer estas facultades quienes hayan sido designados para funciones de apoyo[LOPDGDD-art-96 §6].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 21.9 s

> Las empresas pueden tratar los datos obtenidos mediante sistemas de geolocalización para controlar a los trabajadores o empleados públicos[LOPDGDD-art-90 §1]. Sin embargo, esta actividad debe realizarse dentro del marco legal y respetando los límites que este establece[LOPDGDD-art-90 §1].
> 
> Para que esto sea legal, la empresa tiene la obligación de informarte de manera previa, clara e inequívoca sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben avisarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].
> 
> Los apartados proporcionados no indican específicamente si el seguimiento de una furgoneta está permitido en todos los casos, pero sí establecen que el tratamiento de estos datos está vinculado a las funciones de control previstas en el artículo 20.3 del Estatuto de los Trabajadores y en la legislación de función pública[LOPDGDD-art-90 §1].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 35.6 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para demostrar la comisión de actos que afecten a la integridad de personas, bienes o instalaciones, se podrán guardar por más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que la grabación existe[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 27.7 s

> Puedes dejar de recibir publicidad mediante el uso de sistemas de exclusión publicitaria, los cuales permiten el tratamiento de datos para evitar el envío de comunicaciones comerciales a quienes hayan manifestado su negativa u oposición a recibirlas[LOPDGDD-art-23 §1]. Estos sistemas pueden ser generales o sectoriales, creados por asociaciones u organismos específicos, y pueden incluir servicios de preferencia para limitar la recepción de comunicaciones de determinadas empresas[LOPDGDD-art-23 §2].
> 
> Si manifiestas a una empresa tu deseo de no recibir comunicaciones comerciales, esta tiene la obligación de informarte sobre los sistemas de exclusión existentes, pudiendo remitirte a la información que la autoridad de control publica en su sede electrónica[LOPDGDD-art-23 §5][LOPDGDD-art-23 §4]. Por tu parte, quienes realicen mercadotecnia directa deben consultar estos sistemas y excluir tus datos si has manifestado tu oposición, aunque no es necesario consultar el sistema si ya has dado tu consentimiento para recibir la comunicación[LOPDGDD-art-23 §6][LOPDGDD-art-23 §7].
> 
> Además, tienes un derecho fundamental a oponerte en cualquier momento al tratamiento de tus datos para fines de mercadotecnia directa, incluida la elaboración de perfiles relacionados con dicha publicidad[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho de oposición, el responsable del tratamiento debe dejar de tratar tus datos para esos fines específicos[RGPD-art-21 §3]. Este derecho debe informarse claramente al interesado en el momento de la primera comunicación[RGPD-art-21 §4].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 23.0 s

> Los tratamientos de datos personales que sean necesarios para garantizar la protección de las personas que informen sobre infracciones normativas son lícitos[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo que establece el Reglamento (UE) 2016/679 (RGPD), a lo que indica esta ley orgánica (LOPDGDD) y a la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 59.3 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> Por otro lado, la normativa establece que el plazo de prescripción de las sanciones depende de su cuantía: las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 23.5 s

> Sí, tienes derecho a solicitar que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. También puedes pedir la eliminación si tus circunstancias personales demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces[LOPDGDD-art-93 §2].
> 
> Este derecho se aplica incluso si la información sigue siendo legalmente válida en el sitio web original donde se publicó[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impide que la información siga siendo accesible si se utiliza un criterio de búsqueda distinto a tu nombre[LOPDGDD-art-93 §4].
> 
> Por su parte, el Reglamento General de Protección de Datos establece que tienes derecho al olvido si la retención de tus datos infringe la normativa[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, aunque ya no seas niño[RGPD-cons-65 §1]. Sin embargo, la retención de los datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público o fines de investigación[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 18.9 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se podrán destruir los datos si existe una obligación legal de conservarlos; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otro lado, el encargado del tratamiento tiene la posibilidad de conservar los datos, siempre que estén debidamente bloqueados, mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
