---
layout: default
title: Desvenlafaxina
parent: Solo Predicción del Modelo (L5)
nav_order: 130
evidence_level: L5
indication_count: 8
drugbank_id: DB06700
monitor_inn: "Desvenlafaxine"
predicted_indications: ["obsessive-compulsive disorder", "schizotypal personality disorder", "schizoid personality disorder", "paranoid personality disorder", "histrionic personality disorder (disease)", "Ohdo syndrome and variants", "benign paroxysmal torticollis of infancy", "agoraphobia"]
last_modified_at: 2026-11-24
description: "Desvenlafaxina: nueva indicación predicha, Trastorno obsesivo-compulsivo (obsessive-compulsive disorder) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 16 (en el listado vigente: 16)"
---

# Desvenlafaxina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Desvenlafaxina: Trastorno obsesivo-compulsivo (obsessive-compulsive disorder)
{: .text-alpha }

## Resumen en Una Frase

Desvenlafaxina es un inhibidor de la recaptación de serotonina y noradrenalina (IRSN), metabolito activo de la venlafaxina.
El modelo TxGNN predice que podría ser efectiva para **Trastorno obsesivo-compulsivo (obsessive-compulsive disorder)**, pero no hay ensayos clínicos registrados y solo se dispone de **3 publicaciones** de contexto (revisiones y estudios sobre otras condiciones), ninguna de las cuales estudia directamente a la desvenlafaxina en esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno obsesivo-compulsivo (obsessive-compulsive disorder) |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (16 de 16) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 16 (vigentes: 16) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Desvenlafaxina es un IRSN y el metabolito activo de la venlafaxina. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Desvenlafaxina (traducción no oficial): «Se desconoce el mecanismo exacto de la acción antidepresiva de la desvenlafaxina, pero se cree que está relacionado con la potenciación de la serotonina y la norepinefrina en el sistema nervioso central mediante la inhibición de su recaptación. Los estudios no clínicos han demostrado que la desvenlafaxina es un IRSN potente y selectivo.» Texto original en inglés: "The exact mechanism of the antidepressant action of desvenlafaxine is unknown, but is thought to be related to the potentiation of serotonin and norepinephrine in the central nervous system, through inhibition of their reuptake. Non-clinical studies have shown that desvenlafaxine is a potent and selective SNRI." ([DailyMed: Pristiq Extended-Release (desvenlafaxine succinate) prescribing information, Wyeth Pharmaceuticals LLC, a subsidiary of Pfizer Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f43610c-f290-46ea-d186-4f998ed99fce), versión del 2026-04-28; consultado el 2026-11-19). Según la información conocida, la inhibición de la recaptación de serotonina es la base farmacológica del tratamiento del trastorno obsesivo-compulsivo (ISRS, clomipramina), por lo que existe una plausibilidad a nivel de clase.

La venlafaxina, fármaco emparentado, tiene algunos datos de apoyo en este trastorno, pero para la desvenlafaxina no hay evidencia directa. El puntaje alto (0,9991) refleja la cercanía en la red del modelo con otros agentes serotoninérgicos y no constituye evidencia clínica.

Por ello, aunque el vínculo mecanístico es verosímil, la hipótesis sigue siendo una pregunta de investigación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24766145](https://pubmed.ncbi.nlm.nih.gov/24766145/) | 2014 | Revisión | Expert Opinion on Pharmacotherapy | Revisión de estudios doble ciego de antidepresivos con marcado efecto serotoninérgico en el trastorno obsesivo-compulsivo; confirma el papel clave del sistema serotoninérgico. No evalúa desvenlafaxina. |
| [40224942](https://pubmed.ncbi.nlm.nih.gov/40224942/) | 2025 | ECA | Psychiatry and Clinical Psychopharmacology | Aumento con risperidona en trastorno de síntomas somáticos resistente a antidepresivos; menciona el trastorno obsesivo-compulsivo solo como contexto. |
| [36686097](https://pubmed.ncbi.nlm.nih.gov/36686097/) | 2022 | Revisión | Cureus | Revisión sobre depresión posparto; menciona el trastorno obsesivo-compulsivo como complicación posterior para la madre. |

<!-- review:begin ar-lt-20261225-desvenlafaxina-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Desvenlafaxina como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT04448431](https://clinicaltrials.gov/study/NCT04448431) | Comparison of Vortioxetine and Desvenlafaxine in Adult Patients Suffering From Depression | Phase 4 | Completed | 605 | Clinica Privada Banfield · Cenydet-Centro Neurobiologico Y De Estres Traumatico-Biopsychomedical Research Group Srl · Fundacion para el Estudio y Tratamiento de las enfermedades mentales FETEM y 11 centro(s) más | 2020-06-18 – 2022-02-04 |
| [NCT00406640](https://clinicaltrials.gov/study/NCT00406640) | Study Evaluating Desvenlafaxine Succinate Sustained Release (DVS SR) vs. Escitalopram in Postmenopausal Women | Phase 3 | Completed | 595 | Buenos Aires · La Plata · Mendoza | 2006-12 – 2008-10 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-desvenlafaxina-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 49725 | DROSIX | 50 mg comp.lib.prol.x 30 | Baliarda | Vigente |
| 49726 | DROSIX | 100mg comp.lib.prol.x 30 | Baliarda | Vigente |
| 48450 | PRISTIQ | 100mg comp.lib.prol.x 30 | Pfizer | Vigente |
| 50767 | DESLAFAX | 100 mg comp.acc.prol.x30 | Gador | Vigente |
| 48874 | PRISTIQ | 50 mg comp.lib.prol.x 60 | Pfizer | Vigente |

La tabla muestra 5 de los 16 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-desvenlafaxina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Desvenlafaxina los datos contienen 16 producto(s): 16 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Roemmers | 4 |
| Laboratorio | Pfizer | 3 |
| Laboratorio | Baliarda | 2 |
| Laboratorio | Gador | 2 |
| Laboratorio | Bagó | 2 |
| Laboratorio | Adium | 2 |
| Laboratorio | otros 1 valor(es) | 1 |
| Marca comercial | IXIUM | 4 |
| Marca comercial | PRISTIQ | 3 |
| Marca comercial | DROSIX | 2 |
| Marca comercial | DESLAFAX | 2 |
| Marca comercial | FAPRIS | 2 |
| Marca comercial | ALFAXIN 100 | 1 |
| Marca comercial | otros 2 valor(es) | 2 |
| Principio activo o asociación | desvenlafaxina | 16 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 16 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-desvenlafaxina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ningún estudio que evalúe directamente la desvenlafaxina en el trastorno obsesivo-compulsivo; el puntaje del modelo solo indica cercanía con otros fármacos serotoninérgicos y no sustituye la evidencia clínica. Por ello el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la desvenlafaxina
- Revisión sistemática de la evidencia con venlafaxina y otros IRSN en trastorno obsesivo-compulsivo
- Ensayos clínicos o estudios que evalúen directamente la desvenlafaxina en esta enfermedad
- Información de seguridad del prospecto aprobado por ANMAT (advertencias y contraindicaciones)

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Pristiq Extended-Release (desvenlafaxine succinate) prescribing information, Wyeth Pharmaceuticals LLC, a subsidiary of Pfizer Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f43610c-f290-46ea-d186-4f998ed99fce) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 16 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

