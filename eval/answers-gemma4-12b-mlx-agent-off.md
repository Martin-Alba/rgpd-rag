# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `off`. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 28 / 4 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 260 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 96% |
| · “not enough” (false alarm) | 4% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 75% |
| · answered without it (may mislead) | 1 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 24.3 s / 59.6 s |
| Context check, median | 10.6 s |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 37.1 s

> Un dato personal es cualquier información sobre una persona física identificada o identificable[RGPD-art-4 §2]. Se considera identificable a cualquier persona cuya identidad pueda determinarse, ya sea de forma directa o indirecta, mediante un identificador como su nombre, un número de identificación, datos de localización, un identificador en línea o elementos propios de su identidad física, fisiológica, genética, psíquica, económica, cultural o social[RGPD-art-4 §2].
> 
> Para determinar si una persona es identificable, deben tenerse en cuenta todos los medios que razonablemente pueda utilizar el responsable del tratamiento o cualquier otra persona para identificarla[RGPD-cons-26 §1]. Para evaluar si existe una probabilidad razonable de que se utilicen estos medios, se consideran factores objetivos como el coste y el tiempo necesarios para la identificación, teniendo en cuenta la tecnología disponible en el momento del tratamiento y los avances tecnológicos[RGPD-cons-26 §1].
> 
> Los datos personales seudonimizados también se consideran información sobre una persona identificable, siempre que se puedan atribuir a una persona física mediante el uso de información adicional[RGPD-cons-26 §1]. Por el contrario, la información anónima, es decir, aquella que no guarda relación con una persona identificada o identificable, o que ha sido convertida en anónima de forma que el interesado deje de ser identificable, no se considera dato personal y no está afectada por el Reglamento[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 22.9 s

> Cualquier empresa que trate datos personales debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas físicas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1].
> 
> Los datos deben recogerse con fines específicos, explícitos y legítimos, y no pueden usarse después para fines incompatibles con los originales[RGPD-art-5 §3]. Además, la empresa debe aplicar la minimización de datos, asegurándose de que la información sea adecuada, pertinente y estrictamente necesaria para los fines previstos[RGPD-art-5 §4][RGPD-cons-39 §1].
> 
> Es obligatorio garantizar la exactitud de los datos, adoptando medidas para rectificar o suprimir sin demora cualquier información inexacta[RGPD-art-5 §5][RGPD-cons-39 §1]. Asimismo, se debe respetar la limitación del plazo de conservación, manteniendo los datos solo durante el tiempo necesario para su finalidad, a menos que se trate de fines de archivo en interés público, investigación o estadísticas[RGPD-art-5 §6][RGPD-cons-39 §1].
> 
> La empresa debe garantizar la integridad y confidencialidad de los datos mediante medidas técnicas y organizativas que protejan la información contra accesos no autorizados, pérdidas o daños accidentales[RGPD-art-5 §7][RGPD-cons-39 §1]. Finalmente, el responsable del tratamiento es responsable de cumplir con todos estos principios y debe ser capaz de demostrarlo[RGPD-art-5 §8].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · **“not enough”** · 7.5 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 21.3 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario retire su consentimiento no afecta a la legalidad del tratamiento de datos que se realizó antes de esa retirada[RGPD-art-7 §3]. Además, la normativa exige que sea tan fácil retirar el consentimiento como darlo y que el usuario haya sido informado de este derecho antes de dar su autorización[RGPD-art-7 §3].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 15.5 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica la base jurídica concreta (consentimiento, interés público, etc.) ni las condiciones de seguridad y medidas técnicas obligatorias para que una aplicación pueda almacenar estos datos. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 35.4 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle en el momento de la recogida toda la información necesaria para garantizar un tratamiento leal y transparente[RGPD-art-13 §1][RGPD-cons-60 §1].
> 
> Debes informar sobre la identidad y los datos de contacto del responsable del tratamiento y, si existe, del representante[RGPD-art-13 §2], así como los datos de contacto del delegado de protección de datos si este ha sido designado[RGPD-art-13 §3]. Es obligatorio indicar los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4]. Si el tratamiento se basa en intereses legítimos, debes especificar cuáles son[RGPD-art-13 §5]. También debes informar sobre los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6] y, en su caso, sobre la intención de transferir datos a terceros países u organizaciones internacionales, detallando las garantías aplicables[RGPD-art-13 §7].
> 
> Además, debes comunicar el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. El cliente debe conocer su derecho a acceder, rectificar, suprimir, limitar el tratamiento u oponerse a él, así como el derecho a la portabilidad[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11]. También debes indicar el derecho a presentar una reclamación ante una autoridad de control[RGPD-art-13 §12]. Si la comunicación de datos es un requisito legal o contractual, debes informar si el cliente está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-art-13 §13]. Finalmente, si existen decisiones automatizadas o elaboración de perfiles, debes informar sobre la lógica aplicada y las consecuencias previstas[RGPD-art-13 §14].
> 
> Si planeas usar los datos para un fin distinto al que se recogieron originalmente, debes informar sobre ese nuevo fin y cualquier información adicional pertinente antes de realizar dicho tratamiento[RGPD-art-13 §15].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 35.6 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de información o actuación sobre tus derechos[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede alargarse otros dos meses si la solicitud es compleja o si hay un gran número de ellas, pero la empresa debe avisarte de esta demora en el plazo de un mes desde que recibió tu petición, explicando los motivos[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, indicando las razones por las que no actúa y cómo puedes presentar una reclamación o acudir a la vía judicial[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 39.7 s

> Tienes derecho a solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron originalmente[RGPD-art-17 §2]. También puedes pedir que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Además, tienes derecho a que se supriman los datos cuando se cumpla una obligación legal de la Unión o de los Estados miembros[RGPD-art-17 §6] o cuando se hayan obtenido en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7].
> 
> Sin embargo, existen excepciones. No puedes exigir la supresión si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para una misión de interés público, por razones de salud pública, para fines de archivo o investigación científica, o para la defensa de reclamaciones[RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el caso específico de redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1] y también aquellos que terceros hayan publicado sobre ti si son inadecuados, inexactos, no pertinentes, excesivos o han quedado desactualizados por el paso del tiempo[LOPDGDD-art-94 §2]. Si tus derechos prevalecen sobre el mantenimiento de esos datos, también puedes solicitar su supresión[LOPDGDD-art-94 §3].
> 
> Si los datos fueron facilitados durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir con los criterios de inexactitud o exceso de los demás apartados[LOPDGDD-art-94 §5]. No obstante, se exceptúan de la supresión de datos facilitados por terceros aquellos que se hayan compartido en el ejercicio de actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Si los datos ya han sido hechos públicos, el responsable debe tomar medidas razonables, según la tecnología disponible, para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces o copias[RGPD-art-17 §8][RGPD-cons-66 §1].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 22.7 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Sin embargo, este derecho no es absoluto y solo se aplica en ciertas condiciones. Para que puedas solicitar la portabilidad, el tratamiento de tus datos debe estar basado en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1]. También es necesario que el tratamiento se realice por medios automatizados[RGPD-art-20 §3].
> 
> Es importante que sepas que este derecho no se aplica si el tratamiento de tus datos es necesario para cumplir una misión de interés público, para el ejercicio de poderes públicos o para cumplir una obligación legal[RGPD-art-20 §5][RGPD-cons-68 §1]. Además, el ejercicio de este derecho no puede afectar negativamente a los derechos y libertades de otras personas[RGPD-art-20 §6].
> 
> Por último, el derecho a la portabilidad no sustituye ni afecta a tu derecho a que tus datos sean suprimidos[RGPD-art-20 §5].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: yes · cited: yes · 33.0 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta decisión produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1]. Esto incluye situaciones donde no intervenga ninguna persona en el proceso de contratación[RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento, o si la decisión está autorizada por el Derecho de la Unión o de los Estados miembros[RGPD-art-22 §3][RGPD-art-22 §4]. También puede permitirse si has dado tu consentimiento explícito[RGPD-art-22 §5].
> 
> En los casos en que se permitan estas decisiones (por contrato o consentimiento), el responsable debe garantizar que puedas obtener intervención humana, expresar tu punto de vista, recibir una explicación de la decisión y poder impugnarla[RGPD-art-22 §6]. Además, el responsable debe usar procedimientos matemáticos o estadísticos adecuados, aplicar medidas para corregir errores y evitar efectos discriminatorios por motivos como la raza, la religión o la orientación sexual[RGPD-cons-71 §2].
> 
> En el ámbito específico de los sistemas de información crediticia, la ley española permite la inclusión de datos sobre el incumplimiento de obligaciones financieras bajo ciertas condiciones, como que los datos sean deudas ciertas y vencidas, y que el acreedor te haya informado de esta posibilidad[LOPDGDD-art-20 §1][LOPDGDD-art-20 §3][LOPDGDD-art-20 §4]. No obstante, esta protección no se aplica si la entidad utiliza información adicional para realizar un perfilado del deudor mediante técnicas de calificación crediticia[LOPDGDD-art-20 §12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 18.9 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe adoptar medidas técnicas y organizativas para garantizar que se cumplan los principios de protección de datos desde el inicio[RGPD-cons-78 §1]. Esto implica que, al desarrollar, diseñar o seleccionar aplicaciones y servicios basados en datos personales, se debe fomentar que los productores tengan en cuenta el derecho a la protección de datos y aseguren que los responsables y encargados puedan cumplir sus obligaciones[RGPD-cons-78 §1].
> 
> Para lograrlo, el responsable debe aplicar medidas como la seudonimización y la minimización de datos, considerando el estado de la técnica, los costes, el contexto y los riesgos para los derechos de las personas[RGPD-art-25 §1]. Además, se debe garantizar que, por defecto, solo se traten los datos estrictamente necesarios para los fines específicos, controlando la cantidad de datos recogidos, su duración de conservación y quién puede acceder a ellos[RGPD-art-25 §2].
> 
> Estas medidas buscan que las personas tengan el control de sus propios datos[RGPD-cons-7 §1] y que se respeten sus libertades y derechos fundamentales[RGPD-cons-2 §1]. El diseño debe permitir, por ejemplo, reducir al máximo el tratamiento de datos, dar transparencia a las funciones y permitir que los interesados supervisen el tratamiento[RGPD-cons-78 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 32.9 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe estar por escrito o en formato electrónico y vincularlo legalmente respecto de usted[RGPD-art-28 §18][RGPD-art-28 §3].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas, incluyendo las transferencias a terceros países o internacionales, a menos que la ley le obligue a lo contrario[RGPD-art-28 §4].
> 
> El proveedor debe garantizar que las personas autorizadas para tratar los datos se comprometan a mantener la confidencialidad[RGPD-art-28 §5] y que tomará todas las medidas necesarias para garantizar la seguridad de los datos[RGPD-art-28 §6]. También debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8] y a ayudarle a cumplir con las obligaciones de seguridad y notificación de brechas[RGPD-art-28 §9].
> 
> Al finalizar los servicios, el proveedor debe devolverle o borrar todos los datos personales que usted indique, eliminando también sus copias, a menos que la ley exija su conservación[RGPD-art-28 §10]. Asimismo, debe poner a su disposición toda la información necesaria para demostrar que cumple con estas obligaciones y permitirle realizar auditorías o inspecciones[RGPD-art-28 §11].
> 
> Si el proveedor decide contratar a otro subencargado, debe cumplir con las mismas obligaciones de protección de datos que usted le impuso a él, y él seguirá siendo responsable ante usted por cualquier incumplimiento de ese subencargado[RGPD-art-28 §13]. El proveedor también debe informarle inmediatamente si cree que alguna de sus instrucciones infringe el Reglamento o las leyes de protección de datos[RGPD-art-28 §12].
> 
> Para facilitar la redacción, puede utilizar las cláusulas contractuales tipo aprobadas por la Comisión o por una autoridad de control[RGPD-art-28 §15][RGPD-art-28 §16][RGPD-art-28 §17].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 24.0 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1][LOPDGDD-art-31 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española añade que este registro puede organizarse en conjuntos estructurados de datos y que debes especificar las actividades según sus finalidades[LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, es obligatorio informarle de cualquier cambio, añadir o quitar información en dicho registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de registro no se aplica a empresas o asociaciones que tengan menos de 250 empleados, a menos que el tratamiento sea recurrente, incluya categorías especiales de datos, datos de condenas penales o suponga un riesgo para los derechos de las personas[RGPD-art-30 §5].
> 
> El registro debe estar disponible por escrito o en formato electrónico para la autoridad de control cuando esta lo solicite[RGPD-art-30 §14][RGPD-art-30 §15]. El objetivo de mantener estos registros es demostrar que cumples con la normativa y permitir que la autoridad supervise tus operaciones[RGPD-cons-82 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 30.2 s

> En caso de que se haya producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Si no es posible realizar la notificación dentro de las 72 horas, se debe indicar el motivo de la demora[RGPD-art-33 §1]. No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible para que la persona pueda tomar medidas de protección, describiendo la naturaleza de la violación y dando recomendaciones para mitigar efectos negativos[RGPD-cons-86 §1].
> 
> Para la notificación a la autoridad, se debe incluir la descripción de la naturaleza de la violación, las categorías y número aproximado de interesados y registros afectados, los datos de contacto del delegado de protección de datos, las posibles consecuencias y las medidas adoptadas para solucionar el problema[RGPD-art-33 §4][RGPD-art-33 §5][RGPD-art-33 §6][RGPD-art-33 §7]. Si la información no puede entregarse toda a la vez, se puede facilitar por fases sin demora[RGPD-art-33 §8].
> 
> El responsable del tratamiento tiene la obligación de documentar cualquier violación de la seguridad, incluyendo los hechos, efectos y medidas correctivas, para que la autoridad pueda verificar el cumplimiento de la normativa[RGPD-art-33 §9]. Asimismo, se debe verificar que se han aplicado las medidas tecnológicas y organizativas adecuadas para detectar la violación y comunicar la noticia rápidamente[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 22.9 s

> Sí, es obligatorio comunicar la violación de la seguridad a las personas afectadas cuando sea probable que esta suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, explicando qué ocurrió, cuáles son las posibles consecuencias y qué medidas se han tomado para solucionar el problema o mitigar los efectos negativos[RGPD-art-34 §2][RGPD-cons-86 §1]. Además, se debe incluir el contacto del delegado de protección de datos o de otro punto de contacto para obtener más información[RGPD-art-34 §2].
> 
> No será necesario avisar a los interesados en tres casos específicos: si se aplicaron medidas de seguridad adecuadas como el cifrado que hacen los datos ininteligibles[RGPD-art-34 §4], si se tomaron medidas posteriores que eliminan el riesgo para la persona[RGPD-art-34 §5], o si comunicar el incidente supusiera un esfuerzo desproporcionado, en cuyo caso se deberá optar por una comunicación pública o medida equivalente[RGPD-art-34 §6].
> 
> Es importante tener en cuenta que la autoridad de control puede exigir que se realice la comunicación si considera que existe un alto riesgo, incluso si el responsable del tratamiento no lo ha hecho voluntariamente[RGPD-art-34 §7]. Además, se debe verificar que la notificación se haga rápidamente considerando la gravedad de la violación y sus efectos adversos[RGPD-cons-87 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: yes · cited: yes · 26.1 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, suponga un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la gravedad y probabilidad del riesgo considerando el contexto y los fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir una descripción de las operaciones previstas, un análisis de su necesidad y proporcionalidad, y una valoración de los riesgos para los interesados[RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. Además, se deben identificar las medidas y garantías para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> En este proceso, el responsable debe solicitar el asesoramiento del delegado de protección de datos si este ha sido nombrado[RGPD-art-35 §2]. También se debe tener en cuenta el cumplimiento de los códigos de conducta aprobados[RGPD-art-35 §15] y, cuando sea posible, solicitar la opinión de los interesados o sus representantes[RGPD-art-35 §16].
> 
> Si la evaluación muestra que el tratamiento implica un alto riesgo que no puede mitigarse con la tecnología disponible o con costes razonables, es obligatorio consultar a la autoridad de control antes de empezar[RGPD-cons-84 §1][RGPD-cons-94 §1].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 37.3 s

> Las empresas y entidades que están obligadas a designar un delegado de protección de datos son aquellas que cumplen con los supuestos previstos en el artículo 37.1 del Reglamento (UE) 2016/679[LOPDGDD-art-34 §1][RGPD-art-37 §1]. Estos supuestos incluyen cuando el tratamiento lo realiza una autoridad u organismo público (excepto los tribunales en funciones judiciales), o cuando las actividades principales impliquen una observación habitual y sistemática de interesados a gran escala, o el tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §2][RGPD-art-37 §3][RGPD-art-37 §4].
> 
> Además, la ley española establece que la designación es obligatoria en todos los casos en que se trate de las siguientes entidades: colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], centros docentes y universidades públicas y privadas[LOPDGDD-art-34 §3], entidades que exploten redes y presten servicios de comunicaciones electrónicas que traten datos a gran escala[LOPDGDD-art-34 §4], prestadores de servicios de la sociedad de la información que elaboren perfiles de usuarios a gran escala[LOPDGDD-art-34 §5], entidades de crédito[LOPDGDD-art-34 §6], establecimientos financieros de crédito[LOPDGDD-art-34 §7], entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], empresas de servicios de inversión[LOPDGDD-art-34 §9], distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], entidades responsables de ficheros comunes de solvencia o prevención de fraude[LOPDGDD-art-34 §11], entidades de publicidad y prospección comercial que realicen perfiles o tratamientos basados en preferencias[LOPDGDD-art-34 §12], centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], operadores de juegos por canales electrónicos[LOPDGDD-art-34 §16], empresas de seguridad privada[LOPDGDD-art-34 §17] y federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 6.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 46.0 s

> La cuantía de las multas depende de la gravedad de la infracción cometida. El Reglamento General de Protección de Datos establece que las infracciones de los principios básicos, los derechos de los interesados y las transferencias internacionales de datos pueden alcanzar multas de hasta 20.000.000 de euros o, en el caso de empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §19].
> 
> Por otro lado, el incumplimiento de otras obligaciones, como las relativas a los artículos 8, 11, 25 a 39, 42 y 43, puede acarrear multas de hasta 10.000.000 de euros o, para empresas, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, optándose por la cifra más alta[RGPD-art-83 §14].
> 
> Para determinar la cantidad exacta en cada caso, la autoridad de control debe evaluar factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para reparar el daño, el grado de cooperación con la autoridad y las categorías de datos afectados[RGPD-art-83 §2][RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> Además, la legislación española (LOPDGDD) especifica que las infracciones muy graves, como el tratamiento de datos sin base legal, la vulneración de los principios de protección o la obstrucción de las funciones de la autoridad de protección de datos, se consideran infracciones graves que prescriben a los tres años[LOPDGDD-art-72 §1][LOPDGDD-art-72 §2] hasta[LOPDGDD-art-72 §19]. Estas infracciones se sancionarán siguiendo los criterios de graduación del Reglamento[LOPDGDD-art-76 §1].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 24.7 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que resulten de una infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, un encargado del tratamiento solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó el daño, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno será considerado responsable de todos los daños para asegurar que tú recibas una indemnización efectiva.[RGPD-art-82 §4]
> 
> En el caso de que varios responsables sean responsables del daño, si uno de ellos paga la indemnización total, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para ejercer este derecho a indemnización, deberás presentar las acciones judiciales ante los tribunales competentes según la ley del Estado miembro correspondiente.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 19.1 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos personales en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la del Reglamento General de Protección de Datos (RGPD), que establece una edad de 16 años como estándar, aunque permite a los Estados miembros fijar una edad inferior siempre que no sea menor de 13 años[RGPD-art-8 §1][RGPD-art-8 §2].
> 
> Por lo tanto, mientras el RGPD permite que los países elijan la edad, la ley española concreta que el límite es de 14 años[LOPDGDD-art-7 §1]. Si el menor tiene menos de 14 años, el tratamiento de sus datos solo será legal si el consentimiento es otorgado por el titular de la patria potestad o tutela[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 20.6 s

> Tu empleador puede acceder a los contenidos de los medios digitales que te proporciona para el trabajo, pero solo con el fin de controlar el cumplimiento de tus obligaciones laborales o estatutarias y para garantizar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Sin embargo, tienes derecho a la protección de tu intimidad en el uso de esos dispositivos[LOPDGDD-art-87 §1]. Por ello, la empresa debe establecer criterios de uso que respeten los estándares mínimos de protección de tu intimidad, basándose en los usos sociales y en tus derechos legales, y en la elaboración de estas normas deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3]. Además, la empresa tiene la obligación de informarte sobre estos criterios de utilización[LOPDGDD-art-87 §5].
> 
> Si el dispositivo permite un uso privado, el acceso de tu jefe al contenido requerirá que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo determinar en qué períodos puedes usar el dispositivo para fines personales[LOPDGDD-art-87 §4].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: no · **“not enough”** · 10.5 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 29.4 s

> No, no pueden obligarte a contestar mensajes fuera de tu horario laboral porque tienes derecho a la desconexión digital. Este derecho garantiza que se respete tu tiempo de descanso, vacaciones y permisos, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá del tipo de relación laboral y se decidirá mediante la negociación colectiva o, si no existe, mediante un acuerdo entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2].
> 
> Para asegurar este derecho, el empleador debe crear una política interna dirigida a todos los trabajadores, incluidos los directivos. Esta política debe definir cómo se ejerce la desconexión y qué medidas de formación se darán para evitar la fatiga por el uso de herramientas tecnológicas[LOPDGDD-art-88 §3]. Además, este derecho debe respetarse especialmente cuando se trabaje a distancia o cuando se utilicen herramientas tecnológicas en el domicilio del empleado para fines laborales[LOPDGDD-art-88 §3].
> 
> Por su parte, la normativa permite que los Estados miembros establezcan normas más específicas para proteger los derechos de los trabajadores en el ámbito laboral, como la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben incluir medidas para proteger la dignidad humana y los derechos fundamentales de los trabajadores[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 31.6 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido y pedir su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida lo prohibió expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, los herederos solo podrían acceder a los datos que formen parte del caudal relicto o patrimonio[LOPDGDD-art-3 §2].
> 
> También pueden solicitar estos derechos las personas o instituciones que el fallecido haya designado específicamente para ello, siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3]. Si se trata de un menor fallecido, estas facultades pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5]. En el caso de personas con discapacidad, también pueden actuar quienes hayan sido designados para funciones de apoyo[LOPDGDD-art-3 §6].
> 
> En cuanto a los contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas legitimadas pueden solicitar el acceso y dar instrucciones sobre su uso, destino o supresión[LOPDGDD-art-96 §2]. Estas personas pueden decidir sobre el mantenimiento o la eliminación de los perfiles en redes sociales, a menos que el fallecido haya dejado instrucciones específicas sobre esta cuestión[LOPDGDD-art-96 §7]. Si el responsable del servicio recibe la solicitud de eliminación del perfil, debe proceder a su supresión sin demora[LOPDGDD-art-96 §8].
> 
> La ley española adapta y especifica estas normas para el ámbito de los fallecidos, estableciendo que el acceso a contenidos se regirá por estas reglas y que el albacea testamentario o el designado por el fallecido también tienen derecho a solicitar el acceso para cumplir con sus instrucciones[LOPDGDD-art-96 §1][LOPDGDD-art-96 §4]. Además, la ley española aclara que estas normas se aplicarán de acuerdo con el derecho civil, foral o especial de cada comunidad autónoma[LOPDGDD-art-96 §10].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 22.0 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este imponga[LOPDGDD-art-90 §1].
> 
> Para que esto sea válido, la empresa tiene la obligación de informarte de forma previa, clara y sin ambigüedades sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].
> 
> Los apartados proporcionados no especifican si el seguimiento de una furgoneta de empresa está permitido por el simple hecho de ser un vehículo de trabajo, pero sí establecen que el tratamiento de estos datos debe ajustarse a las funciones de control previstas en el Estatuto de los Trabajadores y la legislación de función pública[LOPDGDD-art-90 §1].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 35.9 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para acreditar la comisión de actos que atenten contra la integridad de personas, bienes o instalaciones, podrán guardarse por más tiempo[LOPDGDD-art-22 §4]. En ese caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que existen[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 28.9 s

> Para dejar de recibir publicidad de empresas con las que no tienes relación, puedes ejercer tu derecho de oposición al tratamiento de tus datos para fines de mercadotecnia directa[RGPD-art-21 §2][RGPD-cons-70 §1]. Este derecho te permite oponerte en cualquier momento y sin coste alguno[RGPD-cons-70 §1], y una vez que lo hagas, la empresa debe dejar de tratar tus datos para esos fines[RGPD-art-21 §3].
> 
> La ley española facilita este proceso mediante los sistemas de exclusión publicitaria[LOPDGDD-art-23 §1]. Estos son sistemas de información, generales o sectoriales, que contienen los datos mínimos necesarios para identificar a las personas que han manifestado su negativa a recibir comunicaciones comerciales[LOPDGDD-art-23 §2].
> 
> Si una empresa te contacta, esta tiene la obligación de consultar previamente estos sistemas de exclusión antes de realizar cualquier comunicación de mercadotecnia[LOPDGDD-art-23 §6]. No es necesario que consulten la lista si tú ya les has dado tu consentimiento previo para recibir su publicidad[LOPDGDD-art-23 §7].
> 
> Si ya has manifestado tu deseo de no recibir publicidad a una empresa, esta debe informarte sobre la existencia de estos sistemas de exclusión y cómo puedes incorporarte a ellos[LOPDGDD-art-23 §5]. La autoridad de control publica una relación de estos sistemas en su sede electrónica para que puedas consultarlos[LOPDGDD-art-23 §4].
> 
> Además, el RGPD exige que el derecho de oposición se te comunique explícitamente y se presente de forma clara al margen de cualquier otra información en el momento de la primera comunicación contigo[RGPD-art-21 §4][RGPD-cons-70 §1].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 22.9 s

> Los tratamientos de datos personales que sean necesarios para garantizar la protección de las personas que informen sobre infracciones normativas son lícitos[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo establecido en el Reglamento (UE) 2016/679 (RGPD), en la propia ley española (LOPDGDD) y en la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 59.6 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, la normativa establece que aquellas por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 23.5 s

> Sí, tienes derecho a solicitar que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. También puedes pedir la eliminación si las circunstancias personales que alegues demuestren que tus derechos prevalecen sobre el mantenimiento de esos enlaces por parte del servicio de búsqueda[LOPDGDD-art-93 §2].
> 
> Este derecho se aplica incluso si la información publicada en el sitio web original es legalmente válida y no ha sido borrada de esa página[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho al olvido si la retención de tus datos infringe la normativa, especialmente si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede seguir siendo legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de investigación y archivo[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 18.8 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se deben destruir los datos si existe una obligación legal de conservarlos; en ese caso, deben devolverse al responsable para que este garantice su conservación mientras dure dicha obligación[LOPDGDD-art-33 §5].
> 
> Por otro lado, el encargado del tratamiento tiene la posibilidad de conservar los datos, siempre que estén debidamente bloqueados, mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
