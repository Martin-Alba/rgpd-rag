# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `off` · **expected articles hidden (search and agent)**. Generated with `rgpd-rag eval-answers --without-expected`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Refused by the model | 0 |
| Answered / “not enough” | 8 / 24 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 76 / 0 |
| **Expected article in the initial search (0)** | |
| · cites it | — |
| · “not enough” (false alarm) | — |
| **Expected article not in the initial search (32)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 75% |
| · answered without it (may mislead) | 8 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 13.1 s / 53.6 s |
| Context check, median | 10.0 s |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: no · cited: no · **“not enough”** · 9.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: no · cited: no · **“not enough”** · 7.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · **“not enough”** · 22.6 s

Initial answer discarded: it only cited recitals.

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: la respuesta solo se apoyaba en considerandos. Revisa los artículos recuperados o reformula la pregunta.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: no · cited: no · **“not enough”** · 10.0 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 15.2 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica si el tratamiento de datos de salud por parte de una aplicación es legalmente permitido o bajo qué condiciones específicas debe realizarse. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: no · cited: no · **“not enough”** · 9.0 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: no · cited: no · **“not enough”** · 16.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: no · cited: no · 43.3 s

> Puedes solicitar la supresión de tus datos personales en ciertos contextos específicos, pero no siempre de forma absoluta o automática para cualquier tipo de información.
> 
> En redes sociales y servicios de la sociedad de la información, tienes derecho a que se borren los datos que tú mismo hayas facilitado con una simple solicitud[LOPDGDD-art-94 §1]. Si los datos fueron publicados por terceros, puedes pedir su supresión si son inadecuados, inexactos, no pertinentes, excesivos o si han perdido vigencia por el paso del tiempo, considerando el interés público y la finalidad original[LOPDGDD-art-94 §2]. También puedes exigir su borrado si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos[LOPDGDD-art-94 §3]. No obstante, este derecho no se aplica a los datos compartidos por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4]. Además, si los datos se facilitaron durante tu minoría de edad, el prestador debe borrarlos sin demora y sin necesidad de cumplir los requisitos de los datos de terceros[LOPDGDD-art-94 §5].
> 
> En cuanto a los motores de búsqueda, tienes derecho a que eliminen de los resultados de búsqueda por tu nombre los enlaces que contengan información inadecuada, inexacta, no pertinente, excesiva o desactualizada[LOPDGDD-art-93 §1]. Al igual que en redes sociales, esto aplica si tus derechos prevalecen sobre el mantenimiento de los enlaces[LOPDGDD-art-93 §2]. Es importante saber que este derecho se mantiene incluso si la información en la web original es legalmente válida[LOPDGDD-art-93 §3], y el ejercicio de este derecho no impide que se te vea si se usan otros criterios de búsqueda que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> El Reglamento General de Protección de Datos (RGPD) establece que tienes derecho al olvido si la retención de tus datos infringe la normativa o si ya no son necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, aunque puedes ejercerlo incluso después de ser adulto[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede ser legal si es necesaria para la libertad de expresión, cumplimiento de obligaciones legales, fines de archivo en interés público, investigación científica o defensa de reclamaciones[RGPD-cons-65 §1].
> 
> Para reforzar este derecho en internet, el RGPD obliga a que el responsable que haya hecho públicos tus datos informe a otros responsables que traten esos mismos datos para que supriman cualquier enlace o copia de los mismos[RGPD-cons-66 §1].
> 
> Por otro lado, tienes un derecho de oposición específico. Puedes oponerte en cualquier momento a que tus datos se traten por motivos relacionados con tu situación particular cuando se basen en el consentimiento o en el interés legítimo (salvo que existan motivos legales imperiosos o para defensa de reclamaciones)[RGPD-art-21 §1]. Si el tratamiento es para mercadotecnia directa, tienes derecho a oponerte en todo momento y los datos deben dejar de tratarse para ese fin[RGPD-art-21 §2][RGPD-art-21 §3]. También puedes oponerte al tratamiento para fines de investigación científica, histórica o estadística, salvo que sea necesario para una misión de interés público[RGPD-art-21 §6]. En servicios de la sociedad de la información, puedes ejercer este derecho de oposición mediante medios automatizados[RGPD-art-21 §5].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: no · cited: no · **“not enough”** · 11.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: no · cited: no · **“not enough”** · 15.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: no · cited: no · **“not enough”** · 6.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: no · cited: no · **“not enough”** · 7.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifican los requisitos mínimos o las obligaciones contractuales que debe incluir el contrato entre un responsable y un encargado del tratamiento. Revisa los artículos recuperados o reformula la pregunta.

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: no · cited: no · **“not enough”** · 5.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: no · cited: no · 27.8 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-cons-85 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del incidente[RGPD-cons-85 §1]. Si no es posible cumplir con este plazo, se debe indicar el motivo de la demora y facilitar la información por fases[RGPD-cons-85 §1].
> 
> Además, si la violación de la seguridad de los datos personales puede suponer un alto riesgo para los derechos y libertades de las personas físicas, el responsable debe comunicarlo también al interesado sin dilación indebida[RGPD-art-34 §1][RGPD-cons-86 §1]. Esta comunicación debe hacerse lo antes posible y en cooperación con la autoridad de control[RGPD-cons-86 §1]. La notificación al interesado debe explicar de forma clara y sencilla qué ha ocurrido y qué medidas se han tomado para mitigar los efectos negativos[RGPD-art-34 §2][RGPD-cons-86 §1].
> 
> No será necesario comunicar la violación al interesado si se han aplicado medidas de protección adecuadas que hagan los datos ininteligibles, como el cifrado, o si se han tomado medidas posteriores que eliminen el riesgo[RGPD-art-34 §4][RGPD-art-34 §5]. También se puede omitir la comunicación si esta supusiera un esfuerzo desproporcionado, en cuyo caso se deberá optar por una comunicación pública o medida equivalente[RGPD-art-34 §6].
> 
> Para determinar si se ha producido la violación y cumplir con estos plazos, es necesario verificar que se han aplicado las medidas de protección tecnológicas y organizativas adecuadas[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: no · cited: no · **“not enough”** · 9.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: no · cited: no · **“not enough”** · 7.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: no · cited: no · **“not enough”** · 9.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ningún apartado que mencione la obligación de designar un Delegado de Protección de Datos (DPO) ni los criterios para su obligatoriedad. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 6.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: no · cited: no · **“not enough”** · 13.0 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el texto menciona que las infracciones son muy graves y se basan en el artículo 83.5 del RGPD, pero no indica la cuantía económica de las multas. Revisa los artículos recuperados o reformula la pregunta.

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: no · cited: no · **“not enough”** · 9.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que establezca el derecho explícito a una indemnización o compensación económica por daños derivados de una filtración de datos. Revisa los artículos recuperados o reformula la pregunta.

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: no · cited: no · **“not enough”** · 14.2 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica una edad concreta para el consentimiento independiente de los menores en el texto proporcionado. Revisa los artículos recuperados o reformula la pregunta.

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: no · cited: no · **“not enough”** · 8.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que mencione específicamente el tratamiento de correos electrónicos o el contenido de las comunicaciones de los trabajadores. Revisa los artículos recuperados o reformula la pregunta.

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: no · cited: no · 26.0 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumpla con la finalidad de preservar la seguridad de las personas, de los bienes y de las instalaciones[LOPDGDD-art-22 §1]. El tratamiento de estos datos por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la ley orgánica[LOPDGDD-art-22 §12].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, especialmente para la gestión del trabajo, la salud y seguridad, y la protección de bienes de empleados o clientes[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los intereses legítimos de los trabajadores, con especial atención a la transparencia[RGPD-art-88 §2].
> 
> La ley española concreta y adapta estas posibilidades permitiendo que el empleador acceda a los contenidos de los dispositivos digitales solo para controlar el cumplimiento de las obligaciones laborales o estatutarias y para garantizar la integridad de los dispositivos[LOPDGDD-art-87 §2]. Para ello, el empleador debe establecer criterios de uso que respeten la intimidad de los trabajadores, contando con la participación de los representantes de los trabajadores en su elaboración[LOPDGDD-art-87 §3].
> 
> Además, los trabajadores tienen derecho a la intimidad frente al uso de dispositivos de videovigilancia[LOPDGDD-df-13 §3]. El empleador debe informar de forma clara y expresa a los trabajadores sobre la existencia y características de los dispositivos, así como sobre la posibilidad de ejercer sus derechos de acceso, rectificación, limitación y supresión[LOPDGDD-art-90 §2].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: no · cited: no · **“not enough”** · 13.1 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que regule el derecho a la desconexión o la obligatoriedad de responder mensajes fuera del horario laboral. Revisa los artículos recuperados o reformula la pregunta.

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: no · cited: no · 30.1 s

> Sí, puedes solicitar el acceso a los contenidos y decidir sobre su mantenimiento o eliminación si eres una de las personas vinculadas al fallecido por razones familiares o de hecho, o si eres su heredero[LOPDGDD-art-96 §2]. También puedes solicitar el acceso para cumplir con las instrucciones recibidas si eres el albaceas testamentario o la persona designada expresamente por él[LOPDGDD-art-96 §4]. En el caso de que el fallecido fuera menor de edad, estas facultades también pueden ejercerse por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-96 §5]. Si el fallecido tenía una discapacidad, estas facultades se extienden a quienes hayan sido designados para funciones de apoyo[LOPDGDD-art-96 §6].
> 
> Sin embargo, no podrás acceder a los contenidos ni solicitar su modificación o eliminación si la persona fallecida lo prohibió expresamente o si una ley así lo establece[LOPDGDD-art-96 §3]. En ese caso, la prohibición no afectará a tu derecho como heredero a acceder a los contenidos que formen parte del caudal relicto[LOPDGDD-art-96 §3].
> 
> Si tienes la legitimación para hacerlo, puedes decidir sobre la eliminación de los perfiles personales en redes sociales o servicios equivalentes, a menos que el fallecido hubiera dejado instrucciones específicas sobre esta circunstancia, en cuyo caso se deben seguir sus instrucciones[LOPDGDD-art-96 §7]. El responsable del servicio debe proceder sin demora a la eliminación del perfil cuando reciba esta solicitud[LOPDGDD-art-96 §8].
> 
> Ten en cuenta que el procedimiento para acreditar la validez de los mandatos e instrucciones se establecerá mediante un real decreto[LOPDGDD-art-96 §9]. Además, si la comunidad autónoma donde se produjo el fallecimiento tiene derecho civil, foral o especial propio, se aplicará lo establecido por dicha comunidad[LOPDGDD-art-96 §10].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: no · cited: no · **“not enough”** · 9.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que regule el seguimiento por GPS de vehículos o el tratamiento de datos de geolocalización de empleados. Revisa los artículos recuperados o reformula la pregunta.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: no · cited: no · **“not enough”** · 15.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el texto no establece un plazo máximo de conservación para las grabaciones de videovigilancia en el lugar de trabajo. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: no · cited: no · 28.6 s

> Usted tiene derecho a oponerse en cualquier momento a que sus datos personales sean tratados para fines de mercadotecnia directa[RGPD-art-21 §2]. Este derecho incluye la posibilidad de oponerse a la elaboración de perfiles siempre que estén relacionados con dicha publicidad[RGPD-cons-70 §1][RGPD-art-21 §2].
> 
> Cuando usted ejerza este derecho de oposición, la empresa está obligada a dejar de tratar sus datos para esos fines específicos[RGPD-art-21 §3]. Además, el responsable del tratamiento debe informarle de este derecho de manera clara y destacada en el momento de la primera comunicación con usted[RGPD-art-21 §4].
> 
> Si desea que se eliminen sus datos por completo, el Reglamento establece el derecho de supresión o "derecho al olvido"[RGPD-cons-65 §1]. Usted puede solicitar que se borren sus datos si ya no son necesarios para los fines originales, si retira su consentimiento o si se opone al tratamiento[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3][RGPD-art-17 §4].
> 
> En el caso específico de búsquedas en internet, la normativa española añade que usted tiene derecho a que los motores de búsqueda eliminen de sus resultados los enlaces que contengan información sobre usted cuando esta sea inadecuada, inexacta, no pertinente, excesiva o haya dejado de serlo por el paso del tiempo[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información sigue siendo legalmente visible en la página web original[LOPDGDD-art-93 §3].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: no · cited: no · **“not enough”** · 14.1 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ningún apartado que mencione canales de denuncias, denunciantes o el tratamiento de datos en este contexto específico. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: no · cited: no · 53.6 s

> El plazo para sancionar una infracción depende del importe de la multa que se imponga, no de la gravedad de la infracción en sí. Las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4].
> 
> Para las infracciones que se consideran graves, como las que suponen una vulneración sustancial de los derechos de los interesados, el plazo de prescripción es de dos años[LOPDGDD-art-73 §1].
> 
> El plazo de prescripción comienza a contar desde el día siguiente a que la resolución que impone la sanción sea ejecutable o haya pasado el plazo para recurrirla[LOPDGDD-art-78 §5]. Además, este plazo se interrumpe si se inicia el procedimiento de ejecución con conocimiento del interesado[LOPDGDD-art-78 §6].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: no · cited: no · 28.4 s

> Tienes derecho a solicitar la supresión de datos personales que hayas facilitado para su publicación en servicios de redes sociales y servicios de la sociedad de la información equivalentes[LOPDGDD-art-94 §1].
> 
> Si los datos fueron facilitados por terceros, también puedes pedir que se supriman si son inadecuados, inexactos, no pertinentes, no actualizados o excesivos, teniendo en cuenta el tiempo transcurrido y el interés público de la información[LOPDGDD-art-94 §2]. Asimismo, puedes solicitar la supresión si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos por el servicio[LOPDGDD-art-94 §3].
> 
> El Reglamento General de Protección de Datos establece que tienes derecho a que se rectifiquen tus datos y a un derecho al olvido si la retención de los datos infringe la normativa[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, incluso si ya no eres menor[RGPD-cons-65 §1]. No obstante, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal o por razones de interés público en salud pública o investigación[RGPD-cons-65 §1].
> 
> Si los datos fueron proporcionados por ti o por terceros durante tu minoría de edad, el prestador debe suprimirlos sin demora tras tu solicitud, sin necesidad de cumplir con los requisitos adicionales de los datos facilitados por terceros[LOPDGDD-art-94 §5].
> 
> Los textos proporcionados no mencionan específicamente el procedimiento para solicitar la actualización de noticias en medios de comunicación digitales cuando la información original no refleja tu situación actual por circunstancias posteriores[LOPDGDD-art-86 §1], aunque sí indican que puedes solicitar un aviso de actualización visible si la noticia te causa un perjuicio[LOPDGDD-art-86 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 18.6 s

> El encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable del tratamiento[LOPDGDD-art-33 §6].
> 
> Por otro lado, si existe una obligación legal que obligue a su conservación, los datos no deben ser destruidos y deben ser devueltos al responsable, quien se encargará de garantizar su conservación mientras esa obligación continúe vigente[LOPDGDD-art-33 §5].
> 
> Además, el responsable del tratamiento es quien debe decidir si, al finalizar los servicios del encargado, los datos deben ser destruidos, devueltos o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
