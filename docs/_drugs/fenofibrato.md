---
layout: default
title: Fenofibrato
parent: Solo Predicción del Modelo (L5)
nav_order: 174
evidence_level: L5
indication_count: 1
drugbank_id: DB01039
monitor_inn: "Fenofibrate"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-25
description: "Fenofibrato: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nivel de evidencia L5)."
---

# Fenofibrato
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Fenofibrato: Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumen en Una Frase

Fenofibrato es un agonista del receptor PPARα que se comercializa en Argentina y actúa sobre el metabolismo de los lípidos. El modelo TxGNN predice que podría ser útil para la **deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)**. Hasta ahora no hay **ensayos clínicos** registrados y solo existen **3 publicaciones** de tipo mecanístico o preclínico, ninguna de las cuales estudia esta enfermedad en pacientes.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Puntaje de Predicción TxGNN | 0.9961 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

El fenofibrato es un agonista de PPARα que eleva el colesterol HDL y reduce los triglicéridos. Lo hace en parte modulando la remodelación de las lipoproteínas: induce la proteína de transferencia de fosfolípidos (PLTP), aumenta la expresión de apoA-I y apoA-II e incrementa la actividad de la lipoproteína lipasa. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que esta explicación se basa en la literatura citada.

La deficiencia de la proteína de transferencia de ésteres de colesterol (CETP) es una condición genética. Se caracteriza por un HDL-C muy elevado y por una transferencia alterada de ésteres de colesterol entre el HDL y las lipoproteínas con apoB. La relación con el fenofibrato es **indirecta**. La literatura describe sus efectos sobre el metabolismo del HDL y su combinación con un inhibidor de CETP en ratones (PMID 20332533). También describe el agrandamiento del HDL por inducción de PLTP mediada por PPARα (PMID 11342537).

Hay una limitación importante. Quienes tienen deficiencia de CETP ya presentan HDL-C alto, así que elevarlo aún más no es un objetivo terapéutico evidente. No hay evidencia de beneficio clínico del fenofibrato en estos pacientes. El puntaje alto del modelo es una predicción computacional y probablemente refleja cercanía entre redes del metabolismo lipídico, no una relación terapéutica demostrada.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | Estudio preclínico (ratones transgénicos) | J Cardiovasc Pharmacol Ther | En ratones con apoB100 y CETP humanas, la inhibición de CETP con torcetrapib combinada con el agonismo PPARα del fenofibrato modificó el perfil lipídico. No es un estudio en pacientes con deficiencia de CETP. |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | Estudio preclínico/mecanístico (ratones) | J Biol Chem | En ratones, el fenofibrato induce el gen de PLTP, lo que explica el agrandamiento del HDL rico en ésteres de colesterol. |
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | Estudio mecanístico/traslacional | Front Physiol | Analiza la relación entre HDL-C, función del HDL, excreción fecal de colesterol y eflujo de colesterol. Sugiere que la funcionalidad del HDL importa más que su nivel. No aporta evidencia de tratamiento con fenofibrato en deficiencia de CETP. |

Ninguna de estas publicaciones estudia directamente la deficiencia de CETP en pacientes tratados con fenofibrato.

---

<!-- review:begin ar-lt-20261225-fenofibrato-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Fenofibrato como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT01674712](https://clinicaltrials.gov/study/NCT01674712) | A 12-week Study to Compare the Efficacy and Safety of Fixed Combinations of Fenofibrate/Simvastatin 145/20mg and Fenofibrate/Simvastatin 145/40mg Tabl… | Phase 3 | Completed | 575 | Site Reference ID/Investigator# 77961 · Site Reference ID/Investigator# 77957 · Site Reference ID/Investigator# 77958 y 12 centro(s) más | 2012-06 – 2013-10 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :0320001 | 2018-05-31 – 2022-08-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-fenofibrato-1 -->

## Información de Mercado en Argentina

Estado de mercado: ✓ Comercializado. A continuación se listan cinco de las autorizaciones registradas.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 47731 | LIPTUIN | 200 mg cáps.x 30 | Temis-Lostaló | Vigente |
| 52158 | FENOSANE | 200 mg cáps.x 30 | Eczane | Vigente |
| 35060 | CRAVERIL | comp.rec.x 30 | Craveri | Vigente |
| 1289 | PROCETOKEN | 100 mg comp.x 60 | Laboratorios Be | Vigente |
| 28384 | MINUSLIP | 200 mg cáps.x 30 | Teva Argentina | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

---

<!-- review:begin ar-lf-20261225-fenofibrato-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Fenofibrato los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Teva Argentina | 6 |
| Laboratorio | Laboratorios Be | 3 |
| Laboratorio | Richet | 2 |
| Laboratorio | Montpellier | 2 |
| Laboratorio | Francelab | 2 |
| Laboratorio | Temis-Lostaló | 1 |
| Laboratorio | otros 4 valor(es) | 4 |
| Marca comercial | PROCETOKEN | 3 |
| Marca comercial | MINUSLIP | 2 |
| Marca comercial | FENOFIBRATO MICRONIZADO RICHET | 2 |
| Marca comercial | DAUNLIP | 2 |
| Marca comercial | TEMPLARIS | 2 |
| Marca comercial | HIPOSTEROL | 2 |
| Marca comercial | otros 7 valor(es) | 7 |
| Principio activo o asociación | fenofibrato micronizado | 15 |
| Principio activo o asociación | fenofibrato | 2 |
| Principio activo o asociación | atorvastatín+fenofibrato | 2 |
| Principio activo o asociación | ezetimibe+fenofibrato | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-fenofibrato-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
- La predicción se apoya solo en el modelo y en estudios preclínicos o mecanísticos indirectos, sin ensayos clínicos ni estudios en pacientes con esta enfermedad. Por eso el nivel de evidencia es L5.
- Además, no está claro que elevar el HDL sea un objetivo terapéutico en una condición que ya cursa con HDL-C alto.

**Para avanzar se necesita:**
- Evidencia directa en pacientes con deficiencia de CETP, como series de casos o estudios observacionales.
- Una justificación fisiopatológica de qué beneficio clínico se buscaría con el fenofibrato en esta condición.
- Datos detallados del mecanismo de acción.
- Información de seguridad del prospecto local (advertencias y contraindicaciones).

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

