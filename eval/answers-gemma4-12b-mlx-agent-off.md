# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `off`. Generated with `rgpd-rag eval-answers`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Refused by the model | 0 |
| Answered / “not enough” | 29 / 3 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 261 / 0 |
| **Expected article in the initial search (28)** | |
| · cites it | 100% |
| · “not enough” (false alarm) | 0% |
| **Expected article not in the initial search (4)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 75% |
| · answered without it (may mislead) | 1 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 25.4 s / 59.1 s |
| Context check, median | 10.5 s |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: yes · cited: yes · 33.4 s

> Un dato personal es cualquier información sobre una persona física que pueda ser identificada o identificada de forma directa o indirecta[RGPD-art-4 §2]. Para saber si una persona es identificable, se deben tener en cuenta todos los medios que el responsable del tratamiento o cualquier otra persona puedan usar razonablemente, como la singularización[RGPD-cons-26 §1].
> 
> Para determinar si existe una probabilidad razonable de que se utilicen medios para identificar a una persona, se consideran factores objetivos como el tiempo y los costes necesarios, teniendo en cuenta la tecnología disponible y sus avances[RGPD-cons-26 §1].
> 
> Por el contrario, la información anónima, es decir, aquella que no guarda relación con una persona identificada o identificable, o que ha sido convertida en anónima de modo que el interesado deje de serlo, no se considera dato personal y no está afectada por este Reglamento[RGPD-cons-26 §1].
> 
> Los datos personales seudonimizados también se consideran información sobre una persona identificable, ya que se puede atribuir a una persona física mediante el uso de información adicional[RGPD-cons-26 §1].

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: yes · cited: yes · 23.2 s

> Cualquier empresa que trate datos personales debe cumplir con los principios de licitud, lealtad y transparencia, lo que implica que el tratamiento debe ser claro para las personas y que la información sobre quién trata los datos y para qué fines debe ser fácilmente accesible y comprensible[RGPD-art-5 §2][RGPD-cons-39 §1]. Además, los datos deben recogerse con fines específicos, explícitos y legítimos, y no pueden usarse después para fines incompatibles con los originales[RGPD-art-5 §3].
> 
> La empresa debe aplicar el principio de minimización de datos, asegurándose de que la información sea adecuada, pertinente y estrictamente necesaria para los fines previstos[RGPD-art-5 §4]. También debe garantizar la exactitud de los datos, adoptando medidas para que los datos incorrectos se supriman o rectifiquen sin demora[RGPD-art-5 §5].
> 
> En cuanto a la conservación, los datos solo pueden mantenerse durante el tiempo necesario para cumplir con los fines del tratamiento[RGPD-art-5 §6]. Para asegurar esto, la empresa debe establecer plazos de supresión o realizar revisiones periódicas[RGPD-cons-39 §1]. Asimismo, debe garantizar la integridad y confidencialidad de la información mediante medidas técnicas y organizativas que protejan los datos contra accesos no autorizados, pérdidas o daños accidentales[RGPD-art-5 §7].
> 
> Finalmente, la empresa es responsable de cumplir con todos estos principios y debe ser capaz de demostrar que los cumple[RGPD-art-5 §8]. Para lograrlo, debe aplicar medidas de protección desde el diseño y por defecto, como reducir al máximo el tratamiento de datos o aplicar seudonimización[RGPD-cons-78 §1].

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · **“not enough”** · 23.6 s

Initial answer discarded: it only cited recitals.

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: la respuesta solo se apoyaba en considerandos. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: yes · cited: yes · 21.4 s

> Sí, el usuario puede retirar su consentimiento en cualquier momento[RGPD-art-7 §3]. El hecho de que el usuario se haya retractado no afecta a la legalidad del tratamiento de datos que se realizó antes de que retirara su consentimiento[RGPD-art-7 §3]. Además, la normativa exige que retirar el consentimiento sea tan sencillo como darlo[RGPD-art-7 §3].
> 
> También es importante que el usuario haya sido informado de este derecho antes de dar su consentimiento inicial[RGPD-art-7 §3].

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 15.5 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica la base jurídica ni las condiciones concretas para que una aplicación (como responsable del tratamiento) pueda tratar datos de salud, solo se describen las finalidades y excepciones para autoridades o investigación. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: yes · cited: yes · 33.9 s

> Cuando obtienes datos personales de un cliente, debes proporcionarle información en el momento de la recogida[RGPD-art-13 §1][RGPD-cons-61 §1]. Esta información debe garantizar un tratamiento leal y transparente[RGPD-cons-60 §1] e incluir, entre otros detalles, la identidad y datos de contacto del responsable y, si existe, del delegado de protección de datos[RGPD-art-13 §2][RGPD-art-13 §3].
> 
> También debes informar sobre los fines del tratamiento y la base jurídica que lo sustenta[RGPD-art-13 §4]. Si el tratamiento se basa en intereses legítimos, debes especificar cuáles son[RGPD-art-13 §5]. Además, es necesario indicar quiénes son los destinatarios o categorías de destinatarios de los datos[RGPD-art-13 §6] y, si aplica, informar sobre la intención de transferir datos a terceros países u organizaciones internacionales, detallando las garantías ofrecidas[RGPD-art-13 §7].
> 
> Para asegurar la transparencia, debes comunicar el plazo de conservación de los datos o los criterios para determinarlo[RGPD-art-13 §9]. El cliente debe conocer sus derechos a acceder, rectificar, suprimir, limitar el tratamiento u oponerse a él, así como el derecho a la portabilidad[RGPD-art-13 §10]. Si el tratamiento se basa en el consentimiento, debe informarse sobre el derecho a retirarlo en cualquier momento[RGPD-art-13 §11]. También debes indicar el derecho a reclamar ante una autoridad de control[RGPD-art-13 §12].
> 
> Si la comunicación de los datos es un requisito legal o contractual, debes informar si el cliente está obligado a facilitarlos y qué consecuencias tendría no hacerlo[RGPD-art-13 §13]. Finalmente, si existen decisiones automatizadas o elaboración de perfiles, debes informar sobre la lógica aplicada y las consecuencias previstas para el interesado[RGPD-art-13 §14].

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: yes · cited: yes · 35.3 s

> La empresa tiene un plazo de un mes para responder a tu solicitud de acceso a tus datos personales[RGPD-art-12 §3][RGPD-cons-59 §1].
> 
> Este plazo puede alargarse otros dos meses si la solicitud es compleja o si hay muchas solicitudes pendientes, pero en ese caso la empresa debe avisarte en el primer mes indicando los motivos del retraso[RGPD-art-12 §3].
> 
> Si la empresa decide no atender tu solicitud, debe informarte sin demora y, como máximo, en el mismo plazo de un mes, explicando las razones de su decisión y cómo puedes presentar una reclamación o acudir a la vía judicial[RGPD-art-12 §4].

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: yes · cited: yes · 40.7 s

> Puedes solicitar la supresión de tus datos personales cuando ya no sean necesarios para los fines por los que se recogieron o trataron[RGPD-art-17 §2]. También tienes derecho a que se borren si retiras el consentimiento que servía de base para el tratamiento, si te opones al tratamiento de tus datos o si estos han sido tratados de forma ilícita[RGPD-art-17 §3][RGPD-art-17 §4][RGPD-art-17 §5]. Además, tienes derecho a la supresión si los datos se obtuvieron en relación con la oferta de servicios de la sociedad de la información[RGPD-art-17 §7] o si existe una obligación legal que así lo exija[RGPD-art-17 §6].
> 
> Sin embargo, existen excepciones. No puedes exigir la supresión si el tratamiento es necesario para ejercer la libertad de expresión e información, para cumplir una obligación legal, para misiones de interés público, por razones de salud pública, para fines de archivo o investigación, o para la defensa de reclamaciones[RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §12][RGPD-art-17 §13][RGPD-art-17 §14].
> 
> En el caso específico de redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado[LOPDGDD-art-94 §1]. Si los datos fueron facilitados por terceros, puedes pedir su supresión cuando sean inadecuados, inexactos, no pertinentes, excesivos o hayan perdido vigencia por el paso del tiempo[LOPDGDD-art-94 §2]. Si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos, también puedes solicitar su borrado[LOPDGDD-art-94 §3]. No obstante, se exceptúan de esta última regla los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4].
> 
> Si los datos fueron proporcionados durante tu minoría de edad, el prestador debe borrarlos sin demora por tu simple solicitud, sin necesidad de cumplir con los criterios de relevancia mencionados anteriormente[LOPDGDD-art-94 §5].
> 
> Si los datos ya han sido hechos públicos, el responsable debe tomar medidas razonables, según la tecnología disponible, para informar a otros responsables que traten esos datos sobre tu solicitud de supresión de enlaces o copias[RGPD-art-17 §8][RGPD-cons-66 §1]. Por otro lado, si buscas información sobre ti en buscadores, tienes derecho a que se eliminen los enlaces de los resultados de búsqueda cuando sean inadecuados o excesivos, incluso si la información sigue siendo lícita en la web de origen[LOPDGDD-art-93 §1][LOPDGDD-art-93 §3].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: yes · cited: yes · 22.7 s

> Tienes derecho a recibir los datos personales que hayas facilitado a una empresa en un formato estructurado, de uso común y lectura mecánica[RGPD-art-20 §1]. Además, tienes derecho a que esos datos se transmitan directamente de una empresa a otra cuando sea técnicamente posible[RGPD-art-20 §4].
> 
> Este derecho de portabilidad se aplica siempre que el tratamiento de tus datos se realice por medios automatizados[RGPD-art-20 §3] y que la base legal para que la empresa use tus datos sea tu consentimiento o la ejecución de un contrato[RGPD-art-20 §2].
> 
> Es importante que sepas que este derecho no se aplica si la empresa trata tus datos para cumplir con una misión de interés público, para el ejercicio de poderes públicos o para cumplir una obligación legal[RGPD-art-20 §5][RGPD-cons-68 §1]. Tampoco puedes usar este derecho si esto afecta negativamente a los derechos y libertades de otras personas[RGPD-art-20 §6].
> 
> Finalmente, el ejercicio de este derecho no impide que también puedas solicitar la supresión de tus datos[RGPD-art-20 §5], aunque el derecho a la portabilidad no obliga a la empresa a mantener sistemas que sean compatibles técnicamente[RGPD-cons-68 §1].

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: yes · cited: yes · 31.0 s

> Tienes derecho a no ser objeto de una decisión basada únicamente en un tratamiento automatizado, como la denegación de un crédito en línea, si esta produce efectos jurídicos en ti o te afecta de manera significativa[RGPD-art-22 §1][RGPD-cons-71 §1].
> 
> Sin embargo, esta protección no se aplica si la decisión es necesaria para la celebración o ejecución de un contrato entre tú y el responsable del tratamiento, si está autorizada por el Derecho de la Unión o de los Estados miembros, o si tú has dado tu consentimiento explícito[RGPD-art-22 §2][RGPD-art-22 §3][RGPD-art-22 §4][RGPD-art-22 §5].
> 
> En esos casos permitidos, el responsable del tratamiento debe adoptar medidas para proteger tus derechos e intereses, como garantizarte el derecho a obtener intervención humana, a expresar tu punto de vista y a impugnar la decisión[RGPD-art-22 §6]. Además, estas decisiones no pueden basarse en categorías especiales de datos personales (como salud o religión), a menos que se cumplan condiciones específicas de autorización y se tomen medidas de salvaguarda[RGPD-art-22 §7].
> 
> Para garantizar un trato justo, el responsable debe usar procedimientos estadísticos o matemáticos adecuados, corregir errores en los datos y evitar cualquier efecto discriminatorio por motivos de raza, religión, orientación sexual o cualquier otra categoría protegida[RGPD-cons-71 §2].

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: yes · cited: yes · 20.5 s

> Pensar en la privacidad desde el diseño significa que el responsable del tratamiento debe aplicar medidas técnicas y organizativas desde el momento en que se determinan los medios de tratamiento y durante el propio tratamiento[RGPD-art-25 §1]. Estas medidas deben estar diseñadas para aplicar de forma efectiva los principios de protección de datos, como la minimización de datos y la seudonimización, con el objetivo de proteger los derechos de las personas[RGPD-art-25 §1].
> 
> Esto implica que el responsable debe garantizar que, por defecto, solo se traten los datos personales que sean estrictamente necesarios para cada fin específico[RGPD-art-25 §2]. Estas medidas deben controlar la cantidad de datos recogidos, cuánto tiempo se conservan y quién puede acceder a ellos, asegurando que los datos no sean accesibles a un número indeterminado de personas sin intervención del usuario[RGPD-art-25 §2].
> 
> Para lograr esto, se requiere que el responsable adopte políticas internas y medidas que aseguren el cumplimiento de los principios de protección de datos desde el diseño y por defecto[RGPD-cons-78 §1]. Estas acciones pueden incluir reducir al máximo el tratamiento de datos, seudonimizar la información lo antes posible y dar transparencia a las funciones de tratamiento, permitiendo que los interesados supervisen cómo se usan sus datos[RGPD-cons-78 §1].
> 
> Además, se debe fomentar que los productores de aplicaciones, servicios y productos que se basen en el tratamiento de datos tengan en cuenta el derecho a la protección de datos durante su desarrollo[RGPD-cons-78 §1]. Esto garantiza que los responsables y encargados del tratamiento tengan las condiciones necesarias para cumplir con sus obligaciones legales[RGPD-cons-78 §1].

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: yes · cited: yes · 33.0 s

> El contrato con el proveedor (que actúa como encargado del tratamiento) debe estar por escrito o en formato electrónico y vincularlo legalmente respecto de usted[RGPD-art-28 §18][RGPD-art-28 §3].
> 
> Este documento debe especificar claramente el objeto, la duración, la naturaleza y la finalidad del tratamiento, así como el tipo de datos personales y las categorías de interesados[RGPD-art-28 §3]. Además, el contrato debe obligar al proveedor a tratar los datos únicamente siguiendo sus instrucciones documentadas[RGPD-art-28 §4], garantizar que el personal autorizado cumpla con obligaciones de confidencialidad[RGPD-art-28 §5] y tomar todas las medidas necesarias de seguridad[RGPD-art-28 §6].
> 
> El proveedor también debe comprometerse a asistirle para que usted pueda responder a las solicitudes de los interesados sobre sus derechos[RGPD-art-28 §8], ayudarle a cumplir con las obligaciones de seguridad y protección[RGPD-art-28 §9] y, al finalizar los servicios, devolver o suprimir los datos según su elección[RGPD-art-28 §10]. Asimismo, debe poner a su disposición la información necesaria para demostrar el cumplimiento de estas obligaciones y permitir auditorías o inspecciones[RGPD-art-28 §11].
> 
> Si este proveedor decide contratar a otro subencargado, el contrato debe imponerle a este último las mismas obligaciones de protección de datos que usted le impuso al primer proveedor[RGPD-art-28 §13]. El proveedor inicial seguirá siendo responsable ante usted por cualquier incumplimiento de ese subencargado[RGPD-art-28 §13].
> 
> Para asegurar la protección de los datos, usted debe elegir un encargado que ofrezca garantías suficientes para aplicar medidas técnicas y organizativas adecuadas[RGPD-art-28 §1]. El contrato debe incluir específicamente que el encargado no podrá contratar a otro encargado sin su autorización previa por escrito[RGPD-art-28 §2] y que debe respetar las condiciones para dicha autorización[RGPD-art-28 §7].
> 
> Usted puede utilizar cláusulas contractuales tipo aprobadas por la Comisión o por una autoridad de control como base para este contrato[RGPD-art-28 §15][RGPD-art-28 §16][RGPD-art-28 §17], y la adhesión del proveedor a un código de conducta o mecanismo de certificación puede servir para demostrar que existen garantías suficientes[RGPD-art-28 §14].

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: yes · cited: yes · 24.5 s

> Sí, tienes la obligación de llevar un registro de las actividades de tratamiento que realices bajo tu responsabilidad[RGPD-art-30 §1][LOPDGDD-art-31 §1]. Este registro debe incluir información detallada como el nombre y datos de contacto del responsable, los fines del tratamiento y una descripción de las categorías de interesados y de los datos personales que tratas[RGPD-art-30 §2][RGPD-art-30 §3][RGPD-art-30 §4].
> 
> La normativa española añade que este registro puede organizarse en conjuntos estructurados de datos y que debes especificar las actividades según sus finalidades[LOPDGDD-art-31 §2]. Además, si has nombrado a un delegado de protección de datos, es obligatorio comunicarle cualquier cambio, añadidura o supresión que realices en dicho registro[LOPDGDD-art-31 §3].
> 
> Es importante que sepas que esta obligación de registro no se aplica a empresas o asociaciones que empleen a menos de 250 personas, a menos que el tratamiento sea recurrente, incluya categorías especiales de datos, datos de condenas penales o suponga un riesgo para los derechos de las personas[RGPD-art-30 §5].
> 
> El registro debe estar disponible para la autoridad de control cuando esta lo solicite[RGPD-art-30 §4][RGPD-cons-82 §1]. Además, el tratamiento de datos debe cumplir con el principio de transparencia, lo que implica que los fines deben ser específicos, legítimos y determinados en el momento de la recogida, limitando la conservación de los datos al tiempo estrictamente necesario[RGPD-cons-39 §1].

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: yes · cited: yes · 26.6 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-art-33 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del incidente[RGPD-art-33 §1][RGPD-cons-85 §1].
> 
> No es necesario informar a la autoridad si el responsable puede demostrar que la violación es improbable que suponga un riesgo para los derechos y libertades de las personas[RGPD-art-33 §1][RGPD-cons-85 §1]. Si la notificación no se puede realizar en las 72 horas, se debe indicar el motivo del retraso[RGPD-art-33 §1].
> 
> Además, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1]. Esta comunicación debe incluir la naturaleza de la violación y recomendaciones para que la persona afectada pueda tomar medidas de protección[RGPD-cons-86 §1].
> 
> En el caso de que el responsable haya designado un delegado de protección de datos, el afectado puede dirigirse a él antes de presentar una reclamación ante la autoridad[LOPDGDD-art-37 §1]. El delegado deberá comunicar la decisión adoptada en un plazo máximo de dos meses[LOPDGDD-art-37 §2].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: yes · cited: yes · 22.5 s

> Sí, es necesario avisar a las personas afectadas cuando es probable que la violación de la seguridad de los datos personales suponga un alto riesgo para sus derechos y libertades[RGPD-art-34 §1]. Esta comunicación debe realizarse sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1].
> 
> El aviso debe redactarse en un lenguaje claro y sencillo, explicando qué ocurrió, cuáles son las posibles consecuencias y qué medidas se han tomado para solucionar el problema o mitigar los efectos negativos[RGPD-art-34 §2][RGPD-cons-86 §1]. Además, se debe facilitar el contacto del delegado de protección de datos o de otro punto de contacto para obtener más información[RGPD-art-33 §5].
> 
> No será necesario avisar a los interesados en tres situaciones específicas: si se aplicaron medidas de seguridad adecuadas como el cifrado que hacen que los datos sean ininteligibles para terceros, si se han tomado medidas posteriores que eliminan el riesgo para el interesado, o si comunicar el incidente supusiera un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública[RGPD-art-34 §3][RGPD-art-34 §4][RGPD-art-34 §5][RGPD-art-34 §6].
> 
> Es importante tener en cuenta que la notificación debe realizarse en estrecha cooperación con la autoridad de control, siguiendo sus orientaciones[RGPD-cons-86 §1]. Además, el responsable del tratamiento debe documentar cualquier violación de seguridad, incluyendo los hechos, efectos y medidas correctivas adoptadas[RGPD-art-33 §9].

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: yes · cited: yes · 26.3 s

> Debes realizar una evaluación de impacto antes de iniciar el tratamiento cuando sea probable que este, por su naturaleza, alcance, contexto o fines, conlleve un alto riesgo para los derechos y libertades de las personas físicas[RGPD-art-35 §1]. Esto incluye especialmente los casos de evaluación sistemática y exhaustiva de aspectos personales mediante tratamientos automatizados para tomar decisiones con efectos jurídicos o significativos, el tratamiento a gran escala de categorías especiales de datos o de datos sobre condenas e infracciones penales, y la observación sistemática a gran escala de zonas de acceso público[RGPD-art-35 §4][RGPD-art-35 §5][RGPD-art-35 §6].
> 
> Para llevar a cabo este análisis, el responsable debe evaluar la gravedad y probabilidad del riesgo considerando la naturaleza, ámbito, contexto y fines del tratamiento, así como el origen del riesgo[RGPD-cons-90 §1]. La evaluación debe incluir la descripción de las operaciones previstas, su finalidad, la necesidad y proporcionalidad del tratamiento, y una valoración de los riesgos para los interesados[RGPD-art-35 §11][RGPD-art-35 §12][RGPD-art-35 §13]. Además, se deben identificar las medidas, garantías y mecanismos de seguridad para mitigar esos riesgos y demostrar que el tratamiento cumple con la normativa[RGPD-art-35 §14][RGPD-cons-90 §1].
> 
> El responsable debe solicitar el asesoramiento del delegado de protección de datos si este ha sido nombrado[RGPD-art-35 §2]. También es recomendable tener en cuenta los códigos de conducta aprobados al evaluar las repercusiones del tratamiento[RGPD-art-35 §15]. En algunos casos, el responsable puede solicitar la opinión de los interesados o sus representantes sobre el tratamiento previsto[RGPD-art-35 §16].
> 
> Si la evaluación de impacto muestra que el tratamiento implica un alto riesgo que no puede mitigarse con medidas adecuadas de tecnología y costes disponibles, es obligatorio consultar a la autoridad de control antes de iniciar la actividad[RGPD-cons-84 §1][RGPD-cons-94 §1].

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: yes · cited: yes · 38.9 s

> Las empresas y organizaciones están obligadas a designar un delegado de protección de datos (DPO) cuando el tratamiento de datos lo realice una autoridad u organismo público, salvo los tribunales en ejercicio de su función judicial[RGPD-art-37 §2]. También es obligatorio cuando las actividades principales del responsable o encargado consistan en operaciones que, por su naturaleza, alcance o fines, requieran una observación habitual y sistemática de interesados a gran escala[RGPD-art-37 §3], o cuando se trate de un tratamiento a gran escala de categorías especiales de datos o de datos relativos a condenas e infracciones penales[RGPD-art-37 §4].
> 
> La legislación española amplía esta obligación a entidades específicas[LOPDGDD-art-34 §1]. Entre ellas se incluyen los colegios profesionales y sus consejos generales[LOPDGDD-art-34 §2], los centros docentes y universidades públicas y privadas[LOPDGDD-art-34 §3], y las entidades que exploten redes o presten servicios de comunicaciones electrónicas que traten datos personales a gran escala de forma habitual y sistemática[LOPDGDD-art-34 §4].
> 
> También están obligadas las entidades que elaboren perfiles de usuarios a gran escala en servicios de la sociedad de la información[LOPDGDD-art-34 §5], las entidades de crédito reguladas por la Ley 10/2014[LOPDGDD-art-34 §6], los establecimientos financieros de crédito[LOPDGDD-art-34 §7], las entidades aseguradoras y reaseguradoras[LOPDGDD-art-34 §8], y las empresas de servicios de inversión reguladas por la legislación del Mercado de Valores[LOPDGDD-art-34 §9].
> 
> La obligación se extiende a los distribuidores y comercializadores de energía eléctrica y de gas natural[LOPDGDD-art-34 §10], a las entidades responsables de ficheros comunes para la evaluación de solvencia o prevención de fraude[LOPDGDD-art-34 §11], y a las que realicen actividades de publicidad y prospección comercial que impliquen la elaboración de perfiles o se basen en las preferencias de los afectados[LOPDGDD-art-34 §12]. Asimismo, deben designarlo los centros sanitarios obligados al mantenimiento de historias clínicas[LOPDGDD-art-34 §13], las entidades que emitan informes comerciales sobre personas físicas[LOPDGDD-art-34 §15], los operadores de juegos mediante canales electrónicos[LOPDGDD-art-34 §16], las empresas de seguridad privada[LOPDGDD-art-34 §17] y las federaciones deportivas que traten datos de menores[LOPDGDD-art-34 §18].

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 6.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: yes · cited: yes · 45.0 s

> Las multas administrativas por incumplir la protección de datos dependen de la gravedad de la infracción. Para las infracciones más graves, la multa puede llegar hasta los 20.000.000 de euros o, si se trata de una empresa, hasta el 4 % del volumen de negocio total anual global del ejercicio anterior, aplicándose la cuantía que sea mayor[RGPD-art-83 §19][RGPD-art-83 §25].
> 
> Para otras infracciones, como las relacionadas con las obligaciones de los responsables, los organismos de certificación o la autoridad de control, la multa puede alcanzar los 10.000.000 de euros o el 2 % del volumen de negocio total anual global del ejercicio anterior, optándose por la cifra más alta[RGPD-art-83 §15].
> 
> La autoridad de control debe garantizar que estas multas sean efectivas, proporcionadas y disuasorias[RGPD-art-83 §1]. Al decidir la cantidad exacta, se tendrán en cuenta factores como la naturaleza, gravedad y duración de la infracción, el número de afectados, el daño causado, la intencionalidad o negligencia, las medidas tomadas para reparar el daño, el grado de responsabilidad, las infracciones anteriores, la cooperación con la autoridad, las categorías de datos afectados, cómo se conoció la infracción y la adhesión a códigos de conducta[RGPD-art-83 §2][RGPD-art-83 §3][RGPD-art-83 §4][RGPD-art-83 §5][RGPD-art-83 §6][RGPD-art-83 §7][RGPD-art-83 §8][RGPD-art-83 §9][RGPD-art-83 §10][RGPD-art-83 §11][RGPD-art-83 §12][RGPD-art-83 §13].
> 
> Si un responsable incumple de forma intencionada o negligente varias normas para las mismas operaciones, la multa total no superará la cuantía prevista para las infracciones más graves[RGPD-art-83 §14].

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: yes · cited: yes · 24.1 s

> Sí, tienes derecho a recibir una indemnización por los daños y perjuicios que hayas sufrido.[RGPD-art-82 §1] Esto incluye tanto los daños materiales como los inmateriales derivados de la infracción del Reglamento.[RGPD-art-82 §1]
> 
> La empresa que participe en la operación de tratamiento será responsable de los daños causados si no cumple con lo establecido en el Reglamento.[RGPD-art-82 §2] Por el contrario, el encargado del tratamiento solo responderá si no cumple con sus obligaciones específicas o si actúa en contra de las instrucciones del responsable.[RGPD-art-82 §2]
> 
> Si la empresa demuestra que no es responsable del hecho que causó el daño, quedará exenta de responsabilidad.[RGPD-art-82 §3] Además, si hay varios responsables o encargados involucrados en la misma operación, cada uno será considerado responsable de todos los daños para asegurar que tú recibas una indemnización efectiva.[RGPD-art-82 §4]
> 
> En el caso de que varios responsables sean responsables del daño, si uno de ellos paga la indemnización total, tendrá derecho a reclamar a los demás la parte que les corresponda según su grado de responsabilidad.[RGPD-art-82 §5] Para ejercer este derecho, las acciones judiciales deben presentarse ante los tribunales competentes del Estado miembro que se indica en el artículo 79, apartado 2.[RGPD-art-82 §6]

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: yes · cited: yes · 18.8 s

> En España, un menor puede dar su consentimiento para el tratamiento de sus datos personales en servicios de la sociedad de la información, como las redes sociales, cuando tenga 14 años cumplidos[LOPDGDD-art-7 §1].
> 
> Esta norma española es más flexible que la del Reglamento General de Protección de Datos (RGPD), que establece inicialmente una edad de 16 años, aunque permite a los Estados miembros fijar una edad inferior siempre que no sea menor de 13 años[RGPD-art-8 §1][RGPD-art-8 §2]. Por tanto, la ley española concreta la edad mínima en 14 años para que el menor pueda actuar por sí mismo[LOPDGDD-art-7 §1].
> 
> Si el menor tiene menos de 14 años, el tratamiento de sus datos solo será legal si el consentimiento es otorgado o autorizado por el titular de la patria potestad o tutela[LOPDGDD-art-7 §3]. En estos casos, el consentimiento debe ajustarse al alcance que determinen los padres o tutores[LOPDGDD-art-7 §3].

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: yes · cited: yes · 20.8 s

> Tu empleador puede acceder a los contenidos derivados del uso de los medios digitales que te proporciona, pero únicamente con el fin de controlar el cumplimiento de tus obligaciones laborales o estatutarias y para garantizar la integridad de esos dispositivos[LOPDGDD-art-87 §2].
> 
> Para que esto sea válido, la empresa debe establecer criterios de uso de los dispositivos que respeten tu intimidad, siguiendo los estándares mínimos de protección y los derechos reconocidos legalmente[LOPDGDD-art-87 §3]. Además, es obligatorio que se te informe sobre estos criterios de utilización[LOPDGDD-art-87 §5].
> 
> Si la empresa permite el uso de los dispositivos para fines privados, el acceso a su contenido requiere que se especifiquen con precisión qué usos están autorizados y que se establezcan garantías para proteger tu intimidad, como por ejemplo determinar en qué períodos puedes usarlos para fines personales[LOPDGDD-art-87 §4].
> 
> La ley española garantiza específicamente tu derecho a la intimidad en el uso de los dispositivos digitales que te pone a disposición tu empleador[LOPDGDD-art-87 §1][LOPDGDD-df-13 §3].

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: yes · cited: yes · 26.3 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumpla con el marco legal y los límites que este establece[LOPDGDD-art-89 §1]. El empleador puede tratar las imágenes obtenidas por sistemas de cámaras para ejercer funciones de control de los trabajadores o empleados públicos previstas en el artículo 20.3 del Estatuto de los Trabajadores y en la legislación de función pública[LOPDGDD-art-89 §1].
> 
> Para que este tratamiento sea válido, el empleador tiene la obligación de informar a los trabajadores y, si los hay, a sus representantes, de manera previa, clara, expresa y concisa sobre esta medida[LOPDGDD-art-89 §1]. Además, el tratamiento de datos personales procedentes de las imágenes y sonidos obtenidos por cámaras se somete específicamente a lo establecido en el artículo 89 de la LOPDGDD[LOPDGDD-art-22 §12].
> 
> Es importante tener en cuenta que la finalidad de estos sistemas debe ser la preservación de la seguridad de las personas, los bienes y las instalaciones[LOPDGDD-art-22 §1]. No obstante, la ley permite que el empleador trate los datos obtenidos a través de sistemas de cámaras, pero aclara que dicho tratamiento se somete a lo dispuesto en el artículo 89 de la ley[LOPDGDD-art-22 §12].
> 
> Por otro lado, la ley prohíbe estrictamente la instalación de sistemas de videovigilancia en lugares destinados al descanso o esparcimiento, como los vestuarios, aseos o comedores[LOPDGDD-art-89 §3].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: yes · cited: yes · 29.2 s

> No, no pueden obligarte a contestar mensajes de trabajo fuera de tu horario laboral. Tienes derecho a la desconexión digital para asegurar que se respete tu tiempo de descanso, permisos y vacaciones, así como tu intimidad personal y familiar[LOPDGDD-art-88 §1].
> 
> La forma en que se ejerce este derecho dependerá de la naturaleza de tu relación laboral y se decidirá mediante la negociación colectiva o, si no existe, mediante un acuerdo entre la empresa y los representantes de los trabajadores[LOPDGDD-art-88 §2].
> 
> Para garantizar este derecho, el empleador debe crear una política interna dirigida a todos los trabajadores, incluidos los directivos. Esta política debe definir cómo se ejerce la desconexión y establecer acciones de formación para evitar la fatiga informática por el uso de herramientas tecnológicas[LOPDGDD-art-88 §3]. Esta protección se mantiene incluso si trabajas a distancia o si usas herramientas de trabajo en tu domicilio[LOPDGDD-art-88 §3].
> 
> Además, la ley española permite que los Estados miembros establezcan normas específicas para proteger los derechos de los trabajadores en el ámbito laboral, como la gestión y organización del trabajo[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los derechos fundamentales de los empleados[RGPD-art-88 §2].

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: yes · cited: yes · 29.0 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden solicitar el acceso a los datos personales del fallecido y pedir su rectificación o supresión[LOPDGDD-art-3 §1].
> 
> Sin embargo, este derecho no se aplica si la persona fallecida había prohibido expresamente el acceso a sus datos o si una ley así lo establece[LOPDGDD-art-3 §2]. En ese caso, la prohibición no afectará al derecho de los herederos a acceder a los datos de carácter patrimonial[LOPDGDD-art-3 §2].
> 
> Si su padre designó específicamente a personas o instituciones para estas tareas, estas podrán solicitar el acceso y la rectificación o supresión siguiendo las instrucciones recibidas[LOPDGDD-art-3 §3].
> 
> En el caso de personas fallecidas menores de edad, estas facultades también pueden ser ejercidas por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-3 §5]. Si se trata de personas con discapacidad, también pueden ejercer estas facultades quienes hayan sido designados para funciones de apoyo, siempre que dichas facultades estén incluidas en las medidas de apoyo prestadas[LOPDGDD-art-3 §6].
> 
> Además, si se trata de contenidos gestionados por prestadores de servicios de la sociedad de la información, las personas legitimadas pueden solicitar el acceso e impartir instrucciones sobre el uso, destino o supresión de dichos contenidos[LOPDGDD-art-96 §2]. Estas personas también pueden decidir sobre el mantenimiento o la eliminación de los perfiles personales del fallecido en redes sociales o servicios equivalentes, a menos que el fallecido hubiera decidido sobre esta circunstancia, en cuyo caso se deben seguir sus instrucciones[LOPDGDD-art-96 §7].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: yes · cited: yes · 20.2 s

> Las empresas pueden tratar los datos obtenidos mediante sistemas de geolocalización para controlar a los trabajadores o empleados públicos[LOPDGDD-art-90 §1]. Sin embargo, esto solo está permitido si dichas funciones de control se realizan dentro de su marco legal y respetando sus límites[LOPDGDD-art-90 §1].
> 
> Para que esto sea legal, la empresa tiene la obligación de informarte de manera previa, clara y directa sobre la existencia y las características de estos dispositivos de geolocalización[LOPDGDD-art-90 §2]. Además, deben avisarte sobre cómo puedes ejercer tus derechos de acceso, rectificación, limitación y supresión de esos datos[LOPDGDD-art-90 §2].

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: yes · cited: yes · 35.6 s

> Las grabaciones de las cámaras de seguridad deben suprimirse en un plazo máximo de un mes desde su captación[LOPDGDD-art-22 §4].
> 
> Sin embargo, existe una excepción: si las imágenes deben conservarse para acreditar la comisión de actos que atenten contra la integridad de personas, bienes o instalaciones, estas pueden guardarse por más tiempo[LOPDGDD-art-22 §4]. En ese caso específico, las grabaciones deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas desde que se sepa que existen[LOPDGDD-art-22 §4].

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: yes · cited: yes · 28.2 s

> Para dejar de recibir publicidad de empresas con las que no tienes relación, puedes ejercer tu derecho de oposición al tratamiento de tus datos personales para fines de mercadotecnia directa[RGPD-art-21 §2][RGPD-cons-70 §1]. Este derecho te permite oponerte en cualquier momento, sin coste alguno y sin necesidad de justificar motivos, incluyendo la elaboración de perfiles relacionados con dicha publicidad[RGPD-cons-70 §1][RGPD-art-21 §2].
> 
> Cuando ejerzas este derecho, el responsable del tratamiento está obligado a dejar de tratar tus datos para esos fines específicos[RGPD-art-21 §3]. Además, la ley española facilita este proceso mediante sistemas de exclusión publicitaria[LOPDGDD-art-23 §1]. Estos sistemas permiten que las asociaciones y organismos gestionen listas de personas que han manifestado su negativa a recibir comunicaciones comerciales[LOPDGDD-art-23 §2].
> 
> Si una empresa te contacta y manifiestas tu deseo de no recibir más publicidad, esta debe informarte sobre la existencia de estos sistemas de exclusión y cómo puedes incorporarte a ellos[LOPDGDD-art-23 §5]. Por tu parte, cualquier empresa que quiera realizar mercadotecnia directa debe consultar estos sistemas antes de actuar para excluir a quienes hayan mostrado su oposición[LOPDGDD-art-23 §6], a menos que tú hayas dado tu consentimiento explícito para recibir la comunicación[LOPDGDD-art-23 §7].
> 
> En cuanto a la información sobre tus derechos, el responsable debe informarte de manera clara y visible sobre tu derecho de oposición en el momento de la primera comunicación contigo[RGPD-art-21 §4]. Si utilizas servicios de la sociedad de la información, puedes ejercer este derecho incluso mediante medios automatizados[RGPD-art-21 §5].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: yes · cited: yes · 23.0 s

> Los tratamientos de datos personales que sean necesarios para proteger a las personas que informen sobre infracciones normativas son legales[LOPDGDD-art-24 §1].
> 
> Estos tratamientos deben ajustarse a lo que establece el Reglamento (UE) 2016/679 (RGPD), a lo que indica esta ley orgánica (LOPDGDD) y a la Ley reguladora de la protección de las personas que informen sobre infracciones normativas y de lucha contra la corrupción[LOPDGDD-art-24 §2].

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: yes · cited: yes · 59.1 s

> Las infracciones muy graves prescriben a los tres años[LOPDGDD-art-72 §1].
> 
> En cuanto a los plazos de prescripción de las sanciones, la ley establece que aquellas por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: yes · cited: yes · 23.3 s

> Sí, tienes derecho a solicitar que los motores de búsqueda eliminen de las listas de resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, no actualizada o excesiva[LOPDGDD-art-93 §1]. También puedes pedir la eliminación si tus circunstancias personales demuestran que tus derechos prevalecen sobre el mantenimiento de esos enlaces[LOPDGDD-art-93 §2].
> 
> Este derecho se aplica incluso si la información publicada en el sitio web original es legalmente válida y no ha sido borrada de esa página[LOPDGDD-art-93 §3]. No obstante, el ejercicio de este derecho no impedirá que la información siga siendo accesible si se utiliza un criterio de búsqueda distinto a tu nombre[LOPDGDD-art-93 §4].
> 
> Por su parte, el Reglamento General de Protección de Datos establece que tienes derecho al olvido si la retención de tus datos infringe la normativa, especialmente si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede seguir siendo legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de investigación y archivo[RGPD-cons-65 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 20.1 s

> El responsable del tratamiento debe decidir si, al finalizar los servicios del encargado, los datos personales deben ser destruidos, devueltos al responsable o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
> 
> No se deben destruir los datos si existe una obligación legal de conservarlos; en ese caso, deben devolverse al responsable, quien se encargará de guardarlos mientras esa obligación continúe vigente[LOPDGDD-art-33 §5].
> 
> Por otro lado, el encargado del tratamiento tiene la posibilidad de conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable[LOPDGDD-art-33 §6].
> 
> Los textos proporcionados no indican qué sucede específicamente con los datos que el interesado solicita corregir o borrar mediante el derecho al olvido, más allá de las reglas generales de conservación y de las excepciones por obligaciones legales o intereses públicos.
