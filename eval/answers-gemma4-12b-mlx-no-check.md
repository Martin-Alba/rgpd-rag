# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check off · no agent. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 32 / 0 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 301 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 0% |
| · answered without it (may mislead) | 4 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 16.8 s / 34.3 s |
| Context check, median | — |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 20.9 s

> Un dato personal es cualquier información sobre una persona física que pueda ser identificada o identificada de forma directa o indirecta[RGPD-art-4 §2]. Para saber si una persona es identificable, se deben tener en cuenta todos los medios que razonablemente pueda usar el responsable del tratamiento o cualquier otra persona para identificarla, considerando factores objetivos como el coste y el tiempo necesarios, así como la tecnología disponible y sus avances[RGPD-cons-26 §1].
> 
> Se consideran datos personales los datos seudonimizados, ya que estos pueden atribuirse a una persona física mediante el uso de información adicional[RGPD-cons-26 §1]. Por el contrario, la información anónima, que no guarda relación con una persona identificada o identificable, no está sujeta a los principios de protección de datos[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 14.2 s

> Cualquier empresa que trate datos personales debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas físicas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1]. Además, los datos deben recogerse con fines específicos, explícitos y legítimos, y no pueden usarse después para fines incompatibles con los originales[RGPD-art-5 §3].
> 
> La empresa debe aplicar el principio de minimización de datos, asegurándose de que la información sea adecuada, pertinente y estrictamente necesaria para los fines previstos[RGPD-art-5 §4]. También debe garantizar la exactitud de los datos, adoptando medidas para que los datos inexactos se rectifiquen o supriman sin demora[RGPD-art-5 §5].
> 
> En cuanto a la conservación, los datos solo pueden mantenerse durante el tiempo necesario para cumplir con los fines del tratamiento[RGPD-art-5 §6]. Para asegurar esto, la empresa debe establecer plazos de supresión o revisiones periódicas, y solo tratar los datos si no es posible lograr el objetivo por otros medios[RGPD-cons-39 §1].
> 
> Finalmente, la empresa debe garantizar la integridad y confidencialidad de los datos mediante medidas técnicas y organizativas que protejan contra el acceso no autorizado, la pérdida o el daño accidental[RGPD-art-5 §7]. La empresa es responsable de cumplir con todos estos principios y debe ser capaz de demostrarlo[RGPD-art-5 §8].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · 15.4 s

> El tratamiento de datos personales puede ser legal sin consentimiento cuando sea necesario para proteger un interés vital para la vida del interesado o de otra persona física, siempre que no se pueda basar en otra base jurídica[RGPD-cons-46 §1]. Esto incluye situaciones de emergencia humanitaria, como el control de epidemias o catástrofes naturales[RGPD-cons-46 §1].
> 
> También es legal tratar datos cuando el tratamiento sea necesario para el cumplimiento de una misión realizada en interés público, en el ejercicio de poderes públicos conferidos al responsable o por motivos de intereses legítimos del responsable o de un tercero[RGPD-cons-69 §1]. En estos casos, el responsable debe demostrar que sus intereses legítimos imperiosos prevalecen sobre los derechos y libertades del interesado, aunque este último mantiene el derecho a oponerse[RGPD-cons-69 §1].
> 
> El tratamiento ulterior de datos es legal sin una base jurídica distinta si es compatible con los fines de la recogida inicial[RGPD-cons-50 §1]. Para determinar esta compatibilidad, se deben considerar factores como la relación entre los fines, el contexto de recogida, las expectativas del interesado, la naturaleza de los datos y las garantías existentes[RGPD-cons-50 §1]. Además, el tratamiento ulterior es independiente de la compatibilidad de los fines si el tratamiento original se basó en el consentimiento o en una medida necesaria y proporcionada para salvaguardar objetivos de interés público general[RGPD-cons-50 §2].
> 
> Finalmente, se permite el tratamiento de categorías especiales de datos (datos sensibles) sin consentimiento cuando lo establezca el Derecho de la Unión o de los Estados miembros y se den garantías adecuadas para proteger los derechos fundamentales[RGPD-cons-52 §1]. Esto incluye fines de salud pública, seguridad social, prevención de enfermedades, investigación científica, fines estadísticos o para la defensa de reclamaciones judiciales o administrativas[RGPD-cons-52 §1].
> 
> Los apartados proporcionados no mencionan explícitamente otras bases legales generales del RGPD (como el cumplimiento de una obligación legal o la ejecución de un contrato) que permitan el tratamiento sin consentimiento, por lo que falta información sobre esos supuestos específicos.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 11.5 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. Es importante que el proceso para retirar el consentimiento sea tan sencillo como el que se utilizó para darlo[RGPD-art-7 §3].
> 
> Sin embargo, el hecho de que el usuario se eche atrás no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, antes de que el usuario dé su consentimiento inicial, debe ser informado de que tiene este derecho a retirarlo[RGPD-art-7 §3].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · 24.8 s

> Sí, una aplicación puede guardar datos de salud de sus usuarios, pero debe hacerlo bajo condiciones muy estrictas. El Reglamento General de Protección de Datos (RGPD) define los datos de salud como categorías especiales que requieren una protección reforzada[RGPD-cons-53 §1]. Estos datos incluyen cualquier información sobre el estado físico o mental pasado, presente o futuro, así como datos genéticos, muestras biológicas y cualquier dato que identifique unívocamente a una persona en el ámbito sanitario[RGPD-cons-35 §1].
> 
> El tratamiento de estos datos solo está permitido cuando sea necesario para lograr fines que beneficien a las personas y a la sociedad, como la gestión de servicios sanitarios, la investigación científica o la salud pública[RGPD-cons-53 §1]. Por ejemplo, se permite su uso para la prevención de enfermedades transmisibles, la gestión de servicios de asistencia sanitaria o para fines de investigación histórica y estadística[RGPD-cons-52 §1].
> 
> Sin embargo, el RGPD y la LOPDGDD establecen que estos tratamientos deben estar sujetos a medidas específicas para proteger los derechos de los usuarios[RGPD-cons-54 §1]. En el caso de la investigación en salud, la ley española permite que los usuarios den su consentimiento para fines específicos[LOPDGDD-da-17 §13] o que se utilicen datos seudonimizados, siempre que se garantice una separación técnica entre el equipo investigador y quienes gestionen la identificación de los datos[LOPDGDD-da-17 §19].
> 
> Además, la aplicación debe garantizar que los usuarios puedan acceder a sus datos con facilidad y conocer para qué fines se usan, quiénes son los destinatarios y qué lógica sigue el tratamiento de sus datos[RGPD-cons-63 §1]. Si la aplicación trata una gran cantidad de información, debe permitir que el usuario especifique qué datos desea consultar[RGPD-cons-63 §1].
> 
> La ley española concreta que los tratamientos de datos de salud están amparados por el RGPD cuando se ajusten a leyes específicas como la Ley General de Sanidad o la Ley de Prevención de Riesgos Laborales[LOPDGDD-da-17 §1]. Además, para investigaciones en salud, la LOPDGDD exige que se realicen evaluaciones de impacto para identificar riesgos de reidentificación y que se cumplan normas de calidad y buenas prácticas clínicas[LOPDGDD-da-17 §30][LOPDGDD-da-17 §31].

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 21.6 s

> Cuando obtienes datos personales directamente de un cliente, debes proporcionarle en el momento de la recogida toda la información necesaria para que el tratamiento sea transparente y leal[RGPD-art-13 §1][RGPD-cons-60 §1].
> 
> Debes informar sobre la identidad y datos de contacto del responsable y, si existe, del delegado de protección de datos[RGPD-art-13 §2][RGPD-art-13 §3]. También es obligatorio indicar los fines del tratamiento, la base jurídica que lo sustenta y, si se basa en intereses legítimos, cuáles son esos intereses[RGPD-art-13 §4][RGPD-art-13 §5]. Además, debes comunicar quiénes son los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6] y, si los datos se envían a un tercer país u organización internacional, informar sobre la intención de hacerlo y las garantías aplicadas[RGPD-art-13 §7].
> 
> Es necesario detallar el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. También debes informar sobre los derechos del cliente, como el de acceso, rectificación, supresión, limitación, oposición y portabilidad[RGPD-art-13 §10], así como el derecho a retirar el consentimiento en cualquier momento si este es la base legal[RGPD-art-13 §11] y el derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la comunicación de los datos es obligatoria por ley o por un contrato, debes informar al cliente de que está obligado a facilitarlos y de las consecuencias de no hacerlo[RGPD-art-13 §13]. Asimismo, debes avisar si existen decisiones automatizadas o perfiles, explicando la lógica aplicada y las consecuencias para el interesado[RGPD-art-13 §14].
> 
> Si el tratamiento se basa en el consentimiento, este debe ser un acto afirmativo claro, libre, específico e informado; por lo tanto, el silencio o las casillas ya marcadas no valen como consentimiento[RGPD-cons-32 §1]. Finalmente, si planeas usar los datos para un fin distinto al original, debes informar sobre ese nuevo objetivo antes de empezar a tratar los datos para ese fin[RGPD-art-13 §15].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 19.3 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de información sobre el tratamiento de tus datos[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede alargarse otros dos meses si la solicitud es compleja o si hay muchas solicitudes pendientes, pero la empresa debe avisarte de esta demora en el plazo de un mes desde que recibió tu petición, explicando los motivos de la demora[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el plazo de un mes, indicando las razones por las que no actúa y la posibilidad de presentar una reclamación ante una autoridad de control o acudir a la vía judicial[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 23.5 s

> Puedes solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que fueron recogidos o tratados originalmente[RGPD-art-17 §2]. También tienes derecho a que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5].
> 
> Además, tienes derecho a solicitar la supresión de los datos que tú mismo hayas facilitado para su publicación en redes sociales o servicios de la sociedad de la información[LOPDGDD-art-94 §1]. En el caso de datos que terceros hayan publicado sobre ti, puedes exigir su borrado si estos son inadecuados, inexactos, no pertinentes, excesivos o si han perdido vigencia por el paso del tiempo[LOPDGDD-art-94 §2]. Si tus derechos personales prevalecen sobre el mantenimiento de esos datos, también puedes solicitar su supresión[LOPDGDD-art-94 §3].
> 
> Si los datos fueron facilitados durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir con los criterios de adecuación o relevancia mencionados anteriormente[LOPDGDD-art-94 §5].
> 
> Sin embargo, existen excepciones. No puedes exigir el borrado si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación, o para la defensa de reclamaciones[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> La normativa española aclara que el derecho a que se eliminen enlaces de buscadores por tu nombre persiste incluso si la información en la web original sigue siendo legalmente válida[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impide que se te permita acceder a la información si se usan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 14.4 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Sin embargo, este derecho no es absoluto y solo se aplica en ciertas condiciones. Para que puedas solicitar la portabilidad, el tratamiento de tus datos debe estar basado en tu consentimiento o en la ejecución de un contrato[RGPD-art-20 §2][RGPD-cons-68 §1]. También es necesario que el tratamiento de esos datos se realice por medios automatizados[RGPD-art-20 §3][RGPD-cons-68 §1].
> 
> Es importante que sepas que este derecho no se aplica si los datos se tratan para cumplir una misión en interés público, para el ejercicio de poderes públicos o para cumplir una obligación legal[RGPD-art-20 §5][RGPD-cons-68 §1]. Además, el ejercicio de este derecho no puede afectar negativamente a los derechos y libertades de otras personas[RGPD-art-20 §6][RGPD-cons-68 §1].
> 
> Por último, el hecho de que tengas derecho a la portabilidad no significa que puedas pedir que se borren tus datos si todavía son necesarios para cumplir con el contrato que tienes vigente[RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22, LOPDGDD-art-18 · in the search: yes · cited: yes · 19.4 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta decisión produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1]. Esto incluye situaciones donde no intervenga ninguna persona en el proceso de contratación[RGPD-cons-71 §1].
> 
> Sin embargo, esta prohibición no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento, o si la decisión está autorizada por el Derecho de la Unión o de los Estados miembros y establece medidas para proteger tus derechos[RGPD-art-22 §3][RGPD-art-22 §4]. También se permite si has dado tu consentimiento explícito[RGPD-art-22 §5].
> 
> En esos casos permitidos, el responsable debe garantizar que puedas obtener intervención humana, expresar tu punto de vista, recibir una explicación de la decisión y poder impugnarla[RGPD-art-22 §6]. Además, el tratamiento debe incluir garantías como la información específica para el interesado[RGPD-cons-71 §1].
> 
> Para garantizar un trato justo, el responsable debe usar procedimientos matemáticos o estadísticos adecuados, corregir errores en los datos y evitar efectos discriminatorios por motivos como la raza, la religión o la orientación sexual[RGPD-cons-71 §2].
> 
> En cuanto a los sistemas de información crediticia, la ley española permite la inclusión de datos sobre incumplimientos de deudas, pero esta presunción de legalidad no se aplica si la entidad utiliza información adicional para realizar un perfilado del deudor mediante técnicas de calificación crediticia[LOPDGDD-art-20 §12].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 11.8 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas para garantizar que el cumplimiento de la normativa esté integrado en el desarrollo de los productos, servicios y aplicaciones desde su creación[RGPD-cons-78 §1]. Esto implica que, al determinar los medios de tratamiento, se deben aplicar medidas como la seudonimización y la minimización de datos para proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Esta protección debe garantizar que, por defecto, solo se traten los datos que sean estrictamente necesarios para los fines específicos del tratamiento[RGPD-art-25 §2]. Para lograrlo, se deben tomar medidas que controlen la cantidad de datos recogidos, el tiempo que se conservan y quién puede acceder a ellos, asegurando que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Además, este enfoque busca que los productores de productos y servicios tengan en cuenta el derecho a la protección de datos durante el diseño, asegurando que tanto responsables como encargados puedan cumplir con sus obligaciones legales[RGPD-cons-78 §1]. El objetivo final es que las personas físicas mantengan el control sobre sus propios datos personales y se respeten sus libertades y derechos fundamentales[RGPD-cons-7 §1][RGPD-cons-2 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 21.2 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe estar por escrito o en formato electrónico y vincularlo legalmente respecto de usted[RGPD-art-28 §18][RGPD-art-28 §3].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas[RGPD-art-28 §4], garantizar que el personal autorizado cumpla con obligaciones de confidencialidad[RGPD-art-28 §5] y tomar todas las medidas necesarias de seguridad[RGPD-art-28 §6].
> 
> El proveedor también debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8], ayudarle a cumplir con las obligaciones de seguridad y notificación de brechas[RGPD-art-28 §9] y, al finalizar el servicio, devolver o suprimir los datos según su elección[RGPD-art-28 §10]. Asimismo, debe poner a su disposición la información necesaria para demostrar el cumplimiento de estas obligaciones y permitir auditorías o inspecciones[RGPD-art-28 §11].
> 
> Si este proveedor decide contratar a otro subencargado, el contrato debe imponerle a este último las mismas obligaciones de protección de datos que usted le impuso al primer proveedor[RGPD-art-28 §13]. El proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese subencargado[RGPD-art-28 §13].
> 
> Para garantizar que el proveedor es fiable, usted debe elegir a uno que ofrezca garantías suficientes para aplicar medidas técnicas y organizativas adecuadas[RGPD-art-28 §1]. Como prueba de estas garantías, puede utilizarse la adhesión del proveedor a un código de conducta o a un mecanismo de certificación[RGPD-art-28 §14]. El contrato puede basarse, total o parcialmente, en las cláusulas tipo aprobadas por la Comisión o por una autoridad de control[RGPD-art-28 §15][RGPD-art-28 §16][RGPD-art-28 §17].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 15.1 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española refuerza esta obligación indicando que el registro debe especificar las actividades de tratamiento según sus finalidades y otras circunstancias que marca el Reglamento[LOPDGDD-art-31 §1][LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, debes informarle de cualquier cambio, añadidura o supresión que hagas en ese registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de llevar el registro no se aplica a empresas o asociaciones que tengan menos de 250 empleados, a menos que el tratamiento sea habitual, incluya categorías especiales de datos, datos de condenas penales o suponga un riesgo para los derechos de las personas[RGPD-art-30 §5].
> 
> El registro debe estar disponible por escrito o en formato electrónico y debes ponerlo a disposición de la autoridad de control cuando te lo solicite[RGPD-art-30 §14][RGPD-art-30 §15]. El objetivo de mantener estos registros es demostrar que cumples con la normativa y permitir que la autoridad de control supervise tus operaciones[RGPD-cons-82 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 19.3 s

> En caso de que se haya producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Si no es posible realizar la notificación dentro de las 72 horas, se debe indicar el motivo de la demora[RGPD-art-33 §1]. No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esto debe hacerse para que la persona pueda tomar las precauciones necesarias, describiendo la naturaleza de la violación y dando recomendaciones para mitigar los efectos negativos[RGPD-cons-86 §1].
> 
> Para la notificación a la autoridad, se debe incluir la descripción de la naturaleza de la violación, las categorías y número de interesados y registros afectados, los datos de contacto del delegado de protección de datos, las posibles consecuencias y las medidas adoptadas para solucionar el problema[RGPD-art-33 §4][RGPD-art-33 §5][RGPD-art-33 §6][RGPD-art-33 §7]. Si la información no puede entregarse toda a la vez, se puede facilitar por fases sin demora[RGPD-art-33 §8].
> 
> El responsable también debe documentar cualquier violación de la seguridad, incluyendo los hechos, efectos y medidas correctivas, para que la autoridad pueda verificar el cumplimiento de la normativa[RGPD-art-33 §9]. Asimismo, se debe verificar que se han aplicado las protecciones tecnológicas y medidas organizativas adecuadas para detectar la violación e informar rápidamente[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 14.9 s

> Sí, es obligatorio avisar a las personas afectadas cuando es probable que la violación de la seguridad de los datos personales suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe hacerse sin dilación indebida[RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, explicando qué ocurrió, cuáles son las posibles consecuencias y qué medidas se han tomado para solucionar el problema o mitigar los efectos negativos[RGPD-art-34 §2]. También debe incluir el nombre y los datos de contacto del delegado de protección de datos o de otro punto de contacto para obtener más información[RGPD-art-34 §2].
> 
> No será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de seguridad adecuadas como el cifrado que hacen que los datos sean ininteligibles para terceros[RGPD-art-34 §4], si se tomaron medidas posteriores que garantizan que el riesgo ya no se vaya a producir[RGPD-art-34 §5], o si el aviso supusiera un esfuerzo desproporcionado, en cuyo caso se deberá optar por una comunicación pública o medida similar[RGPD-art-34 §6].
> 
> Además, el responsable del tratamiento debe permitir que la persona afectada tome las precauciones necesarias[RGPD-cons-86 §1]. La comunicación debe realizarse en estrecha cooperación con la autoridad de control, siguiendo sus orientaciones[RGPD-cons-86 §1]. La rapidez del aviso puede depender de la necesidad de frenar daños inmediatos, mientras que en otros casos puede justificarse que tarde más si es necesario aplicar medidas para evitar que la violación continúe[RGPD-cons-86 §1].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35, LOPDGDD-art-28 · in the search: yes · cited: yes · 16.7 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, suponga un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la gravedad y probabilidad del riesgo considerando la naturaleza, ámbito, contexto y fines del tratamiento[RGPD-cons-90 §1]. La evaluación debe incluir una descripción de las operaciones previstas, un análisis de su necesidad y proporcionalidad, y una valoración de los riesgos para los interesados[RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. También es necesario identificar las medidas, garantías y mecanismos de seguridad para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> Además, el responsable debe evaluar los riesgos inherentes para garantizar la seguridad y evitar infracciones, teniendo en cuenta el estado de la técnica y el coste de aplicación[RGPD-cons-83 §1]. En este análisis de seguridad, se deben considerar riesgos como la destrucción, pérdida o alteración de datos, así como el acceso no autorizado[RGPD-cons-83 §1]. El responsable debe solicitar el asesoramiento del delegado de protección de datos si este ha sido nombrado[RGPD-art-35 §2] y, en algunos casos, puede solicitar la opinión de los interesados[RGPD-art-35 §16].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 24.9 s

> Las empresas y organizaciones están obligadas a designar un delegado de protección de datos (DPO) cuando el tratamiento de datos lo realice una autoridad u organismo público, salvo los tribunales en ejercicio de su función judicial[RGPD-art-37 §2]. También es obligatorio cuando las actividades principales del responsable o encargado consistan en operaciones que, por su naturaleza, alcance o fines, requieran una observación habitual y sistemática de interesados a gran escala[RGPD-art-37 §3], o cuando se trate del tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §4].
> 
> La normativa española amplía esta obligación a entidades específicas[LOPDGDD-art-34 §1]. Entre ellas se incluyen los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes y universidades públicas y privadas[LOPDGDD-art-34 §3], y las entidades que exploten redes o presten servicios de comunicaciones electrónicas que traten datos personales a gran escala de forma habitual y sistemática[LOPDGDD-art-34 §4].
> 
> También están obligadas las entidades que elaboren perfiles de usuarios a gran escala en servicios de la sociedad de la información[LOPDGDD-art-34 §5], las entidades de crédito reguladas por la Ley 10/2014[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], y las empresas de servicios de inversión reguladas por la legislación del Mercado de Valores[LOPDGDD-art-34 §9].
> 
> La obligación se extiende a los distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], a las entidades responsables de ficheros comunes para la evaluación de solvencia patrimonial y crédito, o de gestión y prevención del fraude[LOPDGDD-art-34 §11]. También deben designarlo las entidades que realicen actividades de publicidad y prospección comercial que impliquen la elaboración de perfiles o se basen en las preferencias de los interesados[LOPDGDD-art-34 §12], los centros sanitarios obligados a mantener historias clínicas[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos mediante canales electrónicos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas que traten datos de menores de edad[LOPDGDD-art-34 §18].

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · 12.2 s

> Para transferir datos personales a un país fuera de la Unión Europea, como Estados Unidos, debes cumplir con las condiciones establecidas en el Reglamento para asegurar que el nivel de protección de las personas no se vea mermado[RGPD-cons-101 §1].
> 
> Si no existe una decisión oficial que confirme que el país tiene un nivel de protección adecuado, es obligatorio que tú, como responsable del tratamiento, implementes garantías adecuadas para proteger a los interesados[RGPD-cons-108 §1]. Estas garantías pueden incluir el uso de normas corporativas vinculantes, cláusulas tipo aprobadas por la Comisión o autoridades de control, o cláusulas contractuales específicas[RGPD-cons-108 §1].
> 
> Estas medidas deben garantizar que los usuarios puedan ejercer sus derechos y obtener reparación judicial o administrativa, además de respetar los principios de protección de datos desde el diseño y por defecto[RGPD-cons-108 §1].
> 
> Si el envío de datos se realiza dentro de un grupo empresarial para fines administrativos internos, se reconoce un interés legítimo, pero esto no te exime de cumplir con los principios generales de protección de datos aplicables a las transferencias internacionales[RGPD-cons-48 §1].
> 
> Finalmente, si la transferencia se debe a una orden judicial o administrativa de un país tercero que no se basa en un tratado de asistencia judicial mutua, la transferencia solo será válida si se cumplen las condiciones del Reglamento, por ejemplo, si existe una razón importante de interés público reconocida por el Derecho de la Unión o de los Estados miembros[RGPD-cons-115 §1].

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 34.3 s

> Las multas administrativas se determinan en función de las circunstancias de cada caso individual[RGPD-art-83 §2]. Para decidir la cuantía, la autoridad de control debe tener en cuenta factores como la naturaleza, gravedad y duración de la infracción, la intencionalidad o negligencia, las medidas tomadas para paliar los daños, el grado de responsabilidad del responsable o encargado, las infracciones anteriores, el grado de cooperación con la autoridad, las categorías de datos afectados, la forma en que la autoridad tuvo conocimiento de la infracción, el cumplimiento de medidas previas, la adhesión a códigos de conducta o certificaciones, y cualquier otro factor agravante o atenuante como los beneficios financieros obtenidos[RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> Para las infracciones relacionadas con las obligaciones del responsable y del encargado (como los artículos 8, 11, 25 a 39, 42 y 43), las obligaciones de los organismos de certificación y las obligaciones de la autoridad de control, la multa puede ser de hasta 10.000.000 de euros o, si se trata de una empresa, hasta el 2 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §14][RGPD-art-83 §16][RGPD-art-83 §17][RGPD-art-83 §18].
> 
> Para infracciones sobre los principios básicos de tratamiento, los derechos de los interesados, las transferencias internacionales de datos, cualquier obligación del Derecho de los Estados miembros y el incumplimiento de resoluciones o limitaciones de la autoridad de control, las multas pueden alcanzar los 20.000.000 de euros o, para empresas, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, optándose por la mayor cuantía[RGPD-art-83 §19][RGPD-art-83 §20][RGPD-art-83 §21][RGPD-art-83 §22][RGPD-art-83 §23][RGPD-art-83 §24].
> 
> Asimismo, el incumplimiento de las resoluciones de la autoridad de control (artículo 58.2) se sancionará con multas de hasta 20.000.000 de euros o hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, según sea mayor[RGPD-art-83 §25].
> 
> La ley española (LOPDGDD) establece que estas sanciones se aplicarán siguiendo los criterios de graduación del Reglamento[LOPDGDD-art-76 §1]. Además, la normativa española añade que, para la determinación de la multa, también podrán tenerse en cuenta el carácter continuado de la infracción, la vinculación de la actividad del infractor con el tratamiento de datos, los beneficios obtenidos por la infracción, la posibilidad de que la conducta del afectado haya inducido a la infracción, la existencia de un proceso de fusión por absorción posterior que no pueda imputarse a la entidad absorbente, la afectación a los derechos de los menores, la falta de delegado de protección de datos (cuando no sea obligatorio) y el sometimiento voluntario a mecanismos de resolución alternativa de conflictos[LOPDGDD-art-76 §2][LOPDGDD-art-76 §3][LOPDGDD-art-76 §4][LOPDGDD-art-76 §5][LOPDGDD-art-76 §6][LOPDGDD-art-76 §7][LOPDGDD-art-76 §8][LOPDGDD-art-76 §9][LOPDGDD-art-76 §10].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 15.5 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales que hayan resultado de la infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento de tus datos será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, si la empresa actúa como encargada del tratamiento, solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó los daños, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno de ellos será considerado responsable de la totalidad de los daños para asegurar que tú recibas una indemnización efectiva.[RGPD-art-82 §4]
> 
> En el caso de que varios responsables sean responsables de los daños, si uno de ellos paga la indemnización total, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para reclamar esta indemnización, deberás presentar las acciones judiciales ante los tribunales competentes del Estado miembro que se indique en el artículo 79, apartado 2.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 11.4 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años de edad[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la regla general del Reglamento General de Protección de Datos (RGPD), que establece inicialmente los 16 años como la edad mínima para que un niño pueda dar su consentimiento por sí mismo[RGPD-art-8 §1]. Sin embargo, el RGPD permite que cada país establezca una edad inferior, siempre que no sea menor de 13 años[RGPD-art-8 §2].
> 
> Por lo tanto, en España se ha fijado la edad de 14 años para que el menor pueda autorizar el tratamiento de sus datos sin necesidad de la intervención de sus padres[LOPDGDD-art-7 §1]. Si el menor tiene menos de 14 años, el consentimiento debe ser dado o autorizado por el titular de la patria potestad o tutela[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 12.9 s

> Tu empleador puede acceder a los contenidos de los medios digitales que te proporciona para trabajar, pero solo con el objetivo de controlar el cumplimiento de tus obligaciones laborales o estatutarias y para asegurar que los dispositivos funcionen correctamente[LOPDGDD-art-87 §2].
> 
> Los trabajadores tienen derecho a la protección de su intimidad en el uso de estos dispositivos[LOPDGDD-art-87 §1]. Por ello, la empresa debe establecer criterios de uso que respeten los estándares mínimos de protección de tu intimidad, basándose en los usos sociales y los derechos legales, y en la elaboración de estas normas deben participar los representantes de los trabajadores[LOPDGDD-art-87 §3].
> 
> Si la empresa permite que uses el dispositivo para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo determinar en qué períodos puedes usar el dispositivo para fines personales[LOPDGDD-art-87 §4]. Además, tú debes ser informado de estos criterios de utilización[LOPDGDD-art-87 §5].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 17.5 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumplan ciertas condiciones. Los empleadores pueden tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el artículo 20.3 del Estatuto de los Trabajadores y en la legislación de función pública, siempre que estas funciones se realicen dentro de su marco legal y con sus límites inherentes[LOPDGDD-art-89 §1].
> 
> Para que esta vigilancia sea legal, el empleador debe informar previamente a los trabajadores y, si los hay, a sus representantes, de forma clara, expresa y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el tratamiento de imágenes debe tener como finalidad preservar la seguridad de las personas, bienes e instalaciones[LOPDGDD-art-22 §1].
> 
> Existen restricciones importantes: no se puede instalar ningún sistema de videovigilancia en lugares destinados al descanso o esparcimiento, como vestuarios, aseos o comedores[LOPDGDD-art-89 §3]. Asimismo, si se captan imágenes de la vía pública, estas deben ser imprescindibles para la finalidad de seguridad, salvo que sea necesario para garantizar la seguridad de bienes o infraestructuras estratégicas, y en ningún caso se puede captar el interior de un domicilio privado[LOPDGDD-art-22 §2][LOPDGDD-art-22 §3].
> 
> El tratamiento de datos por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la LOPDGDD[LOPDGDD-art-22 §12]. En el caso de que se capte la comisión flagrante de un acto ilícito, se considerará cumplido el deber de informar si existe el dispositivo de información previsto en la ley[LOPDGDD-art-89 §2].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 17.5 s

> No, no pueden obligarte a contestar mensajes del trabajo fuera de tu horario laboral. Los trabajadores y empleados públicos tienen derecho a la desconexión digital para asegurar que se respete su tiempo de descanso, permisos, vacaciones y su intimidad personal y familiar fuera del tiempo de trabajo legal o acordado[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá de la naturaleza de tu relación laboral y se buscará favorecer la conciliación entre la vida laboral y personal[LOPDGDD-art-88 §2]. Para garantizar esto, el empleador debe crear una política interna que defina cómo se aplica la desconexión y ofrecer formación sobre el uso razonable de las herramientas tecnológicas para evitar la fatiga informática[LOPDGDD-art-88 §3]. Esta protección se mantiene incluso si trabajas a distancia o si usas herramientas de trabajo en tu domicilio[LOPDGDD-art-88 §3].
> 
> En cuanto a la normativa aplicable, el RGPD permite que los Estados miembros establezcan normas específicas para proteger los derechos de los trabajadores en el ámbito laboral, como la gestión y organización del trabajo[RGPD-art-88 §1]. La LOPDGDD concreta esta posibilidad española al establecer específicamente el derecho a la desconexión digital y la protección de la intimidad en el uso de dispositivos digitales[LOPDGDD-art-88 §1][LOPDGDD-art-87 §1].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 17.5 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido y pedir su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida lo había prohibido expresamente o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, no podrán acceder a los datos, aunque los herederos mantienen su derecho a acceder a los datos de carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si su padre designó específicamente a personas o instituciones para esta tarea, estas también podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de personas con discapacidad, estas facultades también pueden ser ejercidas por quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades se incluyan en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Respecto a los contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas legitimadas pueden solicitar el acceso e impartir instrucciones sobre su uso, destino o supresión[LOPDGDD-art-96 §2]. También pueden decidir sobre el mantenimiento o la eliminación de los perfiles en redes sociales, a menos que el fallecido haya dejado instrucciones específicas sobre esta cuestión[LOPDGDD-art-96 §7]. Si se solicita la eliminación del perfil, el responsable del servicio debe proceder sin demora[LOPDGDD-art-96 §8].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 12.1 s

> Los empleadores pueden tratar los datos obtenidos mediante sistemas de geolocalización para realizar funciones de control de los trabajadores, siempre que estas funciones se realicen dentro de su marco legal y con los límites que este establezca[LOPDGDD-art-90 §1].
> 
> Para que esto sea posible, la empresa tiene la obligación de informarte de forma previa, clara e inequívoca sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben informarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].
> 
> Los apartados proporcionados no indican específicamente si el seguimiento de una furgoneta está permitido, pero sí establecen que el tratamiento de estos datos es legal siempre que se cumpla con el marco legal de las funciones de control y se cumpla con el deber de información previo.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 18.5 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para demostrar la comisión de actos que afecten a la integridad de personas, bienes o instalaciones, se podrán guardar por más tiempo[LOPDGDD-art-22 §4]. En este caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que la grabación existe[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 17.0 s

> Puedes dejar de recibir publicidad mediante el uso de sistemas de exclusión publicitaria, los cuales permiten el tratamiento de tus datos para evitar que se te envíen comunicaciones comerciales si has manifestado tu negativa u oposición a recibirlas[LOPDGDD-art-23 §1]. Estos sistemas pueden ser generales o sectoriales, y pueden incluir servicios de preferencia para limitar la recepción de mensajes de empresas específicas[LOPDGDD-art-23 §2].
> 
> Si manifiestas a una empresa tu deseo de no recibir comunicaciones comerciales, esta tiene la obligación de informarte sobre los sistemas de exclusión existentes, pudiendo remitirte a la información que la autoridad de control publica en su sede electrónica[LOPDGDD-art-23 §5]. Las empresas que quieran realizar mercadotecnia directa deben consultar estos sistemas antes de actuar y excluir tus datos si has mostrado oposición, aunque no es necesario consultar el sistema si ya has dado tu consentimiento para recibir la comunicación[LOPDGDD-art-23 §6][LOPDGDD-art-23 §7].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho a oponerte en cualquier momento al tratamiento de tus datos para fines de mercadotecnia directa, incluyendo la elaboración de perfiles relacionados con dicha publicidad[RGPD-art-21 §2][RGPD-cons-70 §1]. Cuando ejerzas este derecho de oposición, el tratamiento de tus datos para esos fines debe cesar inmediatamente[RGPD-art-21 §3]. Además, el responsable del tratamiento debe informarte de este derecho de forma clara y explícita en el momento de la primera comunicación contigo[RGPD-art-21 §4].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 12.3 s

> Los tratamientos de datos personales que sean necesarios para garantizar la protección de las personas que informan sobre infracciones normativas son lícitos[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo establecido en el Reglamento (UE) 2016/679 (RGPD), en la propia Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD), y en la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 30.8 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> Por otro lado, la normativa establece diferentes plazos de prescripción según la cuantía de la sanción impuesta: las sanciones de hasta 40.000 euros prescriben en un año, las de entre 40.001 y 300.000 euros en dos años, y las superiores a 300.000 euros en tres años[LOPDGDD-art-78 §2][LOPDGDD-art-78 §3][LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 15.8 s

> Puedes solicitar que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. También puedes pedir la supresión si tus circunstancias personales demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces[LOPDGDD-art-93 §2].
> 
> Este derecho se aplica incluso si la información sigue siendo legalmente válida en el sitio web original donde está publicada[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impide que la información siga siendo accesible si se utilizan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por otro lado, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la conservación de tus datos infringe la normativa[RGPD-cons-65 §1]. Esto incluye el derecho a que se supriman tus datos si ya no son necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. El Reglamento destaca que este derecho es especialmente relevante cuando el consentimiento se dio siendo menor de edad y se quiere suprimir después, incluso si ya no eres niño[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede ser lícita si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público o fines de investigación y archivo[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 10.4 s

> El encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable del tratamiento[LOPDGDD-art-33 §6].
> 
> Por otro lado, si existe una obligación legal para mantener los datos, estos no deben destruirse y deben ser devueltos al responsable, quien se encargará de garantizar su conservación mientras esa obligación legal continúe vigente[LOPDGDD-art-33 §5].
> 
> Además, el responsable del tratamiento es quien debe decidir si, al terminar los servicios del encargado, los datos deben ser destruidos, devueltos o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
