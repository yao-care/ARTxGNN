---
layout: default
title: Lisinopril
parent: Solo Predicción del Modelo (L5)
nav_order: 180
evidence_level: L5
indication_count: 6
monitor_inn: "LISINOPRIL"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome"]
last_modified_at: 2026-11-24
description: "Lisinopril: nueva indicación predicha, Hipertensión pulmonar debida a enfermedad pulmonar y/o hipoxia (pulmonary hypertension owing to lung disease and/or hyp… (nivel de evidencia L5). Indicación ori…"
---

# Lisinopril
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Lisinopril: inhibidor de la enzima convertidora de angiotensina (ECA) → hipertensión pulmonar debida a enfermedad pulmonar y/o hipoxia (pulmonary hypertension owing to lung disease and/or hypoxia)
{: .text-alpha }

## Resumen en Una Frase

Lisinopril es un inhibidor de la enzima convertidora de angiotensina (ECA) comercializado en Argentina.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar debida a enfermedad pulmonar y/o hipoxia (pulmonary hypertension owing to lung disease and/or hypoxia)**,
pero actualmente **no hay ensayos clínicos** registrados y la literatura recopilada no incluye ningún estudio que evalúe directamente esta enfermedad con lisinopril; la predicción se apoya solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipertensión pulmonar debida a enfermedad pulmonar y/o hipoxia (pulmonary hypertension owing to lung disease and/or hypoxia) |
| Puntaje de Predicción TxGNN | 0,9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (11 de 11) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 11 (vigentes: 11) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Lisinopril (traducción no oficial): «El lisinopril inhibe la enzima convertidora de angiotensina (ECA) en seres humanos y en animales. La ECA es una peptidil dipeptidasa que cataliza la conversión de la angiotensina I en la sustancia vasoconstrictora angiotensina II. La angiotensina II también estimula la secreción de aldosterona por la corteza suprarrenal.» Texto original en inglés: "Lisinopril inhibits angiotensin-converting enzyme (ACE) in human subjects and animals. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c), versión del 2025-12-16; consultado el 2026-11-19). Por su clase farmacológica, lisinopril inhibe la ECA y reduce la producción de angiotensina II, lo que podría atenuar la vasoconstricción y el remodelado vascular pulmonar.

Sin embargo, el mecanismo es débil para esta enfermedad: un estudio preclínico en arterias pulmonares aisladas de rata (PMID 10456287) indica que la respuesta contráctil a la hipoxia depende sobre todo de la endotelina y no de la angiotensina II. Esto debilita la justificación mecanística.

El resto de la literatura recuperada es preclínica o tangencial (expresión génica en músculo con ejercicio, retinopatía del prematuro, fibrosis pancreática en ratas, fisiología de la trucha, hipertensión pulmonar experimental con simvastatina). Ninguna estudia lisinopril en hipertensión pulmonar asociada a hipoxia en humanos. Por ello el nivel de evidencia se limita a L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Selección de las publicaciones más cercanas al tema; ninguna estudia directamente la enfermedad predicha en humanos con lisinopril.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10456287](https://pubmed.ncbi.nlm.nih.gov/10456287/) | 1999 | Preclínico (vasos aislados) | Fundamental & Clinical Pharmacology | En arterias pulmonares de rata, la respuesta contráctil a la hipoxia depende de la endotelina, no de la angiotensina II. |
| [16698853](https://pubmed.ncbi.nlm.nih.gov/16698853/) | 2006 | Animal | Am J Physiol Lung Cell Mol Physiol | Simvastatina (otro fármaco) atenúa la hipertensión pulmonar grave en un modelo de rata. |
| [8016291](https://pubmed.ncbi.nlm.nih.gov/8016291/) | 1994 | Sin clasificar | Puerto Rico Health Sci J | Tras administración sublingual de inhibidores de la ECA en cateterismo se observaron aumentos transitorios de la presión arterial pulmonar y de la resistencia vascular pulmonar. |
| [26407530](https://pubmed.ncbi.nlm.nih.gov/26407530/) | 2016 | Mecanístico/fisiología humana | Scand J Med Sci Sports | La inhibición de la ECA modifica la expresión de genes proangiogénicos y mitocondriales tras el ejercicio. |
| [3208727](https://pubmed.ncbi.nlm.nih.gov/3208727/) | 1988 | Preclínico | Experimental Lung Research | La adaptación a la hipoxia en ratas protege la función metabólica endotelial pulmonar (actividad de ECA). |
| [8405086](https://pubmed.ncbi.nlm.nih.gov/8405086/) | 1993 | Sin clasificar | Eur J Pharmacol | Lisinopril mejora la recuperación durante la reoxigenación en cardiomiocitos cultivados. |

<!-- review:begin ar-lt-20261225-lisinopril-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Lisinopril como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT05056727](https://clinicaltrials.gov/study/NCT05056727) | A Study to Evaluate the Effect of Sodium Zirconium Cyclosilicate on Chronic Kidney Disease (CKD) Progression in Participants With CKD and Hyperkalaemi… | Phase 3 | Terminated | 1112 | Research Site | 2021-09-30 – 2024-02-07 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-lisinopril-1 -->

## Información de Mercado en Argentina

Los productos contienen lisinopril como único principio activo, salvo TENSOPRIL D (asociación con hidroclorotiazida). El texto de indicación aprobada no está registrado en los datos locales.

<!-- review:begin ar-lic-20261124-lisinopril-1 -->

> **Corrección de verificación (2026-11-24)**: Texto original: «Las 11 autorizaciones registradas son de producto de un solo principio activo y están vigentes.» Corregido: según los datos (listado de medicamentos de PAMI), TENSOPRIL D es una asociación de lisinopril con hidroclorotiazida; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261124-lisinopril-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 7048 | TENSOPRIL | 10 mg comp.x 20 | Teva Argentina | Vigente |
| 564 | TENSOPRIL | 10 mg comp.x 40 | Teva Argentina | Vigente |
| 563 | TENSOPRIL | 5 mg comp.x 40 | Teva Argentina | Vigente |
| 3249 | ZESTRIL | 10 mg comp.x 60 | AstraZeneca | Vigente |
| 565 | TENSOPRIL | 20 mg comp.x 40 | Teva Argentina | Vigente |

La tabla muestra 5 de los 11 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-lisinopril-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Lisinopril los datos contienen 11 producto(s): 11 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Teva Argentina | 7 |
| Laboratorio | AstraZeneca | 2 |
| Laboratorio | Beta | 2 |
| Marca comercial | TENSOPRIL | 6 |
| Marca comercial | ZESTRIL | 2 |
| Marca comercial | LISINAL 20 | 1 |
| Marca comercial | LISINAL 10 | 1 |
| Marca comercial | TENSOPRIL D | 1 |
| Principio activo o asociación | lisinopril | 10 |
| Principio activo o asociación | lisinopril+hidroclorotiazida | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 11 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-lisinopril-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas** (11 de las primeras 20 consultadas son de nivel moderado y 2 de nivel mayor; el total registrado es de 100):
  - Nivel mayor: citrato de potasio y bicarbonato de potasio (riesgo de hiperpotasemia).
  - Nivel moderado: corticoides (hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida), antidiabéticos (metformina, alogliptina, saxagliptina, canagliflozina, dapagliflozina, empagliflozina, clorpropamida), ácido acetilsalicílico, morfina, bupropión, dronabinol y preparados de limpieza intestinal.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción (puntaje 0,9989) no cuenta con ensayos clínicos ni estudios directos en humanos, y la evidencia preclínica sugiere que la hipoxia actúa principalmente por la vía de la endotelina, lo que debilita el fundamento mecanístico. Se mantiene en espera.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción de lisinopril en circulación pulmonar hipóxica.
- Revisión dirigida de la literatura clínica sobre inhibidores de la ECA en hipertensión pulmonar asociada a enfermedad pulmonar/hipoxia.
- Estudios clínicos que evalúen directamente esta indicación.
- Obtención y análisis del prospecto aprobado por ANMAT para completar advertencias y contraindicaciones.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c) |
| 2026-11-24 | «de un solo principio activo» → TENSOPRIL D es asociación | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 11 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

