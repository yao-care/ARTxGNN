---
layout: default
title: Rosuvastatina
parent: Solo Predicción del Modelo (L5)
nav_order: 321
evidence_level: L5
indication_count: 6
drugbank_id: DB01098
monitor_inn: "Rosuvastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "brain stem infarction", "HIV infectious disease", "hypoalphalipoproteinemia", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "ABri amyloidosis"]
last_modified_at: 2026-11-24
description: "Rosuvastatina: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nivel de evidencia L5)."
---

# Rosuvastatina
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

## Rosuvastatina: Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumen en Una Frase

Rosuvastatina es una estatina, es decir, un inhibidor de la enzima HMG-CoA reductasa que reduce el colesterol LDL.
El modelo TxGNN predice que podría ser útil para la **deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)**.
Actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección, por lo que se trata de una predicción puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Puntaje de Predicción TxGNN | 0.9954 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rosuvastatina (traducción no oficial): «CRESTOR es un inhibidor de la HMG‑CoA reductasa, la enzima limitante de la velocidad que convierte la 3‑hidroxi‑3‑metilglutaril coenzima A en mevalonato, un precursor del colesterol.» Texto original en inglés: "CRESTOR is an inhibitor of HMG‑CoA reductase, the rate-limiting enzyme that converts 3‑hydroxy‑3‑methylglutaryl coenzyme A to mevalonate, a precursor of cholesterol." ([DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee), versión del 2026-09-23; consultado el 2026-11-19). Según la información conocida, la rosuvastatina inhibe la HMG-CoA reductasa, la enzima limitante de la síntesis de colesterol. Con ello reduce el colesterol LDL y, en menor medida, eleva modestamente el colesterol HDL.

El puntaje de 0,9954 parece reflejar la cercanía de ambos elementos dentro de la red del metabolismo lipídico. La deficiencia de CETP se caracteriza por un colesterol HDL marcadamente elevado. En los datos compilados no se identifica una necesidad clínica ni un fundamento terapéutico para reducir el LDL en esta condición.

Por lo tanto, el vínculo entre el fármaco y esta enfermedad es solo una asociación calculada por el modelo. No hay estudios que la respalden, y debe tratarse como una hipótesis sin validar.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin ar-lt-20261225-rosuvastatina-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Rosuvastatina como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00239681](https://clinicaltrials.gov/study/NCT00239681) | JUPITER - Crestor 20mg Versus Placebo in Prevention of Cardiovascular (CV) Events | Phase 3 | Terminated | 17802 | Research Site | 2003-02 – 2008-09 |
| [NCT02586155](https://clinicaltrials.gov/study/NCT02586155) | Effect of RVX000222 on Time to Major Adverse Cardiovascular Events in High-Risk T2DM Subjects With CAD | Phase 3 | Completed | 2425 | Instituto de Investigaciones Clinicas Bahia Blanca · Bioclinica Buenos Aires · Centro Privado de Enfermedades Cardiovasculares y 33 centro(s) más | 2015-11 – 2021-06-21 |
| [NCT00620542](https://clinicaltrials.gov/study/NCT00620542) | CRESTOR Athero Imaging Head to Head IVUS Study | Phase 3 | Completed | 2333 | Research Site | 2008-01 – 2011-06 |
| [NCT00525824](https://clinicaltrials.gov/study/NCT00525824) | 12-week Open-label, Phase IIIb Comparing Efficacy and Safety of Rosuvastatin (CRESTOR™) in Combination With Ezetimibe | Phase 3 | Completed | 1743 | Research Site | 2007-08 – 2008-09 |
| [NCT07216482](https://clinicaltrials.gov/study/NCT07216482) | A Clinical Study of Enlicitide in Participants With High Cholesterol (MK-0616-037) | Phase 3 | Completed | 996 | CEMEDIC ( Site 0201) · Instituto de Investigaciones Clínicas Mar del Plata ( Site 0202) · CIPREC-CIPREC Sede Arenales ( Site 0200) y 4 centro(s) más | 2025-11-11 – 2026-10-27 |
| [NCT06317051](https://clinicaltrials.gov/study/NCT06317051) | Optimising Metabolic Management for People With Human Immunodeficiency Virus (HIV) on Integrase Based Antiretroviral Therapy (ART) | Phase 3 | Active Not Recruiting | 300 | Hospital Ramos Mejía | 2024-12-16 – 2027-12 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :0320001 | 2018-05-31 – 2022-08-05 |
| [NCT00296374](https://clinicaltrials.gov/study/NCT00296374) | Prospective Evaluation of Proteinuria and Renal Function in Diabetic Patients With Progressive Renal Disease | Phase 2 | Completed | 353 | Research Site · Reasearch Site | 2006-02 – 2009-03 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 8 registros; la tabla muestra 8, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-rosuvastatina-1 -->

## Información de Mercado en Argentina

El fármaco figura como comercializado en Argentina, con al menos 20 autorizaciones vigentes de productos de un solo principio activo. La lista puede ser parcial. Algunos ejemplos:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 45251 | SINLIP | 20 mg comp.rec.x 60 | Gador | Vigente |
| 55857 | ROSUVASTATINA RICHET | 10 mg comp.x 30 | Richet | Vigente |
| 50618 | PARASUL | 5 mg comp.x 28 | Sidus | Vigente |
| 23712 | HIPOLIPOL | 5 mg comp.rec.x 28 | Casasco | Vigente |
| 51038 | SINLIP | 40 mg comp.rec.x 30 | Gador | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-rosuvastatina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Rosuvastatina los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Gador | 3 |
| Laboratorio | Sidus | 2 |
| Laboratorio | Temis-Lostaló | 2 |
| Laboratorio | Richet | 1 |
| Laboratorio | Casasco | 1 |
| Laboratorio | Lafedar | 1 |
| Laboratorio | otros 10 valor(es) | 10 |
| Marca comercial | SINLIP | 3 |
| Marca comercial | PARASUL | 2 |
| Marca comercial | ROSUVASTATINA RICHET | 1 |
| Marca comercial | HIPOLIPOL | 1 |
| Marca comercial | TIALIPOL | 1 |
| Marca comercial | NODIS 20 | 1 |
| Marca comercial | otros 11 valor(es) | 11 |
| Principio activo o asociación | rosuvastatina | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-rosuvastatina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. No se encontraron interacciones farmacológicas registradas en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni publicaciones, por lo que el nivel de evidencia es L5. Además, no se aprecia una razón terapéutica para reducir el LDL en una condición caracterizada por HDL elevado.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA).
- Un fundamento clínico o biológico que justifique el uso de una estatina en esta condición.
- Estudios preclínicos o clínicos que evalúen directamente esta enfermedad.
- Información de seguridad del prospecto de ANMAT (advertencias y contraindicaciones).

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 8 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

