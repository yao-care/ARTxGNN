---
layout: default
title: Tiotropio
parent: Solo Predicción del Modelo (L5)
nav_order: 345
evidence_level: L5
indication_count: 4
drugbank_id: DB01409
monitor_inn: "Tiotropium"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "hyperlucent lung", "tracheal stenosis"]
last_modified_at: 2026-11-24
description: "Tiotropio: nueva indicación predicha, malformación respiratoria (respiratory malformation) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Tiotropio
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Tiotropio: malformación respiratoria (respiratory malformation)
{: .text-alpha }

## Resumen en Una Frase

Tiotropio es un antagonista muscarínico de acción prolongada (receptor M3) que se administra por inhalación con el dispositivo Respimat.
El modelo TxGNN predice que podría ser efectivo para **malformación respiratoria (respiratory malformation)**, con un puntaje de 0.9995.
Los datos compilados incluyen **3 ensayos clínicos** (todos en fibrosis quística, no en malformaciones respiratorias) y **5 publicaciones** sin estudios que evalúen directamente esta condición, por lo que la evidencia directa es nula.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | malformación respiratoria (respiratory malformation) |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tiotropio (traducción no oficial): «El tiotropio es un agente antimuscarínico de acción prolongada, al que a menudo se denomina anticolinérgico. Tiene una afinidad similar por los subtipos de receptores muscarínicos, de M 1 a M 5. En las vías respiratorias, ejerce efectos farmacológicos mediante la inhibición de los receptores M 3 del músculo liso, lo que produce broncodilatación.» Texto original en inglés: "Tiotropium is a long-acting, antimuscarinic agent, which is often referred to as an anticholinergic. It has similar affinity to the subtypes of muscarinic receptors, M 1 to M 5. In the airways, it exhibits pharmacological effects through inhibition of M 3 -receptors at the smooth muscle leading to bronchodilation." ([DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9), versión del 2025-11-10; consultado el 2026-11-19). Según el conocimiento general de la clase, el tiotropio bloquea el receptor muscarínico M3, relaja el músculo liso de la vía aérea y reduce la broncoconstricción colinérgica y la secreción de moco.

Mecanísticamente, esto podría aliviar una obstrucción secundaria del flujo de aire o una hiperreactividad bronquial en algunos trastornos estructurales de la vía aérea o de la pared torácica. Sin embargo, "malformación respiratoria" es una categoría amplia y heterogénea, y ningún ensayo ni publicación disponible muestra eficacia del tiotropio en una cohorte con malformaciones congénitas o estructurales.

El puntaje alto (0.9995) probablemente refleja la cercanía en la red del modelo con enfermedades obstructivas de la vía aérea, y no evidencia en poblaciones con malformaciones. Por ello se trata de una hipótesis de investigación.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01179347](https://clinicaltrials.gov/study/NCT01179347) | Fase 3 | Completado | 464 | Tiotropio 5 mcg una vez al día vía Respimat vs placebo durante 12 semanas en fibrosis quística; confirma eficacia y seguridad. Apoyo indirecto de broncodilatación en obstrucción. |
| [NCT00737100](https://clinicaltrials.gov/study/NCT00737100) | Fase 2 | Completado | 510 | Dos dosis de tiotropio (2,5 y 5 mcg) vs placebo durante 12 semanas en fibrosis quística; evalúa función pulmonar, seguridad y farmacocinética. |
| [NCT02172534](https://clinicaltrials.gov/study/NCT02172534) | Fase 1 | Completado | 113 | Seguridad, tolerabilidad y farmacocinética de dosis únicas y múltiples (28 días) en pacientes pediátricos y adultos con fibrosis quística. |

Ninguno de estos ensayos estudia malformaciones respiratorias; aportan solo apoyo indirecto sobre seguridad y broncodilatación.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31522031](https://pubmed.ncbi.nlm.nih.gov/31522031/) | 2019 | ECA | Respiratory Medicine | Tiotropio/olodaterol reduce la hiperinsuflación y podría mejorar las respuestas cardiocirculatorias al esfuerzo en EPOC. |
| [26229457](https://pubmed.ncbi.nlm.nih.gov/26229457/) | 2015 | Revisión | Int J Chron Obstruct Pulmon Dis | Papel clínico de la doble broncodilatación (indacaterol-glicopirronio) en EPOC. |
| [22608352](https://pubmed.ncbi.nlm.nih.gov/22608352/) | 2012 | Cohorte | Respiratory Medicine | El batido ciliar nasal está disminuido en sujetos con EPOC. |
| [33787023](https://pubmed.ncbi.nlm.nih.gov/33787023/) | 2021 | Reporte de caso | Rev Fac Cienc Med (Córdoba) | COVID-19 en un paciente joven con pectus excavatum, una alteración de la pared torácica. |
| [40850565](https://pubmed.ncbi.nlm.nih.gov/40850565/) | 2025 | Preclínico | Chem Biol Interact | Mecanismos de la disfunción ventilatoria por desregulación colinérgica en ratones expuestos a un agente neurotóxico. |

<!-- review:begin ar-lt-20261225-tiotropio-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Tiotropio como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT02603393](https://clinicaltrials.gov/study/NCT02603393) | Evaluation of the Efficacy and Safety of QVA149 (110/50 μg o.d.) vs Tiotropium (18 µg o.d.) + Salmeterol/Fluticasone Propionate FDC (50/500 µg b.i.d.)… | Phase 4 | Completed | 1053 | Novartis Investigative Site | 2015-11-20 – 2017-07-18 |
| [NCT00525512](https://clinicaltrials.gov/study/NCT00525512) | Tiotropium In Exercise | Phase 4 | Completed | 519 | 205.368.54001 Boehringer Ingelheim Investigational Site · 205.368.54002 Boehringer Ingelheim Investigational Site | 2007-08 |
| [NCT00388882](https://clinicaltrials.gov/study/NCT00388882) | Trial Comparing Treatment With Tiotropium Inhalation Capsules to Combivent® Inhalation Aerosol in COPD Patients. | Phase 4 | Completed | 327 | 205.346.510 · 205.346.502 · 205.346.503 y 5 centro(s) más | 2006-10-04 |
| [NCT01126437](https://clinicaltrials.gov/study/NCT01126437) | Comparison of Tiotropium in the HandiHaler Versus the Respimat in Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 17183 | 205.452.54003 Boehringer Ingelheim Investigational Site · 205.452.54011 Boehringer Ingelheim Investigational Site · 205.452.54013 Boehringer Ingelheim Investigational Site y 13 centro(s) más | 2010-05 – 2013-05 |
| [NCT02296138](https://clinicaltrials.gov/study/NCT02296138) | Comparing the Efficacy of Tiotropium + Olodaterol (5/5 µg) Fixed Dose Combination (FDC) Over Tiotropium 5µg in Reducing Moderate to Severe Exacerbatio… | Phase 3 | Completed | 7903 | 1237.19.54015 Boehringer Ingelheim Investigational Site · 1237.19.54014 Boehringer Ingelheim Investigational Site · 1237.19.54003 Boehringer Ingelheim Investigational Site y 14 centro(s) más | 2015-01-13 – 2017-03-29 |
| [NCT00144339](https://clinicaltrials.gov/study/NCT00144339) | Evaluation of the Long- Term Effects of Spiriva on Lung Function in COPD Patients | Phase 3 | Completed | 5993 | 205.235.101 · 205.235.101 Boehringer Ingelheim Investigational Site · 205.235.103 Hospital Alemán y 8 centro(s) más | 2002-12 |
| [NCT00845728](https://clinicaltrials.gov/study/NCT00845728) | Exacerbation Study | Phase 3 | Completed | 3439 | Novartis Investigative Site | 2009-03 – 2012-07 |
| [NCT01431274](https://clinicaltrials.gov/study/NCT01431274) | Tiotropium+Olodaterol Fixed Dose Combination (FDC) Versus Tiotropium and Olodaterol in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 2624 | 1237.5.54010 Boehringer Ingelheim Investigational Site · 1237.5.54013 Boehringer Ingelheim Investigational Site · 1237.5.54016 Boehringer Ingelheim Investigational Site y 10 centro(s) más | 2011-09 – 2013-09 |
| [NCT01120691](https://clinicaltrials.gov/study/NCT01120691) | Effect of QVA149 Versus NVA237 and Tiotropium on Chronic Obstructive Pulmonary Disorder (COPD) Exacerbations | Phase 3 | Completed | 2224 | Novartis Investigative Site | 2010-04 – 2012-07 |
| [NCT00463567](https://clinicaltrials.gov/study/NCT00463567) | 26 Week Efficacy, Safety and Tolerability Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 2/3 | Completed | 2059 | Novartis Investigator Site · Novartis | 2007-04 – 2008-08 |
| [NCT02676089](https://clinicaltrials.gov/study/NCT02676089) | TRIple in Asthma hiGh strenGth vErsus Ics/Laba hs and tiotRopium (TRIGGER) | Phase 3 | Completed | 1437 | Chiesi Clinical Trial Site 432702 · Chiesi Clinical Trial Site 432704 · Chiesi Clinical Trial Site 432705 y 3 centro(s) más | 2016-04-06 – 2018-05-28 |
| [NCT03158311](https://clinicaltrials.gov/study/NCT03158311) | Study to Compare QVM149 and Free Triple Combination of Salmeterol/Fluticasone + Tiotropium | Phase 3 | Completed | 1426 | Novartis Investigative Site | 2018-02-05 – 2019-07-19 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 27 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-tiotropio-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 45181 | SPIRIVA RESPIMAT | sol.p/inh.x 30ds.+inhal. | Boehringer Inge | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-tiotropio-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Tiotropio los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Boehringer Inge | 1 |
| Marca comercial | SPIRIVA RESPIMAT | 1 |
| Principio activo o asociación | tiotropio | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-tiotropio-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún estudio que evalúe el tiotropio directamente en malformaciones respiratorias; los ensayos disponibles son en fibrosis quística y la literatura trata sobre EPOC u otros temas. El puntaje alto del modelo no basta para avanzar.

**Para avanzar se necesita:**
- Definir qué tipo de malformación respiratoria y qué componente obstructivo reversible se pretende tratar
- Datos del mecanismo de acción y de seguridad (advertencias y contraindicaciones del prospecto de ANMAT)
- Estudios exploratorios en una cohorte con malformación respiratoria antes de considerar ensayos clínicos

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

