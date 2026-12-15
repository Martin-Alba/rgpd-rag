# Evaluación de la generación: `gemma4:12b-mlx`

Proveedor `openai-compatible` · 32 preguntas · 6 artículos de contexto · comprobación previa activada · agente `off` · **artículos esperados ocultos (búsqueda y agente)**. Generado con `rgpd-rag eval-answers --sin-esperado`.

| Métrica | Valor |
|---|---|
| Respuestas con error | 0 |
| Respondidas / «no basta» | 8 / 24 |
| Respondidas con al menos una cita | 100% |
| Citas válidas / inventadas | 79 / 0 |
| **Con el artículo esperado en la búsqueda inicial (0)** | |
| · lo cita | — |
| · «no basta» (falsa alarma) | — |
| **Sin el artículo esperado en la búsqueda inicial (32)** | |
| · recuperada: lo cita igualmente (agente) | 0 |
| · «no basta» | 75% |
| · respondida sin él (puede engañar) | 8 |
| Agente usado / encontró regla | 0 / 0 |
| Tiempo total, mediana / máximo | 12.4 s / 56.1 s |
| Comprobación, mediana | 10.1 s |
| Agente, mediana | — |

## Respuestas

### ¿Qué cuenta como dato personal?

Esperados: RGPD-art-4 · en la búsqueda: no · citado: no · **«no basta»** · 10.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué principios tiene que respetar cualquier empresa que trate datos?

Esperados: RGPD-art-5 · en la búsqueda: no · citado: no · **«no basta»** · 7.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿En qué casos es legal tratar datos de alguien sin pedirle permiso?

Esperados: RGPD-art-6 · en la búsqueda: no · citado: no · 23.3 s

> El tratamiento de datos puede ser legal sin consentimiento cuando sea necesario para proteger un interés vital para la vida del interesado o de otra persona física, siempre que no se pueda basar en otra base jurídica[RGPD-cons-46 §1]. Esto incluye situaciones de emergencia humanitaria, como el control de epidemias o catástrofes naturales[RGPD-cons-46 §1].
> 
> También es legal tratar datos cuando el tratamiento sea necesario para cumplir una misión de interés público, para el ejercicio de poderes públicos o por motivos de intereses legítimos del responsable o de un tercero[RGPD-cons-69 §1]. En estos casos, el responsable debe demostrar que sus intereses legítimos imperiosos prevalecen sobre los derechos del interesado, quien mantiene el derecho a oponerse[RGPD-cons-69 §1].
> 
> El tratamiento es lícito cuando se base en el Derecho de la Unión o de los Estados miembros para proteger categorías especiales de datos en interés público, como en el ámbito laboral, de protección social, seguridad, salud pública o investigación científica[RGPD-cons-52 §1]. También se permite excepcionalmente para la defensa de reclamaciones judiciales o administrativas[RGPD-cons-52 §1].
> 
> Finalmente, se puede tratar datos sin consentimiento si el nuevo uso es compatible con el fin original de la recogida[RGPD-cons-50 §1]. Para determinar esta compatibilidad, se deben considerar factores como la relación entre los fines, el contexto de la recogida, las expectativas del interesado y las garantías aplicadas[RGPD-cons-50 §1]. Además, el responsable puede tratar datos sin considerar la compatibilidad si el tratamiento se basa en el Derecho de la Unión o de los Estados miembros como medida necesaria para objetivos de interés público general[RGPD-cons-50 §2]. La comunicación de datos sobre actos delictivos o amenazas a la seguridad pública también se considera un interés legítimo del responsable, salvo que exista una obligación de secreto legal o profesional[RGPD-cons-50 §2].
> 
> Los textos proporcionados no indican casos específicos en los que no se requiera consentimiento por razones de seguridad jurídica o técnica, más allá de las bases legales ya mencionadas.

### Si un usuario acepta y luego cambia de idea, ¿puede echarse atrás?

Esperados: RGPD-art-7 · en la búsqueda: no · citado: no · **«no basta»** · 10.2 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puede una app guardar datos de salud de sus usuarios?

Esperados: RGPD-art-9, LOPDGDD-art-9 · en la búsqueda: no · citado: no · **«no basta»** · 15.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica la base jurídica ni las condiciones concretas para que una aplicación (como responsable del tratamiento) pueda tratar datos de salud, solo se describen las finalidades y excepciones para autoridades o investigación. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué tengo que contar a un cliente en el momento de recoger sus datos?

Esperados: RGPD-art-13, LOPDGDD-art-11 · en la búsqueda: no · citado: no · **«no basta»** · 9.2 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto tiempo tiene una empresa para contestarme si le pido mis datos?

Esperados: RGPD-art-12 · en la búsqueda: no · citado: no · **«no basta»** · 16.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo exigir que borren toda la información que tienen sobre mí?

Esperados: RGPD-art-17, LOPDGDD-art-15 · en la búsqueda: no · citado: no · 45.9 s

> Puedes solicitar la supresión de tus datos personales en ciertos contextos, pero el alcance de esta petición depende de la situación específica.
> 
> En redes sociales y servicios similares, tienes derecho a que se borren los datos que tú mismo hayas facilitado para su publicación[LOPDGDD-art-94 §1]. También puedes pedir que se eliminen datos que terceros hayan publicado sobre ti si estos son inadecuados, inexactos, no pertinentes, excesivos o si han perdido vigencia por el paso del tiempo[LOPDGDD-art-94 §2]. En estos casos, se valorará el propósito original del tratamiento, el tiempo transcurrido y el interés público de la información[LOPDGDD-art-94 §2]. Si demuestras que tus derechos prevalecen sobre el mantenimiento de esos datos, la supresión debe procederse[LOPDGDD-art-94 §3]. No obstante, este derecho no se aplica a los datos facilitados por personas físicas en actividades personales o domésticas[LOPDGDD-art-94 §4]. Además, si los datos fueron facilitados durante tu minoría de edad, el prestador debe borrarlos sin demora y sin necesidad de cumplir los requisitos de los datos de terceros[LOPDGDD-art-94 §5].
> 
> En el ámbito de las búsquedas en Internet, tienes derecho a que los motores de búsqueda eliminen de sus listas de resultados los enlaces que contengan información tuya cuando esta sea inadecuada, inexacta, no pertinente, excesiva o haya quedado obsoleta[LOPDGDD-art-93 §1]. Al igual que en las redes sociales, esto aplica si tus derechos prevalecen sobre el mantenimiento de los enlaces[LOPDGDD-art-93 §2]. Es importante saber que este derecho se mantiene incluso si la información en la web original es legalmente válida y no ha sido borrada[LOPDGDD-art-93 §3]. Sin embargo, ejercer este derecho no impide que la información siga siendo accesible si se busca mediante otros criterios que no sean tu nombre[LOPDGDD-art-93 §4].
> 
> Por norma general, el Reglamento General de Protección de Datos establece que tienes derecho al "olvido" si la conservación de tus datos infringe la normativa o si ya no son necesarios para los fines para los que se recogieron[RGPD-cons-65 §1]. Esto incluye situaciones donde retiras el consentimiento o te opones al tratamiento. El Reglamento destaca que este derecho es especialmente relevante si diste tu consentimiento siendo niño y ahora quieres suprimir esos datos, aunque ya no seas menor[RGPD-cons-65 §1]. No obstante, la retención de datos puede ser legal si es necesaria para la libertad de expresión, cumplimiento de obligaciones legales, fines de archivo en interés público, investigación científica o defensa de reclamaciones[RGPD-cons-65 §1].
> 
> Para reforzar este derecho en internet, el Reglamento exige que el responsable que haya hecho públicos tus datos esté obligado a informar a otros responsables que traten esos datos para que supriman cualquier enlace o copia de los mismos[RGPD-cons-66 §1].
> 
> Por otro lado, tienes un derecho de oposición específico. Puedes oponerte en cualquier momento a que tus datos se traten por motivos relacionados con tu situación particular cuando se basen en el interés público o en la investigación de mercado[RGPD-art-21 §1]. Si el tratamiento es para mercadotecnia directa, tienes derecho a oponerte en todo momento y los datos deben dejar de tratarse para ese fin[RGPD-art-21 §2][RGPD-art-21 §3]. También puedes oponerte al tratamiento para fines de investigación científica o histórica, salvo que sea necesario para una misión de interés público[RGPD-art-21 §6].
> 
> Los apartados proporcionados no indican qué sucede si el responsable del tratamiento se niega a borrar los datos sin una justificación legal clara, aunque el RGPD menciona que la autoridad de control puede ordenar la supresión de datos si se incumplen las normas[RGPD-art-58 §15].

### Quiero cambiarme de compañía y llevarme mis datos, ¿me los tienen que dar?

Esperados: RGPD-art-20, LOPDGDD-art-17 · en la búsqueda: no · citado: no · **«no basta»** · 11.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Me pueden denegar un préstamo solo con lo que decida un algoritmo?

Esperados: RGPD-art-22, LOPDGDD-art-18 · en la búsqueda: no · citado: no · **«no basta»** · 15.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué significa pensar en la privacidad desde que se empieza a diseñar un producto?

Esperados: RGPD-art-25 · en la búsqueda: no · citado: no · **«no basta»** · 6.1 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato?

Esperados: RGPD-art-28, LOPDGDD-art-33 · en la búsqueda: no · citado: no · **«no basta»** · 7.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifican los requisitos mínimos ni las obligaciones contractuales que debe incluir un contrato entre un responsable y un encargado del tratamiento. Revisa los artículos recuperados o reformula la pregunta.

### ¿Tengo que llevar un registro de qué datos trato y para qué?

Esperados: RGPD-art-30, LOPDGDD-art-31 · en la búsqueda: no · citado: no · **«no basta»** · 5.2 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar y en cuánto tiempo?

Esperados: RGPD-art-33 · en la búsqueda: no · citado: no · **«no basta»** · 10.4 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### Tras una fuga de datos, ¿hay que avisar a las personas afectadas?

Esperados: RGPD-art-34 · en la búsqueda: no · citado: no · **«no basta»** · 9.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha?

Esperados: RGPD-art-35, LOPDGDD-art-28 · en la búsqueda: no · citado: no · **«no basta»** · 7.2 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Qué empresas están obligadas a tener un DPO?

Esperados: RGPD-art-37, LOPDGDD-art-34 · en la búsqueda: no · citado: no · **«no basta»** · 9.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ningún apartado que mencione la obligación de designar un Delegado de Protección de Datos (DPO) ni los criterios para su obligatoriedad. Revisa los artículos recuperados o reformula la pregunta.

### ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos?

Esperados: RGPD-art-44, RGPD-art-45, RGPD-art-46 · en la búsqueda: no · citado: no · **«no basta»** · 6.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: ninguno de los apartados encontrados fija la regla que responde a la pregunta. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuánto dinero puede costar una multa por incumplir la protección de datos?

Esperados: RGPD-art-83 · en la búsqueda: no · citado: no · **«no basta»** · 12.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el texto indica que las infracciones son muy graves y prescriben a los tres años, pero no especifica las cuantías económicas de las multas. Revisa los artículos recuperados o reformula la pregunta.

### Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar?

Esperados: RGPD-art-82 · en la búsqueda: no · citado: no · **«no basta»** · 9.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no se especifica el derecho a la indemnización ni el procedimiento para solicitarla en caso de daños por filtración de datos. Revisa los artículos recuperados o reformula la pregunta.

### ¿Con qué edad puede un chaval apuntarse a una red social sin permiso de sus padres en España?

Esperados: LOPDGDD-art-7, RGPD-art-8 · en la búsqueda: no · citado: no · **«no basta»** · 14.6 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el texto no establece una edad específica para el consentimiento independiente de los padres, solo menciona que los padres deben representar a los menores de catorce años. Revisa los artículos recuperados o reformula la pregunta.

### ¿Mi jefe puede leer los correos de mi cuenta del trabajo?

Esperados: LOPDGDD-art-87 · en la búsqueda: no · citado: no · **«no basta»** · 8.9 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que mencione específicamente el tratamiento de correos electrónicos o el contenido de las comunicaciones de los trabajadores. Revisa los artículos recuperados o reformula la pregunta.

### ¿Es legal poner cámaras para vigilar a los empleados?

Esperados: LOPDGDD-art-89 · en la búsqueda: no · citado: no · 26.1 s

> Es legal poner cámaras para vigilar a los empleados siempre que se cumpla con la finalidad de preservar la seguridad de las personas, de los bienes y de las instalaciones[LOPDGDD-art-22 §1]. El tratamiento de estos datos por parte del empleador se somete específicamente a lo dispuesto en el artículo 89 de la ley orgánica[LOPDGDD-art-22 §12].
> 
> El Reglamento General de Protección de Datos permite que los Estados miembros establezcan normas más específicas para proteger los derechos y libertades de los trabajadores en el ámbito laboral, especialmente para la gestión del trabajo, la salud y seguridad, y la protección de bienes de empleados o clientes[RGPD-art-88 §1]. Estas normas deben incluir medidas para preservar la dignidad humana y los intereses legítimos de los trabajadores, con especial atención a la transparencia[RGPD-art-88 §2].
> 
> La ley española concreta y adapta estas posibilidades permitiendo que el empleador acceda a los contenidos de los dispositivos digitales para controlar el cumplimiento de las obligaciones laborales y garantizar la integridad de los equipos[LOPDGDD-art-87 §2]. Sin embargo, el empleador debe establecer criterios de uso que respeten la intimidad de los trabajadores, con la participación de los representantes de los empleados[LOPDGDD-art-87 §3]. Si se permite el uso privado de dispositivos, deben especificarse con precisión los usos autorizados y las garantías para preservar la intimidad[LOPDGDD-art-87 §4].
> 
> Además, los trabajadores tienen derecho a la intimidad frente al uso de dispositivos de videovigilancia[LOPDGDD-df-13 §3]. El empleador debe informar de forma clara y expresa a los trabajadores sobre la existencia de estos sistemas[LOPDGDD-art-90 §2].

### ¿Me pueden obligar a contestar mensajes del trabajo fuera de mi horario?

Esperados: LOPDGDD-art-88 · en la búsqueda: no · citado: no · **«no basta»** · 13.3 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que regule el derecho a la desconexión o la obligación de responder mensajes fuera del horario laboral. Revisa los artículos recuperados o reformula la pregunta.

### Mi padre ha fallecido, ¿puedo pedir acceso a sus datos o que se borren?

Esperados: LOPDGDD-art-3 · en la búsqueda: no · citado: no · 31.0 s

> Las personas vinculadas al fallecido por razones familiares o de hecho, así como sus herederos, pueden dirigirse a los prestadores de servicios de la sociedad de la información para solicitar el acceso a los contenidos y dar instrucciones sobre su uso, destino o supresión[LOPDGDD-art-96 §2]. También puede solicitar el acceso el albaceas testamentario o la persona o institución que el fallecido haya designado expresamente para ello[LOPDGDD-art-96 §4]. En el caso de personas fallecidas menores de edad, estas facultades se extienden a sus representantes legales y al Ministerio Fiscal[LOPDGDD-art-96 §5]. Si la persona fallecida tenía una discapacidad, también pueden ejercer estas facultades quienes hayan sido designados para funciones de apoyo[LOPDGDD-art-96 §6].
> 
> Las personas legitimadas pueden decidir sobre el mantenimiento o la eliminación de los perfiles en redes sociales o servicios equivalentes, a menos que el fallecido hubiera dejado instrucciones específicas sobre esta cuestión, en cuyo caso se deben seguir sus indicaciones[LOPDGDD-art-96 §7]. Si se solicita la eliminación del perfil, el responsable del servicio debe proceder a su supresión sin demora[LOPDGDD-art-96 §8].
> 
> Sin embargo, existe una excepción: las personas mencionadas no podrán acceder a los contenidos ni solicitar su modificación o eliminación si la persona fallecida lo prohibió expresamente o si una ley así lo establece. No obstante, esta prohibición no impide que los herederos accedan a los contenidos que formen parte del caudal relicto[LOPDGDD-art-96 §3].
> 
> Los requisitos para acreditar la validez de estos mandatos e instrucciones se establecerán mediante un real decreto[LOPDGDD-art-96 §9]. Además, si el fallecimiento ocurre en una comunidad autónoma con derecho civil, foral o especial propio, se aplicará lo establecido por dicha comunidad en su ámbito de aplicación[LOPDGDD-art-96 §10].

### ¿Puede la empresa saber por GPS dónde está la furgoneta que conduzco?

Esperados: LOPDGDD-art-90 · en la búsqueda: no · citado: no · **«no basta»** · 10.0 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ninguna norma en los textos proporcionados que regule el seguimiento por GPS de vehículos o el tratamiento de datos de geolocalización. Revisa los artículos recuperados o reformula la pregunta.

### ¿Durante cuánto tiempo se pueden guardar las grabaciones de las cámaras de seguridad de un local?

Esperados: LOPDGDD-art-22 · en la búsqueda: no · citado: no · **«no basta»** · 16.7 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: el texto no establece un plazo de conservación para las grabaciones de videovigilancia, solo menciona que la grabación de sonidos debe suprimirse según el artículo 22.3 de la LOPDGDD. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cómo dejo de recibir publicidad de empresas con las que no tengo relación?

Esperados: LOPDGDD-art-23 · en la búsqueda: no · citado: no · 30.9 s

> Si los datos personales se utilizan para fines de mercadotecnia directa, usted tiene derecho a oponerse a ese tratamiento en cualquier momento[RGPD-cons-70 §1]. Este derecho incluye la posibilidad de oponerse a la elaboración de perfiles que estén relacionadas con dicha publicidad, ya sea que se trate de un tratamiento inicial o de uno posterior[RGPD-cons-70 §1][RGPD-art-21 §2].
> 
> Cuando usted ejerza este derecho de oposición, la empresa debe dejar de tratar sus datos para esos fines específicos[RGPD-art-21 §3]. El responsable del tratamiento solo podría continuar si demuestra que existen motivos legítimos imperiosos que prevalezcan sobre sus derechos y libertades, o si es necesario para la defensa de reclamaciones[RGPD-art-21 §1].
> 
> Para que este derecho sea efectivo, la empresa debe informarle de manera explícita y clara sobre esta opción en el momento de la primera comunicación con usted[RGPD-art-21 §4]. Además, si utiliza servicios de la sociedad de la información, puede ejercer este derecho de oposición mediante medios automatizados que apliquen especificaciones técnicas[RGPD-art-21 §5].
> 
> Si desea que se supriman sus datos por completo porque ya no son necesarios para los fines originales, porque ha retirado su consentimiento o porque se opone al tratamiento, usted tiene derecho a solicitar la supresión sin demora[RGPD-art-17 §1][RGPD-art-17 §2][RGPD-art-17 §3][RGPD-art-17 §4]. No obstante, este derecho de supresión no se aplicará si el tratamiento es necesario para ejercer la libertad de expresión, cumplir una obligación legal o para fines de archivo en interés público[RGPD-art-17 §9][RGPD-art-17 §10][RGPD-art-17 §11][RGPD-art-17 §13].

### Trabajo con un canal de denuncias internas, ¿qué pasa con los datos de quien denuncia?

Esperados: LOPDGDD-art-24 · en la búsqueda: no · citado: no · **«no basta»** · 14.2 s

> Los artículos encontrados no bastan para responder con seguridad a esta pregunta. Falta: no hay ningún apartado que mencione canales de denuncias, denunciantes o el tratamiento de datos en este contexto específico. Revisa los artículos recuperados o reformula la pregunta.

### ¿Cuántos años tiene la Agencia para sancionar una infracción muy grave?

Esperados: LOPDGDD-art-72 · en la búsqueda: no · citado: no · 56.1 s

> Las infracciones que suponen una vulneración sustancial de los derechos de los interesados se consideran graves y prescriben a los dos años[LOPDGDD-art-73 §1].
> 
> Sin embargo, el plazo de prescripción de las sanciones depende del importe de la multa que se imponga: las sanciones por un importe superior a 300.000 euros prescriben a los tres años[LOPDGDD-art-78 §4]. Por el contrario, las sanciones por importe comprendido entre 40.001 y 300.000 euros prescriben a los dos años[LOPDGDD-art-78 §3], y las que sean iguales o inferiores a 40.000 euros prescriben en el plazo de un año[LOPDGDD-art-78 §2].
> 
> El plazo de prescripción comenzará a contar desde el día siguiente a aquel en que la resolución por la que se impone la sanción sea ejecutable o haya pasado el plazo para recurrirla[LOPDGDD-art-78 §5]. Además, este plazo se interrumpirá si se inicia el procedimiento de ejecución con conocimiento del interesado[LOPDGDD-art-78 §6].

### Google muestra una noticia antigua sobre mí al buscar mi nombre, ¿puedo pedir que la quite?

Esperados: LOPDGDD-art-93, RGPD-art-17 · en la búsqueda: no · citado: no · 29.5 s

> Tienes derecho a solicitar que se supriman los datos personales que hayas facilitado para su publicación en servicios de redes sociales y servicios de la sociedad de la información equivalentes[LOPDGDD-art-94 §1].
> 
> Si los datos fueron facilitados por terceros, también puedes pedir su supresión cuando sean inadecuados, inexactos, no pertinentes, no actualizados o excesivos, o cuando hayan dejado de serlo por el paso del tiempo, teniendo en cuenta el propósito del tratamiento y el interés público[LOPDGDD-art-94 §2]. En estos casos, se debe valorar si tus derechos prevalecen sobre el mantenimiento de los datos por el servicio[LOPDGDD-art-94 §3].
> 
> El Reglamento General de Protección de Datos establece que tienes derecho a la rectificación y al "derecho al olvido" si la conservación de esos datos infringe la normativa[RGPD-cons-65 §1]. Este derecho es especialmente relevante si diste tu consentimiento siendo menor de edad y ahora quieres suprimir esos datos, aunque ya no seas menor[RGPD-cons-65 §1]. No obstante, la retención de datos puede ser legal si es necesaria para la libertad de expresión, el cumplimiento de una obligación legal, el interés público o fines de investigación[RGPD-cons-65 §1].
> 
> Si la noticia que aparece en el buscador se refiere a una actuación policial o judicial que ha cambiado a tu favor por una decisión judicial posterior, tienes derecho a solicitar que el medio de comunicación digital incluya un aviso de actualización visible junto a la noticia original[LOPDGDD-art-86 §1][LOPDGDD-art-86 §2].
> 
> Los textos proporcionados no indican específicamente cómo proceder con los resultados de búsqueda de Google, pero sí establecen los derechos de supresión y actualización en redes sociales y medios digitales.

### Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma?

Esperados: LOPDGDD-art-32 · en la búsqueda: no · citado: no · 19.3 s

> El encargado del tratamiento puede conservar los datos de forma bloqueada mientras puedan derivarse responsabilidades de su relación con el responsable del tratamiento[LOPDGDD-art-33 §6].
> 
> Por otro lado, si existe una obligación legal para mantener los datos, estos no deben destruirse y deben ser devueltos al responsable, quien se encargará de garantizar su conservación mientras esa obligación legal continúe vigente[LOPDGDD-art-33 §5].
> 
> Finalmente, el responsable del tratamiento es quien debe decidir si, al terminar los servicios del encargado, los datos deben ser destruidos, devueltos o entregados a un nuevo encargado[LOPDGDD-art-33 §4].
