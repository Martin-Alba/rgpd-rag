# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `off` · **expected articles hidden (search and agent)**. Generated with `rgpd-rag eval-answers --without-expected`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 8 / 24 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 88 / 0 |
| **Expected article in the initial search (0)** | |
| · cites it | — |
| · “not enough” (false alarm) | — |
| **Expected article not in the initial search (32)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 75% |
| · answered without it (may mislead) | 8 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 12.1 s / 55.2 s |
| Context check, median | 10.0 s |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: no · cited: no · **“not enough”** · 9.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: no · cited: no · **“not enough”** · 7.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · **“not enough”** · 7.5 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: no · cited: no · **“not enough”** · 9.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 15.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica la base jurídica ni las condiciones concretas para que una aplicación (como entidad responsable) pueda tratar datos de salud, solo se describen las categorías de datos, las finalidades de interés público y las excepciones para investigación o gestión sanitaria. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: no · cited: no · **“not enough”** · 9.0 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: no · cited: no · **“not enough”** · 16.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: no · cited: no · 43.4 s

> Puedes solicitar la supresión de tus datos personales en ciertos contextos específicos, pero no es un derecho absoluto para borrar absolutamente toda la información sin excepciones.
> 
> En redes sociales y servicios similares, tienes derecho a que se supriman los datos que tú mismo hayas facilitado para su publicación[LOPDGDD-art-94 §1]. También puedes pedir que se borren datos que terceros hayan publicado sobre ti si estos son inadecuados, inexactos, no pertinentes, excesivos o han quedado desactualizados por el paso del tiempo[LOPDGDD-art-94 §2]. En estos casos, se valorará el propósito del tratamiento, el tiempo transcurrido y el interés público de la información[LOPDGDD-art-94 §2]. Si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos, la supresión debe proceder[LOPDGDD-art-94 §3]. No obstante, este derecho no se aplica a los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4]. Además, si los datos fueron aportados durante tu minoría de edad, el prestador debe borrarlos sin demora y sin necesidad de cumplir los requisitos de los datos de terceros[LOPDGDD-art-94 §5].
> 
> En cuanto a los motores de búsqueda, tienes derecho a que eliminen de los resultados de búsqueda por tu nombre los enlaces que contengan información inadecuada, inexacta, no pertinente, excesiva o desactualizada[LOPDGDD-art-93 §1]. Al igual que en redes sociales, esto se decide valorando el interés público y el tiempo transcurrido[LOPDGDD-art-93 §1], y se aplicará si tus circunstancias personales demuestran que tus derechos prevalecen sobre el mantenimiento de los enlaces[LOPDGDD-art-93 §2]. Este derecho existe aunque la información sea legalmente conservable en el sitio web original[LOPDGDD-art-93 §3], y no impide que la información siga siendo accesible si se busca con otros criterios que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> El Reglamento General de Protección de Datos (RGPD) establece que tienes derecho al olvido si la conservación de tus datos infringe la normativa o si ya no son necesarios para los fines originales[RGPD-cons-65 §1]. Esto incluye situaciones donde retiras el consentimiento o te opones al tratamiento[RGPD-cons-65 §1]. Es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, aunque ya no seas menor[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede ser legal si es necesaria para la libertad de expresión, cumplimiento de obligaciones legales, fines de archivo en interés público, investigación científica o defensa de reclamaciones[RGPD-cons-65 §1]. Para reforzar esto en internet, el responsable que haya hecho públicos tus datos debe informar a otros responsables que traten esos datos para que supriman enlaces o copias[RGPD-cons-66 §1].
> 
> Por otro lado, tienes un derecho de oposición específico. Puedes oponerte en cualquier momento a que tus datos se traten por motivos relacionados con tu situación particular cuando se basen en el interés público o en la investigación de mercado[RGPD-art-21 §1]. Si el tratamiento es para mercadotecnia directa, tienes derecho a oponerte en todo momento y los datos deben dejar de tratarse para ese fin[RGPD-art-21 §2][RGPD-art-21 §3]. También puedes oponerte al tratamiento para fines de investigación científica, histórica o estadística, salvo que sea necesario para una misión de interés público[RGPD-art-21 §6].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: no · cited: no · **“not enough”** · 11.8 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22, LOPDGDD-art-18 · in the search: no · cited: no · **“not enough”** · 15.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: no · cited: no · **“not enough”** · 6.2 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: no · cited: no · **“not enough”** · 7.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifican las obligaciones contractuales mínimas que debe incluir un contrato entre responsable y encargado del tratamiento. Revisa los artículos recuperados o reformula la pregunta.

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: no · cited: no · **“not enough”** · 5.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: no · cited: no · 28.7 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-cons-85 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento de la violación[RGPD-cons-85 §1]. Si no es posible cumplir con este plazo de 72 horas, se debe informar de los motivos de la demora y se puede dar la información por fases[RGPD-cons-85 §1].
> 
> No es obligatorio notificar a la autoridad si el responsable puede demostrar que la violación no supone un riesgo para los derechos y libertades de las personas[RGPD-cons-85 §1]. Además, se debe verificar que se han aplicado las medidas de protección y organización adecuadas para detectar la violación y comunicar la noticia rápidamente[RGPD-cons-87 §1].
> 
> Por otro lado, si la violación puede suponer un alto riesgo para los derechos y libertades de las personas, el responsable también debe comunicárselo al interesado sin dilación indebida[RGPD-art-34 §1][RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible y en cooperación con la autoridad de control[RGPD-cons-86 §1]. El aviso al interesado debe explicar de forma clara y sencilla qué ha pasado y qué medidas se han tomado para solucionar el problema[RGPD-art-34 §2][RGPD-cons-86 §1].
> 
> La comunicación al interesado no será necesaria si el responsable ha aplicado medidas de seguridad eficaces (como el cifrado) que hagan los datos ilegibles para terceros, si ha tomado medidas posteriores que eliminen el riesgo o si la comunicación individual supone un esfuerzo desproporcionado, en cuyo caso se podrá optar por un aviso público[RGPD-art-34 §3][RGPD-art-34 §4][RGPD-art-34 §5][RGPD-art-34 §6].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: no · cited: no · **“not enough”** · 9.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35, LOPDGDD-art-28 · in the search: no · cited: no · **“not enough”** · 7.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: no · cited: no · **“not enough”** · 9.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ningún apartado que mencione la obligación de designar un Delegado de Protección de Datos (DPO). Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 6.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: no · cited: no · **“not enough”** · 12.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el texto no indica las cuantías económicas específicas ni los límites máximos de las multas. Revisa los artículos recuperados o reformula la pregunta.

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: no · cited: no · **“not enough”** · 9.5 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica el derecho a la indemnización ni el procedimiento para reclamar una compensación económica por daños derivados de una filtración de datos. Revisa los artículos recuperados o reformula la pregunta.

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: no · cited: no · **“not enough”** · 14.1 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: la ley no establece una edad específica de mayoría de edad para el consentimiento independiente en redes sociales. Revisa los artículos recuperados o reformula la pregunta.

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: no · cited: no · **“not enough”** · 8.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que regule específicamente el acceso o la lectura de correos electrónicos por parte del empleador. Revisa los artículos recuperados o reformula la pregunta.

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: no · cited: no · 29.9 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumpla con la finalidad de preservar la seguridad de las personas, de los bienes y de las instalaciones[LOPDGDD-art-22 §1]. El tratamiento de estos datos por parte del empleador se somete específicamente a lo dispuesto en el artículo 89 de la ley orgánica[LOPDGDD-art-22 §12].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, especialmente para la gestión del trabajo, la salud y seguridad, y la protección de bienes de empleados o clientes[RGPD-art-88 §1]. La ley española concreta esta posibilidad permitiendo que el empleador acceda a los contenidos de los dispositivos digitales para controlar el cumplimiento de las obligaciones laborales y garantizar la integridad de los equipos[LOPDGDD-art-87 §2].
> 
> Para que este uso sea legal, el empleador debe establecer criterios de utilización que respeten los estándares mínimos de protección de la intimidad, acordes con los usos sociales y los derechos constitucionales[LOPDGDD-art-87 §3]. En la elaboración de estos criterios debe participar la representación de los trabajadores[LOPDGDD-art-87 §3]. Además, si se permite el uso privado de dispositivos, deben especificarse con precisión los usos autorizados y las garantías para preservar la intimidad, como los periodos de uso privado[LOPDGDD-art-87 §4].
> 
> Los trabajadores tienen derecho a la protección de su intimidad en el uso de dispositivos digitales y a la desconexión[LOPDGDD-df-13 §1][LOPDGDD-df-13 §2][LOPDGDD-art-87 §1]. Por ello, el empleador debe informar de forma expresa, clara e inequívoca a los trabajadores sobre la existencia y características de los dispositivos, así como sobre sus derechos de acceso, rectificación, limitación y supresión[LOPDGDD-art-90 §2]. El empleador debe informar también sobre los criterios de utilización establecidos[LOPDGDD-art-87 §5].
> 
> En el caso específico de la videovigilancia, los datos deben suprimirse en un plazo máximo de un mes, a menos que sea necesario conservarlos para acreditar actos que atenten contra la integridad de personas o bienes[LOPDGDD-art-22 §4]. Si se conservan por esta razón, deben ponerse a disposición de la autoridad competente en un plazo máximo de setenta y dos horas[LOPDGDD-art-22 §4].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: no · cited: no · **“not enough”** · 13.0 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que regule el derecho a la desconexión o la obligatoriedad de responder mensajes fuera del horario laboral. Revisa los artículos recuperados o reformula la pregunta.

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: no · cited: no · 27.9 s

> Sí, puedes solicitar el acceso a los contenidos y decidir sobre su mantenimiento o eliminación si eres una persona vinculada al fallecido por razones familiares o de hecho, o si eres su heredero[LOPDGDD-art-96 §2]. Estas personas pueden dirigirse a los prestadores de servicios para dar instrucciones sobre el uso, destino o supresión de los datos[LOPDGDD-art-96 §2].
> 
> Sin embargo, existen limitaciones: no podrás acceder ni solicitar cambios si la persona fallecida lo prohibió expresamente o si una ley así lo establece, aunque esto no quita a los herederos el derecho a acceder al caudal relicto[LOPDGDD-art-96 §3]. Además, si el fallecido dejó instrucciones específicas sobre qué hacer con sus perfiles, estas deben respetarse[LOPDGDD-art-96 §7].
> 
> Otras personas también tienen facultades en casos específicos: el albaceas o la persona designada por el fallecido pueden solicitar el acceso para cumplir con las instrucciones recibidas[LOPDGDD-art-96 §4]. Si el fallecido era menor de edad, estas facultades se extienden a sus representantes legales o al Ministerio Fiscal[LOPDGDD-art-96 §5]. Si la persona fallecida tenía una discapacidad, también pueden ejercer estas funciones quienes hayan sido designados para prestar apoyo[LOPDGDD-art-96 §6].
> 
> Una vez que se comunique la solicitud de eliminación del perfil al responsable del servicio, este debe proceder a borrarlo sin demora[LOPDGDD-art-96 §8].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: no · cited: no · **“not enough”** · 9.8 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los apartados proporcionados que regule el seguimiento por GPS de vehículos o el tratamiento de datos de geolocalización. Revisa los artículos recuperados o reformula la pregunta.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: no · cited: no · **“not enough”** · 15.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el texto no establece un plazo máximo de conservación para las grabaciones de videovigilancia en el lugar de trabajo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: no · cited: no · 28.6 s

> Tienes derecho a oponerte en cualquier momento a que tus datos personales se utilicen para fines de mercadotecnia directa, lo que incluye la elaboración de perfiles relacionados con dicha publicidad[RGPD-cons-70 §1][RGPD-art-21 §2]. Cuando ejerzas este derecho de oposición, la empresa debe dejar de tratar tus datos para esos fines específicos[RGPD-art-21 §3].
> 
> Este derecho debe informarse claramente al usuario y de forma destacada en el momento de la primera comunicación[RGPD-art-21 §4]. Además, si utilizas servicios de la sociedad de la información, puedes ejercer este derecho de oposición mediante medios automatizados que apliquen especificaciones técnicas[RGPD-art-21 §5].
> 
> Si los datos ya no son necesarios para los fines para los que fueron recogidos, o si retiras el consentimiento para su tratamiento, tienes derecho a solicitar la supresión de tus datos personales[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3]. También puedes solicitar la supresión si te opones al tratamiento según el artículo 21 o si los datos han sido tratados de forma ilícita[RGPD-art-17 §4][RGPD-art-17 §5].
> 
> En el caso específico de búsquedas en Internet, tienes derecho a que los motores de búsqueda eliminen de sus resultados los enlaces que contengan información sobre ti cuando esta sea inadecuada, inexacta, no pertinente, excesiva o haya dejado de serlo por el paso del tiempo[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información publicada en el sitio web original es legalmente válida[LOPDGDD-art-93 §3].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: no · cited: no · **“not enough”** · 13.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ningún apartado que mencione canales de denuncias ni el tratamiento de datos de denunciantes. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: no · cited: no · 55.2 s

> El plazo para sancionar una infracción depende del importe de la multa que se imponga, ya que la ley establece diferentes periodos de prescripción según la cuantía.[LOPDGDD-art-78 §1][LOPDGDD-art-78 §2][LOPDGDD-art-78 §3][LOPDGDD-art-78 §4]
> 
> Si la sanción es de 40.000 euros o menos, el plazo es de un año.[LOPDGDD-art-78 §2] Si la sanción está entre 40.001 y 300.000 euros, el plazo es de dos años.[LOPDGDD-art-78 §3] Para sanciones superiores a 300.000 euros, el plazo de prescripción es de tres años.[LOPDGDD-art-78 §4]
> 
> Este tiempo empieza a contar a partir del día siguiente a que la resolución sea ejecutable o haya pasado el plazo para recurrirla.[LOPDGDD-art-78 §5] Además, el plazo se interrumpe si se inicia el procedimiento de ejecución con conocimiento del interesado.[LOPDGDD-art-78 §6]

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: no · cited: no · 29.3 s

> Tienes derecho a que se supriman los datos personales que hayas facilitado para su publicación en servicios de redes sociales y servicios de la sociedad de la información equivalentes mediante una simple solicitud[LOPDGDD-art-94 §1].
> 
> Si los datos fueron facilitados por terceros, también puedes solicitar su supresión cuando sean inadecuados, inexactos, no pertinentes, no actualizados o excesivos, o cuando hayan dejado de serlo por el paso del tiempo, teniendo en cuenta el propósito del tratamiento y el interés público[LOPDGDD-art-94 §2]. En estos casos, el derecho se reconoce si tus derechos prevalecen sobre el mantenimiento de los datos por el servicio[LOPDGDD-art-94 §3].
> 
> Es importante saber que este derecho no se aplica a los datos que personas físicas hayan compartido en el ejercicio de actividades personales o domésticas[LOPDGDD-art-94 §4]. Además, si los datos fueron facilitados durante tu minoría de edad, el prestador debe suprimirlos sin demora tras tu solicitud, sin necesidad de cumplir con los requisitos de los datos facilitados por terceros[LOPDGDD-art-94 §5].
> 
> Por su parte, el Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la conservación de esos datos infringe la normativa[RGPD-cons-65 §1]. Este derecho incluye la supresión si ya no son necesarios para los fines originales, si retiras el consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. No obstante, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público en salud o para fines de investigación y archivo[RGPD-cons-65 §1].
> 
> Los textos proporcionados no mencionan específicamente el procedimiento para solicitar la eliminación de resultados en buscadores como Google, pero sí establecen los derechos de supresión en redes sociales y servicios equivalentes.

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 18.7 s

> El encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable del tratamiento[LOPDGDD-art-33 §6].
> 
> Por otro lado, si existe una obligación legal para mantener los datos, estos no deben destruirse y deben ser devueltos al responsable, quien se encargará de garantizar su conservación mientras esa obligación legal continúe vigente[LOPDGDD-art-33 §5].
> 
> Finalmente, el responsable del tratamiento es quien debe decidir si, al terminar los servicios del encargado, los datos deben ser destruidos, devueltos o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
