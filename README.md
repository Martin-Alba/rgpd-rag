# RGPD RAG

Responde preguntas sobre protección de datos en España con el **RGPD** y la **LOPDGDD**, y cada frase de la respuesta cita el apartado exacto del que sale.

> *English summary:* retrieval-augmented Q&A over the EU GDPR and Spain's data protection law (LOPDGDD), with a tool-using search agent that kicks in when retrieval misses the governing article, and an MCP server exposing the corpus. It runs on Python, FastAPI, PostgreSQL + pgvector, local multilingual embeddings and Claude's search-result citations, or any OpenAI-compatible model (Ollama, LM Studio, Groq…) with citations validated in code. It ships with a labelled retrieval eval: dense retrieval with `bge-m3` reached 84% hit@5. Hybrid search and a cross-encoder reranker were measured and made the results worse on this set, so they are off by default.

```
Pregunta: "Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar?"

Respuesta: Hay que notificarlo a la autoridad de control en un plazo de 72 horas
desde que se tenga constancia [1]… y comunicarlo a los afectados cuando suponga
un alto riesgo para sus derechos [2]…

[1] RGPD · Artículo 33. Notificación de una violación de la seguridad…  (apartado 1)
[2] RGPD · Artículo 34. Comunicación de una violación de la seguridad…  (apartado 1)
```

*Ejemplo ilustrativo del formato. La respuesta real la genera Claude en cada consulta.*

No es asesoramiento jurídico.

## Cómo funciona

```
BOE (XML oficial)            ┌──────────── índice ─────────────┐
 RGPD + LOPDGDD consolidada → artículos → fragmentos → bge-m3 → PostgreSQL + pgvector
                              (apartados)  (≤1.200 car.)        (vectores, texto completo,
                                                                 metadatos)

Pregunta ─┬─ ¿cita "artículo 9 del RGPD"? → búsqueda por metadatos ─┐
          └─ embedding de la pregunta → vecinos más cercanos ───────┴→ 6 artículos
                                                                        │
          comprobación: ¿algún apartado (no un considerando) fija la regla?
             ├─ sí → respuesta con citas
             └─ no → agente: buscar / leer / terminar (máx. 6 pasos)
                       ├─ encuentra la regla → respuesta con citas
                       └─ no                 → «los artículos no bastan», con lo que falta

Respuesta con citas: Claude recibe un bloque search_result por artículo y un texto por
apartado, y devuelve la respuesta en tramos con los apartados que respaldan cada uno.
```

### Decisiones y por qué

- **Texto oficial del BOE, no PDFs ni webs de terceros.** El RGPD se descarga del XML que publica el BOE y la LOPDGDD de la API de datos abiertos, en su versión consolidada. Se trocea por artículos, considerandos y disposiciones, con los apartados separados (`sources.py`).
- **Se indexan fragmentos, pero al modelo le llega el artículo entero.**
  - El modelo de embeddings solo mira unos 512 tokens, y el artículo 4 del RGPD (definiciones) pasa de 9.000 caracteres. Por eso se indexa por fragmentos, y cada fragmento lleva delante el nombre del artículo: sin él, «3. El plazo será de un mes» no dice de qué habla.
  - Para responder, en cambio, se pasa el artículo completo, para que el modelo vea la regla y sus excepciones juntas.
- **Citas de la API, no del prompt.** Cada artículo se envía como un bloque [`search_result`](https://platform.claude.com/docs/en/build-with-claude/search-results), con un bloque de texto por apartado.
  - La API devuelve qué apartados respaldan cada frase. El modelo no puede citar algo que no estaba en el contexto.
  - La web resalta el apartado citado.
- **Las referencias explícitas van por metadatos.** Si la pregunta dice «artículo 9 del RGPD», ese artículo se busca directamente y va primero. Un vector no distingue bien el 9 del 19.
- **Un solo almacén.** PostgreSQL con pgvector guarda vectores (índice HNSW), texto completo (`tsvector` en español) y metadatos. Un servicio menos que mantener.
- **Embeddings locales.** No necesitan clave ni cuestan nada por consulta, así que la evaluación de la búsqueda se puede repetir gratis.
- **Claude o un modelo local, con la misma interfaz** (`LLM_PROVIDER`).
  - Los modelos sin citas nativas reciben cada apartado con una etiqueta (`[RGPD-art-33.1]`) y la copian detrás de cada frase.
  - Al recibir la respuesta se comprueba que cada etiqueta existe en el contexto enviado. Las que no existen se descartan y se cuentan.
  - La garantía que con Claude da la API, aquí la da el código (`openai_compatible.py`).
- **Comprobación previa: el modelo debe señalar la regla, no solo decir «basta»** (`coverage.py`).
  - Un «sí/no» a secas no sirvió: con seis considerandos genéricos, el modelo contestaba «sí».
  - Ahora tiene que señalar la etiqueta del apartado que fija la regla. El código exige que exista en el contexto y que no sea un considerando, que explica la norma pero no la fija.
- **El agente solo entra cuando hace falta** (`agent.py`, `pipeline.py`).
  - Entra cuando la comprobación dice que no basta, o cuando la respuesta se apoya solo en considerandos.
  - Investiga, pero no responde: termina señalando la regla, que se valida igual que en la comprobación. La respuesta la redacta el mismo código de siempre.
  - Decisiones y resultados en [`docs/agente-y-mcp.md`](docs/agente-y-mcp.md).
- **Fallbacks del lado del servidor** (`fallbacks: "default"`): si un clasificador de seguridad rechaza la petición, la API la repite con el modelo alternativo recomendado, en la misma llamada.

## Evaluación

`eval/preguntas.jsonl` tiene 32 preguntas escritas como las haría alguien sin formación jurídica («¿Mi jefe puede leer mis correos?»), no con las palabras del artículo. Cada una lleva anotados los artículos que la responden, comprobados en el texto.

### Búsqueda

`rgpd-rag eval` mide si los artículos esperados llegan al contexto, sin llamar a ningún modelo de lenguaje:

- **Acierto@k:** % de preguntas con algún artículo esperado entre los k primeros.
- **MRR@10:** media de 1/posición del primer artículo esperado. Premia que salga primero, no solo que salga.

Resultado actual (`eval/resultados.md`):

| Método | Acierto@1 | Acierto@3 | Acierto@5 | MRR@10 | Latencia |
|---|---|---|---|---|---|
| Palabras (PostgreSQL full text) | 9% | 25% | 38% | 0.20 | 1 ms |
| **Semántica (bge-m3)** | **50%** | **72%** | **84%** | **0.65** | 28 ms |
| Híbrida (RRF) | 34% | 44% | 56% | 0.45 | 31 ms |
| Híbrida + reranker (bge-reranker-v2-m3) | 44% | 69% | 78% | 0.60 | 1.596 ms |

#### Cómo se llegó aquí

Cada cambio se midió con el mismo conjunto de preguntas (acierto@5 / MRR@10):

| Paso | Palabras | Semántica | Híbrida |
|---|---|---|---|
| 1. Línea base: `multilingual-e5-small`, OR de todas las palabras | 9% / 0.05 | 53% / 0.34 | 44% / 0.29 |
| 2. Ignorar términos presentes en más del 10 % de los fragmentos | 38% / 0.20 | = | 38% / 0.31 |
| 3. `multilingual-e5-base` | = | 66% / 0.50 | 56% / 0.40 |
| 4. `bge-m3` | = | **84% / 0.65** | 56% / 0.45 |
| 5. Reranker sobre candidatos de los dos buscadores | | | 78% / 0.60 |
| 6. Reranker solo sobre candidatos semánticos | | 81% / 0.60 | |

**Conclusiones:**

- **Lo que más pesa es el modelo de embeddings.** El problema de fondo es de vocabulario: la gente pregunta «nos han hackeado» y la ley dice «violación de la seguridad de los datos personales». Un modelo mejor salva más esa distancia que cualquier truco posterior.
- **La búsqueda por palabras empeoraba la híbrida.** Por eso la búsqueda por defecto es solo semántica (`RETRIEVAL_MODE=dense`). Sumar las dos listas solo compensa cuando las dos aciertan parecido.
- **El reranker no mejoró nada en este conjunto** y añade ~1,5 s por pregunta en CPU. Se queda como opción (`RERANKER_MODEL`, `RETRIEVAL_MODE=rerank`) y como fila de la tabla, pero apagado.
- **El conjunto es pequeño.** Con 32 preguntas, una pregunta son 3 puntos. Las diferencias grandes de la tabla son fiables; las de 3–6 puntos, no.
- **Qué falla todavía.** Casi todos los fallos tienen la misma causa: la respuesta está en un artículo genérico («licitud del tratamiento», art. 6) y le ganan artículos más específicos que comparten vocabulario con la pregunta. Es lo que intenta resolver el agente.

### Respuestas

`rgpd-rag eval-answers` hace el recorrido completo (búsqueda, comprobación, agente y respuesta) con las 32 preguntas y separa los fallos según su origen:

- **El artículo esperado llegó en la búsqueda (28 preguntas):** lo correcto es citarlo. Decir «no basta» es una falsa alarma.
- **No llegó (4):** lo correcto es recuperarlo con el agente o avisar. Responder sin él puede engañar.
- **`--sin-esperado`:** oculta a propósito los artículos esperados, a la búsqueda y a las herramientas del agente. Convierte las 32 preguntas en casos en los que lo correcto es avisar.

Resultados con `gemma4:12b-mlx` (Ollama, Mac M4 Pro de 24 GB). Las cinco ejecuciones usan el mismo código y la misma búsqueda.

| Contexto normal | Sin comprobación | Comprobación | Comprobación + agente |
|---|---|---|---|
| El artículo llegó (28): lo cita | 28 | 28 | 28 |
| El artículo llegó (28): «no basta» por error | 0 | 0 | 0 |
| No llegó (4): **lo recupera** y lo cita | 0 | 0 | **3** |
| No llegó (4): avisa | 0 | 2 | 0 |
| No llegó (4): **responde sin él** | 4 | 2 | **1** |
| Citas inventadas (descartadas por el código) | 1 de 311 | 0 de 279 | 0 de 304 |
| Tiempo por respuesta, mediana / máximo | 17 s / 31 s | 25 s / 59 s | 29 s / 72 s |

| Artículos esperados ocultos (32) | Comprobación | Comprobación + agente |
|---|---|---|
| Avisa de que no basta | **24** | 19 |
| Responde sin el artículo esperado | 8 | 13 (9 dados por buenos en la comprobación, 4 por el agente) |
| Citas inventadas | 0 de 79 | 0 de 134 |
| Tiempo por respuesta, mediana | 12 s | 29 s |

Informes completos en `eval/`:

| Configuración | Contexto normal | Artículos esperados ocultos |
|---|---|---|
| Sin comprobación | `generacion-gemma4-12b-mlx-sin-comprobacion.md` | — |
| Comprobación | `generacion-gemma4-12b-mlx-agente-off.md` | `generacion-gemma4-12b-mlx-agente-off-sin-esperado.md` |
| Comprobación + agente | `generacion-gemma4-12b-mlx.md` | `generacion-gemma4-12b-mlx-sin-esperado.md` |

**Lectura, tras revisar las respuestas a mano:**

- **El agente resuelve 3 de los 4 fallos reales de la búsqueda.** Licitud llega al art. 6, datos de salud al art. 9 y transferencias a EE. UU. al art. 45, sin ninguna falsa alarma. El que queda («¿hay que conservar los datos que se borran?») no llega al agente: la comprobación da por bueno el art. 33 de la LOPDGDD, que regula el bloqueo para el encargado, cuando la pregunta es del responsable (art. 32).
- **Cuando la regla de verdad no está a su alcance, el agente busca alternativas.** Por eso, con los artículos ocultos, avisa menos (19 frente a 24). De sus 4 respuestas:
  - **1 es correcta:** la desconexión digital, con la disposición final 13.ª.
  - **2 dicen abiertamente** que el texto no concreta lo que se pregunta.
  - **1 engaña:** datos de salud respondidos con el art. 6, sin el art. 9.
- **La comprobación tampoco detecta confusiones entre artículos vecinos.** Ejemplos con los artículos ocultos:
  - infracciones «graves» (art. 73) usadas para una pregunta sobre las «muy graves» (art. 72);
  - el art. 14 (datos no obtenidos del interesado) en lugar del 13;
  - el bloqueo del encargado en lugar del del responsable.
- **Que no haya citas inventadas no garantiza una respuesta correcta.** La única cita inventada (`[LOPDGDD-art-89.12]`, cuando el art. 89 tiene 4 apartados) la descartó el código. Las respuestas que engañan citan apartados que existen.
- **Coste:** la comprobación tarda unos 11 s de mediana, y el agente, cuando entra, unos 12 s más.
- **Con 32 preguntas y un modelo que varía entre ejecuciones,** diferencias de 1–3 preguntas no son concluyentes. En ejecuciones anteriores, con el código previo a las últimas correcciones, el caso del agente que engañaba fue otro (la geolocalización), y la comprobación dio una falsa alarma que esta vez no aparece.
- **El prompt de la comprobación se ajustó viendo estas mismas preguntas.** No hay un conjunto separado para validarlo; las cifras pueden ser optimistas.
- **No mide si cada frase dice lo mismo que el apartado citado.** Por eso los informes incluyen las respuestas completas, y estos casos se encontraron leyéndolas.

## Puesta en marcha

Requisitos: Python 3.11+, [uv](https://docs.astral.sh/uv/) y Docker. Para generar respuestas hace falta, además, una clave de la [API de Claude](https://platform.claude.com/) o un modelo local (ver más abajo).

```bash
cp .env.example .env              # añade ANTHROPIC_API_KEY si vas a usar Claude
docker compose up -d              # PostgreSQL + pgvector en el puerto 5433
uv sync
uv run rgpd-rag index             # trocea data/corpus.jsonl, calcula embeddings y carga la BD
                                  # (la primera vez descarga bge-m3, ~2,3 GB)

uv run rgpd-rag search "¿Mi jefe puede leer mis correos?"     # solo recuperación
uv run rgpd-rag eval                                          # evaluación de la búsqueda
uv run --env-file .env rgpd-rag ask "¿Mi jefe puede leer mis correos?"
uv run --env-file .env rgpd-rag serve                         # web en http://127.0.0.1:8000
uv run --env-file .env rgpd-rag eval-answers --limit 10 --save # evaluación de las respuestas
```

`data/corpus.jsonl` ya viene generado. Para regenerarlo desde el BOE: `uv run rgpd-rag download`.

### Con un modelo local o gratuito

Sin clave de Claude, con [Ollama](https://ollama.com):

```bash
LLM_PROVIDER=openai-compatible LLM_MODEL=<modelo de `ollama list`> LLM_REASONING_EFFORT=none \
  uv run rgpd-rag ask "¿Con qué edad puede un menor dar su consentimiento en España?"
```

Vale cualquier servidor con la API de OpenAI: LM Studio, llama.cpp o APIs con capa gratuita como Groq u OpenRouter (con `LLM_BASE_URL` y `LLM_API_KEY`).

Cuenta con la memoria. Seis artículos de contexto son entre 2.000 y 6.000 tokens. En un Mac con 24 GB, un modelo de 27B cuantizado a 4 bits (18 GB) se quedaba sin memoria con contextos de unos 2.700 tokens. Uno de 12B (`gemma4:12b-mlx`, 7,7 GB) cabe con margen.

### Servidor MCP

`rgpd-rag mcp` expone `buscar` y `leer`, las mismas herramientas del agente, para cualquier cliente MCP:

```bash
claude mcp add rgpd -- uv --directory /ruta/a/rgpd-rag run rgpd-rag mcp
```

### API

| Método | Ruta | Qué hace |
|---|---|---|
| `POST` | `/api/ask` | `{"question": "..."}` → respuesta por tramos con sus citas, artículos usados, tiempos y tokens |
| `GET` | `/api/search?q=...&mode=dense\|keyword\|hybrid\|rerank` | Solo recuperación, para ver por qué una pregunta trae lo que trae |
| `GET` | `/api/health` | Modelo indexado, proveedor y modelo de generación |
| `GET` | `/docs` | OpenAPI (FastAPI) |

### Tests

```bash
uv run pytest        # parser, troceo, fusión, referencias, generación con Claude y con modelos locales
uv run ruff check src tests
```

Los tests no necesitan base de datos, modelos ni clave. La generación se prueba con servidores HTTP simulados:

- **Claude:** pasando por el SDK real.
- **Modelo compatible con OpenAI:** comprobando la petición, la lectura de etiquetas, el descarte de citas inventadas y los errores (servidor caído o sin memoria).

## Limitaciones

- **No es asesoramiento jurídico.** Solo cubre el RGPD y la LOPDGDD: ni guías de la AEPD, ni jurisprudencia, ni otras normas.
- **Texto del RGPD:** es el publicado en el DOUE en 2016. El BOE no aplica sobre él las correcciones de errores de 2018 y 2021, que cambian la redacción de algunos apartados en español.
- **La respuesta se evalúa solo en parte.** `eval-answers` mide si se cita y si se cita lo correcto, no si cada frase dice lo mismo que el apartado citado. El siguiente paso sería un evaluador que compruebe cada afirmación contra su cita.

## Licencia

- **Código:** MIT.
- **Textos legales:** proceden del BOE, que permite su reutilización citando la fuente. Las normas no están sujetas a derechos de autor (art. 13 de la Ley de Propiedad Intelectual).
