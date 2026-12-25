---
layout: default
title: Heparin
parent: Solo Predicción del Modelo (L5)
nav_order: 157
evidence_level: L5
indication_count: 2
monitor_inn: "heparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets"]
last_modified_at: 2026-11-24
description: "Heparin: nueva indicación predicha, trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency… (nivel de evidencia L5). Indicación original: No consta …"
---

# Heparin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Heparina: anticoagulante que potencia la antitrombina → trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## Resumen en Una Frase

La heparina es un anticoagulante que actúa potenciando la antitrombina e inhibiendo la trombina y el factor Xa.
El modelo TxGNN predice que podría ser útil para **trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive) |
| Puntaje de Predicción TxGNN | 0,9929 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Heparin (traducción no oficial): «La heparina interactúa con la proteína plasmática de origen natural antitrombina III e induce un cambio conformacional que potencia notablemente la actividad inhibidora de serina proteasas de la antitrombina III, con lo que inhibe los factores de coagulación activados que participan en la secuencia final, en particular Xa y IIa. Pequeñas cantidades de heparina inhiben el factor Xa, y cantidades mayores inhiben la trombina (factor IIa).» Texto original en inglés: "Heparin interacts with the naturally occurring plasma protein, antithrombin III, to induce a conformational change, which markedly enhances the serine protease activity of antithrombin III, thereby inhibiting the activated coagulation factors involved in the closing sequence, particularly Xa and IIa. Small amounts of heparin inhibit Factor Xa, and larger amounts inhibit thrombin (Factor IIa)." ([DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e), versión del 2026-05-25; consultado el 2026-11-19). Según el conocimiento general, la heparina potencia la antitrombina e inhibe la trombina y el factor Xa, lo que reduce la generación de trombina.

La deficiencia grave congénita de proteína C provoca una generación descontrolada de trombina y trombosis microvascular (por ejemplo, púrpura fulminante neonatal). Como la heparina actúa sobre esa misma vía de coagulación, existe una justificación mecanística plausible. El puntaje elevado (0,9929) probablemente refleja esa cercanía fisiopatológica.

Sin embargo, no se recuperaron ensayos ni literatura que apoyen la predicción. En la práctica, la anticoagulación en esta deficiencia suele manejarse con reposición de proteína C y/o antagonistas de la vitamina K, por lo que el valor añadido de la heparina no está verificado.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin ar-lt-20261225-heparin-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Heparin como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00790907](https://clinicaltrials.gov/study/NCT00790907) | Fondaparinux Trial With Unfractionated Heparin (UFH) During Revascularization in Acute Coronary Syndromes (ACS) | Phase 4 | Completed | 3235 | GSK Investigational Site | 2009-02 – 2010-05 |
| [NCT04530578](https://clinicaltrials.gov/study/NCT04530578) | Nebulized Heparin in Severe Acute Respiratory Syndrome COVID-19 | Phase 4 | Unknown | 200 | Clinica San Camilo | 2020-06-01 – 2021-06-01 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Investigational Site 1100 · Investigational Site 1103 · Investigational Site 1106 y 4 centro(s) más | 2009-10 – 2013-04 |
| [NCT04635241](https://clinicaltrials.gov/study/NCT04635241) | Inhaled Heparin for Hospitalised COVID-19 Patients | Phase 2/3 | Completed | 485 | San Camilo Clinic | 2020-06-01 – 2025-01-18 |
| [NCT04655586](https://clinicaltrials.gov/study/NCT04655586) | Assessing Safety, Hospitalization and Efficacy of rNAPc2 in COVID-19 | Phase 2/3 | Completed | 160 | ARCA Investigational Site #127 · ARCA Investigational Site #130 · ARCA Investigational Site #112 y 5 centro(s) más | 2020-12-10 – 2022-03-07 |
| [NCT00062803](https://clinicaltrials.gov/study/NCT00062803) | SR34006 Compared to Vitamin K Antagonist (VKA) in the Treatment of Pulmonary Embolism | Phase 3 | Completed | – | Buenos Aires | 2003-06 – 2005-10 |
| [NCT00317395](https://clinicaltrials.gov/study/NCT00317395) | Study of Otamixaban Versus Unfractionated Heparin (UFH) and Eptifibatide in Non-ST Elevation Acute Coronary Syndrome | Phase 2 | Completed | 3241 | Sanofi-Aventis Administrative Office | 2006-06 – 2009-03 |
| [NCT02981472](https://clinicaltrials.gov/study/NCT02981472) | A Study of the Safety and Pharmacokinetics of Apixaban Versus Vitamin K Antagonist (VKA) or Low Molecular Weight Heparin (LMWH) in Pediatric Subjects… | Phase 2 | Completed | 192 | Local Institution | 2017-01-19 – 2021-10-18 |
| [NCT00715455](https://clinicaltrials.gov/study/NCT00715455) | Feasibility and Safety Study Comparing REG1 Anticoagulation System With Unfractionated Heparin in Elective PCI | Phase 2 | Completed | 26 | H. Italiano | 2007-10 – 2008-10 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 9 registros; la tabla muestra 9, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-heparin-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 42347 | HEPATRIET | gel tópico x 60 g | Craveri | Vigente |
| 44887 | CYCLOPARIN | gel tópico x 60 g | Siegfried | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos corresponden a formulaciones tópicas (gel), no a presentaciones sistémicas; el estado de cada uno está en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-heparin-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Ambas autorizaciones están vigentes y corresponden a formulaciones tópicas (gel), no a presentaciones sistémicas.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-heparin-1 -->

<!-- review:begin ar-lf-20261225-heparin-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Heparin los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Craveri | 1 |
| Laboratorio | Siegfried | 1 |
| Marca comercial | HEPATRIET | 1 |
| Marca comercial | CYCLOPARIN | 1 |
| Principio activo o asociación | heparina sódica | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-heparin-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas** (614 interacciones registradas; principales de nivel moderado):
- Ácido acetilsalicílico
- Antidiabéticos: clorpropamida, glimepirida, repaglinida, nateglinida, tolazamida, glipizida, gliburida, acetohexamida, tolbutamida
- Anorexígenos: fenfluramina, dexfenfluramina, sibutramina

Consultar el prospecto para el resto de la información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos ni publicaciones que estudien esta enfermedad. Además, las únicas presentaciones locales son geles tópicos, que no son compatibles con el uso sistémico necesario para esta condición.

**Para avanzar se necesita:**
- Estudios clínicos o series de casos de heparina en deficiencia grave de proteína C
- Comparación con el tratamiento estándar (reposición de proteína C, antagonistas de la vitamina K)
- Datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones)
- Evaluación de la disponibilidad de una formulación sistémica en Argentina

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |
| 2026-12-01 | «ambas vigentes, gel» → formulaciones tópicas (gel); estado en la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 9 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

