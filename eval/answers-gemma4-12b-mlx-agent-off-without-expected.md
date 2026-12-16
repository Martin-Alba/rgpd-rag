# Answer evaluation: `gemma4:12b-mlx`

Provider `openai-compatible` · 32 questions · 6 context articles · context check on · agent `off` · **expected articles hidden (search and agent)**. Generated with `rgpd-rag eval-answers --without-expected`.

| Metric | Value |
|---|---|
| Answers with an error | 0 |
| Answered / “not enough” | 9 / 23 |
| Answered with at least one citation | 100% |
| Valid / invented citations | 89 / 0 |
| **Expected article in the initial search (0)** | |
| · cites it | — |
| · “not enough” (false alarm) | — |
| **Expected article not in the initial search (32)** | |
| · recovered: cites it anyway (agent) | 0 |
| · “not enough” | 72% |
| · answered without it (may mislead) | 9 |
| Agent used / found a rule | 0 / 0 |
| Total time, median / max | 13.3 s / 54.8 s |
| Context check, median | 10.1 s |
| Agent, median | — |

## Answers

### ¿Qué cuenta como dato personal?

Expected: RGPD-art-4 · in the search: no · cited: no · **“not enough”** · 9.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Expected: RGPD-art-5 · in the search: no · cited: no · **“not enough”** · 7.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Expected: RGPD-art-6 · in the search: no · cited: no · 24.2 s

> El tratamiento de datos puede ser legal sin consentimiento cuando sea necesario para proteger un interés vital para la vida del interesado o de otra persona, siempre que no se pueda basar en otra base jurídica[RGPD-cons-46 §1]. Esto incluye situaciones de emergencia humanitaria, como el control de epidemias o catástrofes naturales[RGPD-cons-46 §1].
> 
> También es legal tratar datos cuando el tratamiento sea necesario para cumplir una misión de interés público, ejercer poderes públicos o por motivos de intereses legítimos del responsable o de un tercero[RGPD-cons-69 §1]. En estos casos, el responsable debe demostrar que sus intereses legítimos imperiosos prevalecen sobre los derechos del interesado, quien mantiene el derecho a oponerse[RGPD-cons-69 §1].
> 
> Existe una excepción para tratar categorías especiales de datos cuando lo establezca el Derecho de la Unión o de los Estados miembros y se den garantías adecuadas para proteger derechos fundamentales[RGPD-cons-52 §1]. Esto ocurre específicamente en ámbitos de interés público como la legislación laboral, la protección social, la seguridad y la salud pública (incluyendo la gestión de servicios sanitarios y la prevención de enfermedades transmisibles), así como para fines de investigación científica, histórica o estadística[RGPD-cons-52 §1]. También se permite excepcionalmente para la defensa de reclamaciones judiciales o administrativas[RGPD-cons-52 §1].
> 
> Finalmente, el tratamiento ulterior de datos es legal si es compatible con los fines de la recogida inicial[RGPD-cons-50 §1]. Para determinar esta compatibilidad, el responsable debe considerar la relación entre los fines, el contexto de recogida, las expectativas del interesado, la naturaleza de los datos y las garantías existentes[RGPD-cons-50 §1]. No obstante, si el tratamiento se basa en el Derecho de la Unión o de los Estados miembros como medida necesaria en una sociedad democrática para objetivos de interés público general, el responsable puede tratar los datos independientemente de la compatibilidad de los fines, siempre que se informe al interesado y se respeten sus derechos[RGPD-cons-50 §2]. El tratamiento de datos para identificar actos delictivos o amenazas a la seguridad pública se considera interés legítimo del responsable, salvo que exista una obligación de secreto legal o profesional[RGPD-cons-50 §2].
> 
> Los apartados proporcionados no mencionan casos específicos de tratamiento sin consentimiento fuera de los ya explicados (interés vital, interés público, interés legítimo, compatibilidad de fines y excepciones legales para categorías especiales).

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Expected: RGPD-art-7 · in the search: no · cited: no · **“not enough”** · 10.1 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puede una app guardar datos de salud de sus usuarios?

Expected: RGPD-art-9, LOPDGDD-art-9 · in the search: no · cited: no · **“not enough”** · 15.1 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica si el tratamiento de datos de salud por parte de una aplicación es legalmente permitido o bajo qué condiciones específicas debe realizarse. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Expected: RGPD-art-13, LOPDGDD-art-11 · in the search: no · cited: no · **“not enough”** · 9.0 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Expected: RGPD-art-12 · in the search: no · cited: no · **“not enough”** · 16.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Expected: RGPD-art-17, LOPDGDD-art-15 · in the search: no · cited: no · 41.7 s

> Puedes solicitar la supresión de tus datos personales en ciertos contextos específicos, como en redes sociales o servicios de la sociedad de la información. Tienes derecho a que se borren los datos que tú mismo hayas facilitado para su publicación[LOPDGDD-art-94 §1]. También puedes pedir que se eliminen datos que terceros hayan publicado sobre ti si estos son inadecuados, inexactos, no pertinentes, excesivos o si han perdido vigencia por el paso del tiempo[LOPDGDD-art-94 §2]. En estos casos, se valorará el propósito original del tratamiento, el tiempo transcurrido y el interés público de la información[LOPDGDD-art-94 §2].
> 
> Si demuestras que tus derechos personales prevalecen sobre el mantenimiento de esos datos por parte del servicio, también puedes exigir su supresión[LOPDGDD-art-94 §3]. No obstante, este derecho no se aplica a los datos que personas físicas hayan compartido en el ejercicio de actividades personales o domésticas[LOPDGDD-art-94 §4]. Además, si los datos fueron facilitados durante tu minoría de edad, el prestador debe borrarlos sin demora y sin necesidad de cumplir con los requisitos de relevancia mencionados anteriormente[LOPDGDD-art-94 §5].
> 
> En el ámbito de los motores de búsqueda, tienes derecho a que se eliminen de los resultados de búsqueda por tu nombre los enlaces que contengan información inadecuada, inexacta, no pertinente, excesiva o desactualizada[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información en el sitio web original es legalmente válida y no ha sido borrada[LOPDGDD-art-93 §3]. Es importante aclarar que ejercer este derecho no impide que la información siga siendo accesible si se utiliza un criterio de búsqueda distinto a tu nombre[LOPDGDD-art-93 §4].
> 
> Por otro lado, el Reglamento General de Protección de Datos (RGPD) establece que tienes derecho al olvido si la conservación de tus datos infringe la normativa[RGPD-cons-65 §1]. Esto incluye el derecho a que se supriman tus datos si ya no son necesarios para los fines originales, si retiras tu consentimiento o si te opones al tratamiento[RGPD-cons-65 §1]. El RGPD aclara que este derecho es especialmente relevante cuando diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, aunque ya no seas niño[RGPD-cons-65 §1]. Sin embargo, la retención de datos puede ser legal si es necesaria para la libertad de expresión, cumplimiento de obligaciones legales, fines de archivo en interés público, investigación científica o defensa de reclamaciones[RGPD-cons-65 §1].
> 
> Finalmente, el RGPD refuerza este derecho en internet indicando que el responsable del tratamiento debe informar a otros responsables que traten tus datos para que estos supriman cualquier enlace o copia de la información[RGPD-cons-66 §1]. También tienes un derecho de oposición general para que dejen de tratar tus datos si se basan en ciertos intereses legítimos o para la elaboración de perfiles[RGPD-art-21 §1], y un derecho absoluto a oponerte al tratamiento de tus datos para fines de mercadotecnia directa[RGPD-art-21 §2][RGPD-art-21 §3].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Expected: RGPD-art-20, LOPDGDD-art-17 · in the search: no · cited: no · **“not enough”** · 11.8 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Expected: RGPD-art-22 · in the search: no · cited: no · **“not enough”** · 15.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Expected: RGPD-art-25 · in the search: no · cited: no · **“not enough”** · 6.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Expected: RGPD-art-28, LOPDGDD-art-33 · in the search: no · cited: no · **“not enough”** · 7.8 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifican las obligaciones contractuales concretas que debe incluir el contrato entre responsable y encargado del tratamiento. Revisa los artículos recuperados o reformula la pregunta.

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Expected: RGPD-art-30, LOPDGDD-art-31 · in the search: no · cited: no · **“not enough”** · 5.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Expected: RGPD-art-33 · in the search: no · cited: no · 28.0 s

> Si se ha producido una violación de la seguridad de los datos personales, el responsable del tratamiento debe notificar la brecha a la autoridad de control competente[RGPD-cons-85 §1]. Esta notificación debe realizarse sin dilación indebida y, si es posible, como máximo en un plazo de 72 horas tras haber tenido conocimiento del incidente[RGPD-cons-85 §1]. Si no es posible cumplir este plazo, se debe indicar el motivo de la demora y la información puede entregarse por fases[RGPD-cons-85 §1].
> 
> Además, si la violación de seguridad puede suponer un alto riesgo para los derechos y libertades de las personas físicas, el responsable debe comunicar la brecha al interesado sin dilación indebida[RGPD-cons-86 §1][RGPD-art-34 §1]. Esta comunicación debe hacerse lo antes posible y en colaboración con la autoridad de control[RGPD-cons-86 §1]. La notificación al interesado debe explicar de forma clara y sencilla qué ha ocurrido y qué medidas se están tomando para mitigar los efectos negativos[RGPD-cons-86 §1][RGPD-art-34 §2].
> 
> No será necesario comunicar la violación al interesado si se han tomado medidas de protección técnicas y organizativas adecuadas (como el cifrado) que hagan los datos ininteligibles para terceros[RGPD-art-34 §4], si se han tomado medidas posteriores que eliminen la probabilidad de que se produzca el riesgo[RGPD-art-34 §5], o si la comunicación individual supusiera un esfuerzo desproporcionado, en cuyo caso se podrá optar por una comunicación pública[RGPD-art-34 §6].
> 
> Para determinar si se ha producido la violación y gestionar estas notificaciones, se debe verificar que se han aplicado las medidas de protección y organización adecuadas[RGPD-cons-87 §1].

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Expected: RGPD-art-34 · in the search: no · cited: no · **“not enough”** · 9.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Expected: RGPD-art-35 · in the search: no · cited: no · **“not enough”** · 7.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué empresas están obligadas a tener un DPO?

Expected: RGPD-art-37, LOPDGDD-art-34 · in the search: no · cited: no · **“not enough”** · 9.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ningún apartado que mencione la obligación de designar un Delegado de Protección de Datos (DPO). Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Expected: RGPD-art-44, RGPD-art-45, RGPD-art-46 · in the search: no · cited: no · **“not enough”** · 6.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Expected: RGPD-art-83 · in the search: no · cited: no · **“not enough”** · 13.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el texto no indica las cuantías económicas específicas de las multas, solo menciona que las infracciones son muy graves y se basan en el artículo 83 del Reglamento (UE) 2016/679, el cual no está incluido en los apartados proporcionados. Revisa los artículos recuperados o reformula la pregunta.

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Expected: RGPD-art-82 · in the search: no · cited: no · **“not enough”** · 9.8 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica el procedimiento ni la obligación legal de indemnización por daños ante una filtración de datos. Revisa los artículos recuperados o reformula la pregunta.

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Expected: LOPDGDD-art-7, RGPD-art-8 · in the search: no · cited: no · **“not enough”** · 14.1 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: la ley no establece una edad específica de mayoría de edad para el consentimiento independiente en redes sociales. Revisa los artículos recuperados o reformula la pregunta.

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Expected: LOPDGDD-art-87 · in the search: no · cited: no · **“not enough”** · 8.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que mencione específicamente el tratamiento de correos electrónicos o el contenido de las comunicaciones de los trabajadores. Revisa los artículos recuperados o reformula la pregunta.

### ¿Es legal poner cámaras para vigilar a los empleados?

Expected: LOPDGDD-art-89 · in the search: no · cited: no · 26.4 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumpla con la finalidad de preservar la seguridad de las personas, de los bienes y de las instalaciones[LOPDGDD-art-22 §1]. El tratamiento de estos datos por parte del empleador se somete específicamente a lo establecido en el artículo 89 de la ley orgánica[LOPDGDD-art-22 §12].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, especialmente para la gestión del trabajo, la salud y seguridad, y la protección de bienes de empleados o clientes[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los derechos fundamentales, con especial atención a la transparencia[RGPD-art-88 §2].
> 
> La ley española concreta y adapta estas posibilidades permitiendo que el empleador acceda a los contenidos de los dispositivos digitales para controlar el cumplimiento de las obligaciones laborales y garantizar la integridad de los equipos[LOPDGDD-art-87 §2]. Sin embargo, el empleador debe establecer criterios de uso que respeten la intimidad de los trabajadores, con la participación de sus representantes[LOPDGDD-art-87 §3], e informarles claramente sobre dichos criterios[LOPDGDD-art-87 §5].
> 
> Además, los trabajadores tienen derecho a la intimidad frente al uso de dispositivos de videovigilancia[LOPDGDD-df-13 §3]. Si el empleador desea acceder a dispositivos que se usen para fines privados, debe especificar con precisión los usos autorizados y establecer garantías para preservar la intimidad, como determinar los períodos en que se pueden usar para fines personales[LOPDGDD-art-87 §4].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Expected: LOPDGDD-art-88 · in the search: no · cited: no · **“not enough”** · 13.0 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que regule el derecho a la desconexión o la obligación de responder mensajes fuera del horario laboral. Revisa los artículos recuperados o reformula la pregunta.

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Expected: LOPDGDD-art-3 · in the search: no · cited: no · 28.7 s

> Sí, puedes solicitar el acceso a los contenidos y decidir sobre su mantenimiento o eliminación, siempre que seas una persona vinculada al fallecido por razones familiares o de hecho, o seas su heredero[LOPDGDD-art-96 §2]. Estas personas pueden dirigirse a los prestadores de servicios para dar instrucciones sobre el uso, destino o supresión de los datos[LOPDGDD-art-96 §2].
> 
> Sin embargo, existen límites: no podrás acceder ni solicitar cambios si la persona fallecida lo prohibió expresamente o si una ley así lo establece, aunque esto no quita a los herederos el derecho a acceder al caudal relicto[LOPDGDD-art-96 §3]. Además, si el fallecido dejó instrucciones específicas sobre qué hacer con sus perfiles en redes sociales o servicios similares, estas deben respetarse[LOPDGDD-art-96 §7].
> 
> Si el fallecido era menor de edad, estas facultades también pueden ser ejercidas por sus representantes legales o por el Ministerio Fiscal[LOPDGDD-art-96 §5]. En el caso de personas con discapacidad, también pueden ejercer estas funciones quienes hayan sido designados para funciones de apoyo[LOPDGDD-art-96 §6].
> 
> Si solicitas la eliminación del perfil, el responsable del servicio debe proceder a su supresión sin dilación[LOPDGDD-art-96 §8]. El procedimiento para acreditar la validez de estos mandatos se establecerá mediante real decreto[LOPDGDD-art-96 §9] y, si la comunidad autónoma tiene derecho civil, foral o especial propio, se aplicará la normativa de dicha comunidad[LOPDGDD-art-96 §10].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Expected: LOPDGDD-art-90 · in the search: no · cited: no · **“not enough”** · 9.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que regule el uso de GPS, el seguimiento de vehículos o el control de la ubicación de los trabajadores. Revisa los artículos recuperados o reformula la pregunta.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Expected: LOPDGDD-art-22 · in the search: no · cited: no · **“not enough”** · 16.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el texto no establece un plazo de conservación para las grabaciones de videovigilancia, solo menciona que la grabación de sonidos debe suprimirse según el artículo 22.3 de la LOPDGDD. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Expected: LOPDGDD-art-23 · in the search: no · cited: no · 29.0 s

> Usted tiene derecho a oponerse en cualquier momento a que sus datos personales sean tratados para fines de mercadotecnia directa[RGPD-art-21 §2]. Este derecho incluye la posibilidad de oponerse a la elaboración de perfiles siempre que estos estén relacionados con dicha publicidad[RGPD-cons-70 §1][RGPD-art-21 §2].
> 
> Cuando usted ejerza este derecho de oposición, la empresa está obligada a dejar de tratar sus datos para esos fines específicos[RGPD-art-21 §3]. Además, el responsable del tratamiento debe informarle sobre este derecho de manera clara y destacada en el momento de la primera comunicación con usted[RGPD-art-21 §4].
> 
> Si desea que se eliminen sus datos por completo, el Reglamento establece el derecho de supresión o "derecho al olvido"[RGPD-cons-65 §1]. Usted puede solicitar que se borren sus datos si ya no son necesarios para los fines originales, si retira su consentimiento o si se opone al tratamiento[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3][RGPD-art-17 §4].
> 
> En el caso específico de búsquedas en internet, la normativa española añade que usted tiene derecho a que los motores de búsqueda eliminen de sus resultados los enlaces que contengan información suya cuando esta sea inadecuada, inexacta, no pertinente, excesiva o haya perdido relevancia por el paso del tiempo[LOPDGDD-art-93 §1]. Este derecho se mantiene incluso si la información sigue siendo legalmente visible en la página web original[LOPDGDD-art-93 §3].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Expected: LOPDGDD-art-24 · in the search: no · cited: no · **“not enough”** · 14.2 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ningún apartado que mencione canales de denuncias ni el tratamiento de datos de denunciantes. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Expected: LOPDGDD-art-72 · in the search: no · cited: no · 54.8 s

> El plazo para sancionar una infracción depende del importe de la multa que se imponga, ya que la ley establece tres categorías distintas según la cuantía[LOPDGDD-art-78 §1].
> 
> Si la sanción es igual o inferior a 40.000 euros, el plazo de prescripción es de un año[LOPDGDD-art-78 §2]. Para sanciones que se sitúen entre los 40.001 y 300.000 euros, el plazo es de dos años[LOPDGDD-art-78 §3]. Finalmente, si la sanción supera los 300.000 euros, el plazo de prescripción es de tres años[LOPDGDD-art-78 §4].
> 
> Este tiempo empieza a contar desde el día siguiente a que la resolución sea ejecutable o haya pasado el plazo para presentar un recurso[LOPDGDD-art-78 §5]. Además, el plazo se interrumpe si se inicia el procedimiento de ejecución con conocimiento del interesado[LOPDGDD-art-78 §6].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Expected: LOPDGDD-art-93, RGPD-art-17 · in the search: no · cited: no · 28.4 s

> Tienes derecho a solicitar que se supriman los datos personales que hayas facilitado para su publicación en servicios de redes sociales y servicios de la sociedad de la información equivalentes[LOPDGDD-art-94 §1].
> 
> Si los datos fueron facilitados por terceros, también puedes pedir su supresión cuando sean inadecuados, inexactos, no pertinentes, no actualizados o excesivos, teniendo en cuenta el tiempo transcurrido y el interés público de la información[LOPDGDD-art-94 §2]. Asimismo, puedes solicitar la supresión si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos por el servicio[LOPDGDD-art-94 §3].
> 
> El Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la retención de esos datos infringe la normativa[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, incluso si ya no eres menor[RGPD-cons-65 §1]. No obstante, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal o por razones de interés público en salud pública o investigación[RGPD-cons-65 §1].
> 
> Si la noticia que aparece en la búsqueda se refiere a actuaciones policiales o judiciales que han sido modificadas en tu beneficio por decisiones judiciales posteriores, puedes solicitar que se incluya un aviso de actualización visible junto a la noticia[LOPDGDD-art-86 §1][LOPDGDD-art-86 §2].
> 
> Los textos proporcionados no indican específicamente cómo proceder con los resultados de búsqueda de Google (como motor de búsqueda), pero sí establecen los derechos de supresión y actualización en redes sociales y medios de comunicación digitales[LOPDGDD-art-94 §1][LOPDGDD-art-86 §1].

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Expected: LOPDGDD-art-32 · in the search: no · cited: no · 18.8 s

> El encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable del tratamiento[LOPDGDD-art-33 §6].
> 
> Por otro lado, si existe una obligación legal para mantener los datos, estos no deben destruirse y deben ser devueltos al responsable, quien se encargará de garantizar su conservación mientras esa obligación legal continúe vigente[LOPDGDD-art-33 §5].
> 
> Finalmente, el responsable del tratamiento es quien debe decidir si, al terminar los servicios del encargado, los datos deben ser destruidos, devueltos o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
