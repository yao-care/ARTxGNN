---
layout: default
title: Simvastatin
parent: Solo Predicción del Modelo (L5)
nav_order: 228
evidence_level: L5
indication_count: 5
monitor_inn: "SIMVASTATIN"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Simvastatin: nueva indicación predicha, Infarto del tronco encefálico (brain stem infarction) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Simvastatin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
{: .fs-6 .fw-300 }

---

## Índice
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Informe de evaluación farmacéutica

</div>

## Simvastatina: inhibidor de la HMG-CoA reductasa → infarto del tronco encefálico (brain stem infarction)
{: .text-alpha }

## Resumen en Una Frase

Simvastatina es una estatina utilizada para reducir los lípidos en sangre. El modelo TxGNN predice que podría ser útil para el **infarto del tronco encefálico (brain stem infarction)**, pero actualmente **no hay ensayos clínicos** ni publicaciones que estudien directamente esta enfermedad con simvastatina, por lo que la predicción se apoya solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Infarto del tronco encefálico (brain stem infarction) |
| Puntaje de Predicción TxGNN | 0,9941 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Simvastatin (traducción no oficial): «La simvastatina es un profármaco que, tras su administración, se hidroliza a su forma activa de β-hidroxiácido, el ácido de simvastatina. El ácido de simvastatina y sus metabolitos son inhibidores de la HMG-CoA reductasa, la enzima limitante de la velocidad que convierte la HMG-CoA en mevalonato, un precursor del colesterol.» Texto original en inglés: "Simvastatin is a prodrug and is hydrolyzed to its active β-hydroxyacid form, simvastatin acid, after administration. Simvastatin acid and its metabolites are inhibitors of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9), versión del 2025-03-28; consultado el 2026-11-19). Por conocimiento general, simvastatina pertenece a la clase de las estatinas, que inhiben la HMG-CoA reductasa y reducen el colesterol LDL.

Las estatinas tienen además efectos llamados pleiotrópicos: mejoran la función del endotelio, reducen la inflamación, estabilizan las placas de ateroma y podrían ejercer neuroprotección. Estos efectos ofrecen un vínculo biológicamente coherente con la enfermedad cerebrovascular isquémica, de la cual el infarto del tronco encefálico es una localización anatómica.

Sin embargo, el puntaje alto del modelo probablemente refleja la cercanía con otras enfermedades cerebrovasculares ya vinculadas al fármaco, y no evidencia nueva. Debe interpretarse con cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27465579](https://pubmed.ncbi.nlm.nih.gov/27465579/) | 2016 | Preclínico | Journal of Translational Medicine | Estudio en ratas con isquemia cerebral focal: ferulato de sodio y n-butilidenoftalida combinados con células estromales de médula ósea mejoraron la angiogénesis y la neurogénesis. No evalúa simvastatina, por lo que no aporta respaldo directo. |

<!-- review:begin ar-lt-20261225-simvastatin-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Simvastatin como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT01321255](https://clinicaltrials.gov/study/NCT01321255) | Fixed Dose Combination Drug (Polypill)for Secondary Cardiovascular Prevention. | Phase 3 | Completed | 2118 | Sanatorio Güemes · CENUDIAB · Centro Médico GEA 3 Privado y 21 centro(s) más | 2012-01 – 2014-06 |
| [NCT00525824](https://clinicaltrials.gov/study/NCT00525824) | 12-week Open-label, Phase IIIb Comparing Efficacy and Safety of Rosuvastatin (CRESTOR™) in Combination With Ezetimibe | Phase 3 | Completed | 1743 | Research Site | 2007-08 – 2008-09 |
| [NCT01674712](https://clinicaltrials.gov/study/NCT01674712) | A 12-week Study to Compare the Efficacy and Safety of Fixed Combinations of Fenofibrate/Simvastatin 145/20mg and Fenofibrate/Simvastatin 145/40mg Tabl… | Phase 3 | Completed | 575 | Site Reference ID/Investigator# 77961 · Site Reference ID/Investigator# 77957 · Site Reference ID/Investigator# 77958 y 12 centro(s) más | 2012-06 – 2013-10 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :0320001 | 2018-05-31 – 2022-08-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-simvastatin-1 -->

## Información de Mercado en Argentina

Se listan hasta 5 de las autorizaciones registradas. La lista de autorizaciones es parcial: hay al menos 20 autorizaciones y pueden existir más. Los datos locales no incluyen texto de indicación aprobada.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 40944 | COLEFLUX | 80 mg comp.rec.x 30 | Lafedar | Vigente |
| 14602 | REDUSTEROL | 20 mg comp.x 30 | Adium | Vigente |
| 20850 | LISAC | 10 mg comp.rec.x 30 | Laboratorios Be | Vigente |
| 33230 | TANAVAT | 20 mg comp.x 30 | Microsules Arg. | Vigente |
| 40943 | COLEFLUX | 40 mg comp.rec.x 30 | Lafedar | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lic-20261201s-simvastatin-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Todas las listadas están vigentes.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-simvastatin-1 -->

<!-- review:begin ar-lf-20261225-simvastatin-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Simvastatin los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Lafedar | 3 |
| Laboratorio | Adium | 3 |
| Laboratorio | Laboratorios Be | 2 |
| Laboratorio | Organon Arg. | 2 |
| Laboratorio | Fabra | 2 |
| Laboratorio | Géminis Farmac. | 2 |
| Laboratorio | otros 5 valor(es) | 6 |
| Marca comercial | COLEFLUX | 3 |
| Marca comercial | REDUSTEROL | 3 |
| Marca comercial | ZOCOR | 3 |
| Marca comercial | LISAC | 2 |
| Marca comercial | SIMVASTATINA FABRA | 2 |
| Marca comercial | VASOTENAL | 2 |
| Marca comercial | otros 5 valor(es) | 5 |
| Principio activo o asociación | simvastatin | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-simvastatin-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas** (se registraron 100 interacciones; se destacan las de nivel mayor): amiodarona, amlodipino y fenofibrato. También constan interacciones moderadas, por ejemplo con zidovudina, paclitaxel, nifedipino, omeprazol y etanol.
- **Riesgo de miopatía con antirretrovirales**: la literatura revisada para otra predicción señala que los inhibidores de proteasa y el cobicistat elevan la exposición a simvastatina e incrementan el riesgo de miopatía y rabdomiólisis. Es relevante si el paciente recibe estos fármacos.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ningún estudio que evalúe directamente el infarto del tronco encefálico con simvastatina; el único artículo recuperado no estudia este fármaco. El nivel de evidencia es L5, solo predicción del modelo.

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre estatinas en el ictus isquémico de territorio vertebrobasilar o del tronco encefálico.
- Datos del mecanismo de acción y del prospecto aprobado (advertencias y contraindicaciones).
- Si se justifica, un estudio observacional o ensayo clínico específico en esta población.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9) |
| 2026-12-01 | eliminado: «Todas las listadas están vigentes.» | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

