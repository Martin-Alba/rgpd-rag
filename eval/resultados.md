Preguntas evaluadas: 32. Latencia: mediana por pregunta, en CPU.

| Método | Acierto@1 | Acierto@3 | Acierto@5 | MRR@10 | Latencia |
|---|---|---|---|---|---|
| Palabras (PostgreSQL full text) | 9% | 25% | 38% | 0.20 | 1 ms |
| Semántica (bge-m3) | 50% | 72% | 84% | 0.65 | 28 ms |
| Híbrida (RRF) | 34% | 44% | 56% | 0.45 | 31 ms |
| Híbrida + reranker (bge-reranker-v2-m3) | 44% | 69% | 78% | 0.60 | 1596 ms |

Preguntas donde «Semántica (bge-m3)» no pone un artículo esperado en el top 3:

- ¿Qué principios tiene que respetar cualquier empresa que trate datos? → esperado RGPD-art-5 (posición 4)
- ¿En qué casos es legal tratar datos de alguien sin pedirle permiso? → esperado RGPD-art-6 (fuera del top 10)
- ¿Puede una app guardar datos de salud de sus usuarios? → esperado RGPD-art-9, LOPDGDD-art-9 (posición 10)
- Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato? → esperado RGPD-art-28, LOPDGDD-art-33 (posición 5)
- Tras una fuga de datos, ¿hay que avisar a las personas afectadas? → esperado RGPD-art-34 (posición 4)
- ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha? → esperado RGPD-art-35, LOPDGDD-art-28 (posición 6)
- ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos? → esperado RGPD-art-44, RGPD-art-45, RGPD-art-46 (fuera del top 10)
- Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar? → esperado RGPD-art-82 (posición 4)
- Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma? → esperado LOPDGDD-art-32 (fuera del top 10)
