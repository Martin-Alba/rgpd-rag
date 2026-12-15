# Agente de búsqueda y servidor MCP

Documento de trabajo: decisiones, cómo funciona y resultados. Se actualiza a medida que avanza.

## Por qué

- La búsqueda semántica falla en ~1 de cada 8 preguntas (`eval/resultados.md`).
- La comprobación previa (`coverage.py`) ya detecta muchos de esos fallos, pero solo avisa: «los artículos no bastan».
- Un agente puede hacer lo que haría una persona: reformular la búsqueda en lenguaje jurídico o pedir directamente «el artículo 6 del RGPD».
- Además, «agentes» aparece en 5 de las 6 ofertas de IA a las que apunta el proyecto.

## Cómo funciona

```
pregunta → búsqueda semántica (6 artículos) → comprobación previa
   ├─ basta    → respuesta con citas (como antes; sin coste extra)
   └─ no basta → agente
                  herramientas: buscar(consulta) · leer(ids) · terminar(regla, articulos, falta)
                  máx. 6 pasos
                  ├─ terminar con una regla válida → respuesta con citas sobre lo que eligió
                  └─ sin regla o sin pasos         → «no bastan», con lo que falta
```

### Decisiones

- **El agente solo entra cuando la comprobación dice que no basta.** En el ~85 % de preguntas que la búsqueda resuelve, no se paga más tiempo ni más tokens. Con `AGENT=always` se usa siempre, para medirlo.
- **El agente investiga, no responde.**
  - Su trabajo termina eligiendo artículos con `terminar`.
  - La respuesta la redacta el mismo código de antes, con las mismas citas (nativas en Claude, etiquetas validadas en modelos locales).
  - Así el agente se puede evaluar igual que la búsqueda: ¿el artículo esperado está entre los que eligió?
- **`terminar` exige señalar la regla**, la etiqueta del apartado que responde. Se valida con las mismas normas que la comprobación previa:
  - tiene que estar en un artículo que el agente haya leído;
  - no puede ser un considerando.

  Un agente que dice «ya está» sin señalar la regla no cuenta como éxito.
- **Herramientas pocas y concretas.**
  - `buscar` devuelve solo títulos, para no llenar el contexto.
  - `leer` devuelve el texto con etiquetas, como máximo 4 artículos por llamada.
  - `leer` acepta ids (`RGPD-art-6`) y también formas sueltas (`RGPD art. 6`, `artículo 53 bis LOPDGDD`). Los modelos pequeños no siempre copian el formato exacto.
- **Bucle escrito a mano, no el *tool runner* del SDK.**
  - Tiene que funcionar igual con Claude (`tool_use`/`tool_result`) y con servidores compatibles con OpenAI (`tool_calls`/`role: tool`).
  - Necesita un tope de pasos y una herramienta final.
  - Cada proveedor implementa una sesión mínima (`AgentSession`): enviar, recibir llamadas a herramientas y devolver resultados.
- **Tope de texto leído: 24.000 caracteres por investigación** (unos 7.000 tokens).
  - Los servidores locales recortan **en silencio** lo que pasa de su contexto (Ollama: 16.384 tokens con Gemma). El modelo perdería el principio de la conversación, incluida la pregunta, sin que nadie se enterase.
  - Al llegar al tope, `leer` no añade más texto y pide elegir entre lo leído.
  - Releer un artículo no repite su texto: se indica que ya está más arriba.
- **Cada paso queda registrado** (herramienta, argumentos, resultado resumido). Se muestra en la web y en los informes de evaluación, para poder ver por qué el agente llegó a donde llegó.

## Servidor MCP

Expone `buscar` y `leer` (las mismas funciones que usa el agente) por MCP (stdio). Así cualquier cliente MCP, como Claude Desktop o Claude Code, puede consultar el RGPD y la LOPDGDD con el texto oficial.

No expone «preguntar», porque el cliente ya es un modelo: le basta con las herramientas.

### Usarlo

Necesitas la base de datos en marcha (`docker compose up -d`) e indexada (`rgpd-rag index`).

```bash
# Claude Code
claude mcp add rgpd -- uv --directory /ruta/a/rgpd-rag run rgpd-rag mcp
```

```json
// Claude Desktop: claude_desktop_config.json
{
  "mcpServers": {
    "rgpd": {
      "command": "uv",
      "args": ["--directory", "/ruta/a/rgpd-rag", "run", "rgpd-rag", "mcp"]
    }
  }
}
```

### Detalles

- **SDK `mcp` 2.x (`MCPServer`).** En la 2.x, `FastMCP` pasó a llamarse `MCPServer`.
- **Herramientas de solo lectura** (`read_only_hint`): el cliente puede usar esa marca para no pedir confirmación.
- **Arranque y primera llamada:** la conexión a PostgreSQL y el modelo de embeddings se cargan en la primera llamada. El servidor conecta en unos 3 s, la primera búsqueda tarda unos 6 s (carga del modelo) y las siguientes son inmediatas.
- **Nada en stdout:** es el canal del protocolo. Los registros van a stderr.
- **Pruebas:** los tests conectan un cliente MCP real al servidor en el mismo proceso (`tests/test_mcp_server.py`). También se probó por stdio con la base de datos real.

## Evaluación

- **Contexto normal:** ¿cuántas preguntas que antes acababan en «no bastan» responde ahora el agente citando el artículo esperado? ¿Empeora alguna? ¿Cuánto tarda?
- **`--sin-esperado`:** los artículos esperados se quitan del contexto **y también de las herramientas del agente**. Lo correcto es que acabe en «no bastan». Mide si el agente se conforma con artículos que no responden.

## Resultados

`gemma4:12b-mlx` en Ollama, Mac M4 Pro de 24 GB, 32 preguntas. Las cinco ejecuciones del 15/12/2026 usan el mismo código, después de las correcciones del repaso, y la misma búsqueda inicial.

### Contexto normal

| | Sin comprobación | Comprobación | Comprobación + agente |
|---|---|---|---|
| El artículo llegó (28): lo cita | 28 | 28 | 28 |
| El artículo llegó (28): «no basta» por error | 0 | 0 | 0 |
| No llegó (4): **lo recupera** y lo cita | 0 | 0 | **3** |
| No llegó (4): avisa | 0 | 2 | 0 |
| No llegó (4): responde sin él | 4 | 2 | **1** |
| Citas inventadas (descartadas) | 1 de 311 | 0 de 279 | 0 de 304 |
| Tiempo por respuesta, mediana / máximo | 17 s / 31 s | 25 s / 59 s | 29 s / 72 s |

Lo que hizo el agente en los 3 casos recuperados (`eval/generacion-gemma4-12b-mlx.md`):

| Pregunta | Pasos | Regla |
|---|---|---|
| ¿Cuándo es legal tratar datos sin permiso? | la respuesta inicial solo citaba considerandos → se descarta → buscar «bases de legitimación tratamiento de datos» → leer | RGPD art. 6.1 (+ LOPDGDD art. 8) |
| ¿Puede una app guardar datos de salud? | buscar «categorías especiales de datos salud» → leer | RGPD art. 9 (+ LOPDGDD DA 17.ª) |
| ¿Puedo guardar datos de clientes en EE. UU.? | buscar «transferencia internacional de datos terceros países» → leer | RGPD art. 45.1 (decisiones de adecuación) |

El caso que falla («¿hay que conservar los datos que se borran?») no llega al agente. La comprobación previa da por bueno el art. 33 de la LOPDGDD, que regula el bloqueo para el encargado, no para el responsable (art. 32). Es una confusión entre artículos vecinos que el veredicto no detecta.

### Con los artículos esperados ocultos (`--sin-esperado`)

Aquí lo correcto es avisar, porque el artículo que responde no está al alcance ni de la búsqueda ni del agente.

| | Comprobación | Comprobación + agente |
|---|---|---|
| Avisa | **24 de 32** | 19 de 32 |
| Responde sin el artículo esperado | 8 | 13 (9 por la comprobación, 4 por el agente) |
| Citas inventadas | 0 de 79 | 0 de 134 |
| Tiempo por respuesta, mediana | 12 s | 29 s |

Revisión a mano de las 4 en las que el agente dio por buena otra regla:

- **Desconexión digital:** eligió la disposición final 13.ª, que introduce el derecho a la desconexión en el Estatuto de los Trabajadores. **Es correcta**, aunque no la que se esperaba.
- **Fuga de datos, ¿avisar a los afectados?** (art. 33) y **¿cuánto tiempo guardar grabaciones?** (art. 5): la respuesta dice abiertamente que el texto no concreta lo que se pregunta. No engaña.
- **¿Puede una app guardar datos de salud?** Con el art. 9 oculto, responde con el art. 6 (licitud general), sin el régimen de las categorías especiales. **Engaña.**

### Lectura

- **El agente resuelve el problema para el que se hizo.** 3 de los 4 fallos reales de la búsqueda acaban con la respuesta correcta y citada, sin falsas alarmas. Antes, 2 de esos 4 eran respuestas que engañaban y 2 solo avisaban.
- **El precio.** El agente solo entra cuando hace falta (3 de 32 preguntas), así que la mediana sube de 25 a 29 s. Cuando entra, añade unos 12 s.
- **Cuando la regla de verdad no existe, el agente busca alternativas.** A veces acierta (desconexión digital) y a veces no (datos de salud). El aviso baja de 24 a 19 de 32.
- **Con 32 preguntas y un modelo que varía entre ejecuciones,** diferencias de 1–3 preguntas no son concluyentes. En ejecuciones anteriores, con el código previo a las correcciones del repaso, el caso que engañaba fue otro (la geolocalización), y la comprobación dio una falsa alarma que esta vez no aparece.
- **Con Claude,** las sesiones del agente están probadas contra una API simulada, no con llamadas reales.

### Nota sobre los tiempos

Durante la evaluación con agente, el Mac entró en reposo dos veces. Ninguna pregunta muestra tiempos inflados: el máximo, 72 s, es la pregunta de salud, que pasa por la comprobación, el agente y la respuesta. El reloj que se usa (`time.perf_counter`) no avanza durante el reposo en macOS. Para ejecuciones largas: `caffeinate -i`.
