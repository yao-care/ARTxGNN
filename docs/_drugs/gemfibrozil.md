---
layout: default
title: Gemfibrozil
parent: Solo Predicción del Modelo (L5)
nav_order: 151
evidence_level: L5
indication_count: 9
monitor_inn: "GEMFIBROZIL"
predicted_indications: ["rheumatoid arthritis", "multiple endocrine neoplasia", "HIV infectious disease", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "methemoglobinemia, alpha type", "sclerosing cholangitis", "methemoglobin reductase deficiency"]
last_modified_at: 2026-11-25
description: "Gemfibrozil: nueva indicación predicha, Artritis reumatoide (rheumatoid arthritis) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 8 (en el listado vigente: 8)"
---

# Gemfibrozil
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Gemfibrozil: inhibidor de lípidos agonista de PPAR-alfa → artritis reumatoide (rheumatoid arthritis)
{: .text-alpha }

## Resumen en Una Frase

Gemfibrozil es un fármaco hipolipemiante que actúa sobre los receptores PPAR-alfa. El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide (rheumatoid arthritis)**, pero actualmente no hay ensayos clínicos registrados y solo existe literatura indirecta (modelos animales y estudios con otros fibratos), por lo que la evidencia es muy limitada.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Artritis reumatoide (rheumatoid arthritis) |
| Puntaje de Predicción TxGNN | 0,9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (8 de 8) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 8 (vigentes: 8) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Gemfibrozil (traducción no oficial): «El gemfibrozilo es un agente regulador de los lípidos que disminuye los triglicéridos séricos y el colesterol de las lipoproteínas de muy baja densidad (VLDL), y aumenta el colesterol de las lipoproteínas de alta densidad (HDL). Si bien pueden observarse disminuciones moderadas del colesterol total y del colesterol de las lipoproteínas de baja densidad (LDL) con el tratamiento con gemfibrozilo, el tratamiento de pacientes con triglicéridos elevados debido a hiperlipoproteinemia de tipo IV a menudo produce un aumento del colesterol LDL.» Texto original en inglés: "Gemfibrozil is a lipid regulating agent which decreases serum triglycerides and very low density lipoprotein (VLDL) cholesterol, and increases high density lipoprotein (HDL) cholesterol. While modest decreases in total and low density lipoprotein (LDL) cholesterol may be observed with gemfibrozil therapy, treatment of patients with elevated triglycerides due to Type IV hyperlipoproteinemia often results in a rise in LDL-cholesterol." ([DailyMed: gemfibrozil prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5501438d-5247-4f2a-8e15-085276d01725), versión del 2026-11-10; consultado el 2026-11-19). Según la información conocida, gemfibrozil es un agonista de PPAR-alfa, una clase de fármacos que regula el metabolismo de los lípidos.

Mecanísticamente, la activación de PPAR podría reducir citocinas proinflamatorias y modular respuestas de los linfocitos T (por ejemplo, la regulación de Foxp3), algo plausible en una artritis autoinmune. Sin embargo, este razonamiento es indirecto.

Los datos compilados incluyen un estudio en modelo experimental de artritis con bezafibrato (otro fibrato, agonista pan-PPAR) y un trabajo de 2019 en ratas con artritis inducida por adyuvante que combina gemfibrozil con una dosis reducida de esteroides. Ningún estudio evalúa directamente gemfibrozil en pacientes con artritis reumatoide. Por ello, el nivel de evidencia se mantiene en L5, ya que ninguna publicación citada estudia esta enfermedad en humanos con el fármaco.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [30074417](https://pubmed.ncbi.nlm.nih.gov/30074417/) | 2019 | Preclínico (modelo en ratas) | Modern Rheumatology | Gemfibrozil combinado con una dosis reducida de prednisolona en artritis inducida por adyuvante en ratas; se evaluó si logra un control similar al de la dosis completa de esteroides |
| [41207105](https://pubmed.ncbi.nlm.nih.gov/41207105/) | 2026 | Preclínico (otro fibrato) | International Immunopharmacology | Bezafibrato, agonista pan-PPAR, atenúa la artritis experimental mediante la modulación de vías inflamatorias dependientes de PPAR, con énfasis en PPAR-γ |
| [20083653](https://pubmed.ncbi.nlm.nih.gov/20083653/) | 2010 | Preclínico (mecanístico) | Journal of Immunology | Estudio sobre la regulación de Foxp3 en linfocitos T por óxido nítrico; relación solo mecanística e indirecta |
| [18039017](https://pubmed.ncbi.nlm.nih.gov/18039017/) | 2007 | Revisión | American Journal of Clinical Dermatology | Revisión sobre eritema palmar; no es relevante para gemfibrozil en artritis reumatoide |

---

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 13209 | LOPID UD | 900 mg comp.x 15 | Pfizer | Vigente |
| 13210 | LOPID UD | 900 mg comp.x 30 | Pfizer | Vigente |
| 6327 | LOPID 600 | comp.x 60 | Pfizer | Vigente |
| 6326 | LOPID 600 | comp.x 30 | Pfizer | Vigente |
| 45027 | HIPOLIXAN 900 | comp.x 30 | Bagó | Vigente |

La tabla muestra 5 de los 8 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Se muestran las autorizaciones principales; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-gemfibrozil-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Se muestran las 5 autorizaciones principales; todas las autorizaciones registradas están vigentes.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-gemfibrozil-1 -->

---

<!-- review:begin ar-lf-20261225-gemfibrozil-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Gemfibrozil los datos contienen 8 producto(s): 8 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Pfizer | 4 |
| Laboratorio | Bagó | 2 |
| Laboratorio | Duncan | 1 |
| Laboratorio | Vannier | 1 |
| Marca comercial | LOPID UD | 2 |
| Marca comercial | LOPID 600 | 2 |
| Marca comercial | HIPOLIXAN 900 | 1 |
| Marca comercial | HIPOLIXAN 600 | 1 |
| Marca comercial | GEDUN | 1 |
| Marca comercial | GEMFIBROZIL VANNIER 600 | 1 |
| Principio activo o asociación | gemfibrozil | 8 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 8 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-gemfibrozil-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron interacciones de nivel mayor con eluxadoline, loperamida, pioglitazona, repaglinida, rosuvastatina y simvastatina. Con las estatinas existe un riesgo particular de miopatía y rabdomiólisis. También hay interacciones de nivel moderado con clorpropamida, nateglinida, rosiglitazona, rifaximina, ácido quenodesoxicólico, tolazamida y diversas insulinas (aspart, degludec, detemir, glargina, glulisina, humana).

Para el resto de la información de seguridad (advertencias y contraindicaciones), consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Pese al puntaje alto de predicción (0,9990), no existen ensayos clínicos ni estudios en humanos que evalúen gemfibrozil en artritis reumatoide; la única base son datos preclínicos e indirectos. No hay evidencia suficiente para avanzar.

**Para avanzar se necesita:**
- Estudios preclínicos que evalúen directamente gemfibrozil (no otros fibratos) en modelos de artritis reumatoide, con diseño metodológico verificable
- Datos detallados del mecanismo de acción aplicables a la inflamación articular
- Revisión del prospecto de ANMAT para completar advertencias y contraindicaciones
- Evaluación de seguridad en una población con artritis reumatoide, que suele recibir medicación concomitante con posibles interacciones

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: gemfibrozil prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5501438d-5247-4f2a-8e15-085276d01725) |
| 2026-12-01 | «todas vigentes» → cifras y estado en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 8 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

