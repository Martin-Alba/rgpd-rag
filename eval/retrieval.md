Questions evaluated: 32. Latency: median per question, on CPU.

| Method | Hit@1 | Hit@3 | Hit@5 | MRR@10 | Latency |
|---|---|---|---|---|---|
| Keyword (PostgreSQL full text) | 9% | 25% | 38% | 0.20 | 1 ms |
| Dense (bge-m3) | 50% | 72% | 84% | 0.65 | 20 ms |
| Hybrid (RRF) | 34% | 44% | 56% | 0.45 | 21 ms |
| Hybrid + reranker (bge-reranker-v2-m3) | 44% | 69% | 78% | 0.60 | 1529 ms |

Questions where “Dense (bge-m3)” doesn't put an expected article in the top 3:

- ¿Qué principios tiene que respetar cualquier empresa que trate datos? → expected RGPD-art-5 (position 4)
- ¿En qué casos es legal tratar datos de alguien sin pedirle permiso? → expected RGPD-art-6 (outside the top 10)
- ¿Puede una app guardar datos de salud de sus usuarios? → expected RGPD-art-9, LOPDGDD-art-9 (position 10)
- Subcontrato a un proveedor que va a manejar datos de mis clientes, ¿qué tiene que decir el contrato? → expected RGPD-art-28, LOPDGDD-art-33 (position 5)
- Tras una fuga de datos, ¿hay que avisar a las personas afectadas? → expected RGPD-art-34 (position 4)
- ¿Cuándo hay que analizar los riesgos de un tratamiento antes de ponerlo en marcha? → expected RGPD-art-35, LOPDGDD-art-28 (position 6)
- ¿Puedo guardar los datos de mis clientes en servidores de Estados Unidos? → expected RGPD-art-44, RGPD-art-45, RGPD-art-46 (outside the top 10)
- Si una empresa filtra mis datos y me causa un perjuicio, ¿me tienen que compensar? → expected RGPD-art-82 (position 4)
- Cuando se corrigen o se borran unos datos, ¿hay que conservarlos de alguna forma? → expected LOPDGDD-art-32 (outside the top 10)
