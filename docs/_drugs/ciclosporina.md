---
layout: default
title: Ciclosporina
parent: Solo Predicción del Modelo (L5)
nav_order: 99
evidence_level: L5
indication_count: 7
drugbank_id: DB00091
monitor_inn: "Cyclosporine"
predicted_indications: ["granulomatous disease, chronic, autosomal recessive", "brain aneurysm", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "congenital ichthyosiform erythroderma", "fetal erythroblastosis", "brachydactyly-syndactyly syndrome", "prolapse of lacrimal gland"]
last_modified_at: 2026-11-24
description: "Ciclosporina: nueva indicación predicha, enfermedad granulomatosa crónica autosómica recesiva (granulomatous disease, chronic, autosomal recessive) (nivel de evidencia L5)."
---

# Ciclosporina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Ciclosporina: enfermedad granulomatosa crónica autosómica recesiva (granulomatous disease, chronic, autosomal recessive)
{: .text-alpha }

## Resumen en Una Frase

Ciclosporina es un inmunosupresor que se comercializa en Argentina en formulaciones oftálmicas.
El modelo TxGNN predice que podría ser efectivo para **enfermedad granulomatosa crónica autosómica recesiva (granulomatous disease, chronic, autosomal recessive)**,
pero no hay ensayos clínicos registrados y solo **1 publicación** se relaciona con esta dirección, un estudio de cohorte sobre trasplante de células madre que no evalúa a la ciclosporina como tratamiento de la enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | enfermedad granulomatosa crónica autosómica recesiva (granulomatous disease, chronic, autosomal recessive) |
| Puntaje de Predicción TxGNN | 0.9968 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (4 de 4) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ciclosporina (traducción no oficial): «La ciclosporina es un potente agente inmunosupresor que, en animales, prolonga la supervivencia de trasplantes alogénicos de piel, riñón, hígado, corazón, páncreas, médula ósea, intestino delgado y pulmón. Se ha demostrado que la ciclosporina suprime parte de la inmunidad humoral y, en mayor medida, las reacciones inmunitarias mediadas por células, como el rechazo de aloinjertos, la hipersensibilidad retardada, la encefalomielitis alérgica experimental, la artritis por adyuvante de Freund y la enfermedad de injerto contra huésped, en muchas especies animales y para diversos órganos.» Texto original en inglés: "Cyclosporine is a potent immunosuppressive agent that in animals prolongs survival of allogeneic transplants involving skin, kidney, liver, heart, pancreas, bone marrow, small intestine, and lung. Cyclosporine has been demonstrated to suppress some humoral immunity and to a greater extent, cell-mediated immune reactions such as allograft rejection, delayed hypersensitivity, experimental allergic encephalomyelitis, Freund’s adjuvant arthritis, and graft versus host disease in many animal species for a variety of organs." ([DailyMed: Cyclosporine, Modfied (cyclosporine) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5baaf78c-90f6-abcf-52c8-814490f3cf9f), versión del 2026-09-10; consultado el 2026-11-19). Según la información conocida, la ciclosporina es un inhibidor de la calcineurina (vía NFAT) que suprime la activación de los linfocitos T.

La enfermedad granulomatosa crónica es un defecto de la NADPH oxidasa de los fagocitos. La ciclosporina no tiene un efecto corrector conocido sobre este defecto. Cualquier vínculo es indirecto, a través de la inmunosupresión posterior a un trasplante de células madre hematopoyéticas.

Además, la ciclosporina podría aumentar el riesgo de infecciones en un grupo de pacientes que ya es susceptible a ellas. Por eso la predicción debe considerarse con mucha cautela: el puntaje del modelo no está respaldado por estudios que evalúen directamente este fármaco en la enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [22078471](https://pubmed.ncbi.nlm.nih.gov/22078471/) | 2012 | Cohorte | The Journal of Allergy and Clinical Immunology | Supervivencia excelente tras trasplante de células madre de donante hermano o no emparentado en enfermedad granulomatosa crónica; no estudia la ciclosporina como tratamiento de la enfermedad. |

**Nivel de evidencia:** L5. El único estudio citado trata del trasplante de células madre y no estudia directamente a la ciclosporina en esta enfermedad, por lo que no se alcanza un nivel superior.

<!-- review:begin ar-lt-20261225-ciclosporina-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ciclosporina como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT01114529](https://clinicaltrials.gov/study/NCT01114529) | Efficacy, Safety and Evolution of Cardiovascular Parameters in Renal Transplant Recipients | Phase 3 | Completed | 828 | Novartis Investigative Site | 2010-08-09 – 2014-10-30 |
| [NCT00256750](https://clinicaltrials.gov/study/NCT00256750) | Belatacept Evaluation of Nephroprotection and Efficacy as First-line Immunosuppression (BENEFIT) | Phase 3 | Completed | 738 | Local Institution | 2005-03 – 2015-04 |
| [NCT00300274](https://clinicaltrials.gov/study/NCT00300274) | Efficacy and Safety of Everolimus in Recipients of Heart Transplants to Prevent Acute and Chronic Rejection | Phase 3 | Completed | 721 | Sanatorio Parque · Fundacion Favalaro | 2006-01 – 2011-07 |
| [NCT01820572](https://clinicaltrials.gov/study/NCT01820572) | A Study in Maintenance Kidney Transplant Recipients Following Conversion to Nulojix® (Belatacept)-Based | Phase 3 | Completed | 446 | Local Institution | 2013-03-27 – 2019-10-24 |
| [NCT04877288](https://clinicaltrials.gov/study/NCT04877288) | A Study to Evaluate the Benefits and Risks of Conversion of Existing Adolescent Kidney Transplant Recipients Aged 12 to <18 Years to a Belatacept-base… | Phase 3 | Recruiting | 102 | Hospital Italiano de Buenos Aires · Instituto de Trasplantes y Alta Complejidad | 2021-07-21 – 2034-06-30 |
| [NCT00504543](https://clinicaltrials.gov/study/NCT00504543) | Efficacy, Safety and Tolerability of AEB071 Versus Cyclosporine in the Novo Renal Transplant Recipients | Phase 2 | Completed | 311 | Argentina · Novartis Investigative Site | 2007-07 – 2011-04 |
| [NCT00820911](https://clinicaltrials.gov/study/NCT00820911) | Efficacy and Safety of AEB071 Versus Cyclosporine in de Novo Renal Transplant Recipients | Phase 2 | Completed | 175 | Novartis Investigative Site | 2008-09 – 2012-07 |
| [NCT00402168](https://clinicaltrials.gov/study/NCT00402168) | A Study of BMS-224818 (Belatacept) in Patients Who Have Undergone a Kidney Transplant and Are Currently on Stable Cyclosporine or Tacrolimus Regimen W… | Phase 2 | Completed | 173 | Local Institution | 2007-01 – 2013-06 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 8 registros; la tabla muestra 8, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-ciclosporina-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 42509 | RESTASIS | viales x 30 unid.x 0.4ml | Abbvie | Vigente |
| 55823 | INMUNOSPORIN 0.1% | sol.oft.x 5 ml | Elea | Vigente |
| 51198 | CIPOS 0.1 | sol.oft.x 5 ml | Max Vision | Vigente |
| 47768 | CLOSPORIL 0.1% | gts.oft.x 5 ml | Poen | Vigente |

La tabla muestra los 4 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de un solo principio activo; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección. Los registros locales no incluyen texto de indicación aprobada.

<!-- review:begin ar-lic-20261201s-ciclosporina-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Las cuatro autorizaciones están vigentes y corresponden a productos de un solo principio activo.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-ciclosporina-1 -->

<!-- review:begin ar-lf-20261225-ciclosporina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Ciclosporina los datos contienen 4 producto(s): 4 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Abbvie | 1 |
| Laboratorio | Elea | 1 |
| Laboratorio | Max Vision | 1 |
| Laboratorio | Poen | 1 |
| Marca comercial | RESTASIS | 1 |
| Marca comercial | INMUNOSPORIN 0.1% | 1 |
| Marca comercial | CIPOS 0.1 | 1 |
| Marca comercial | CLOSPORIL 0.1% | 1 |
| Principio activo o asociación | ciclosporina | 4 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 4 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-ciclosporina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos y la única publicación disponible no estudia a la ciclosporina en esta enfermedad. Además, no hay un vínculo mecanístico plausible y existe un riesgo teórico de aumentar las infecciones en estos pacientes. Las formulaciones locales son oftálmicas, lo que tampoco es compatible con una indicación sistémica.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de las advertencias y contraindicaciones del prospecto de ANMAT
- Estudios que evalúen directamente la ciclosporina en la enfermedad granulomatosa crónica
- Análisis de compatibilidad de vías de administración, dado que las presentaciones locales son oftálmicas
- Evaluación del riesgo de infecciones en pacientes con inmunodeficiencia de fagocitos

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-06 | Eliminado: «La consulta a ANMAT/TFDA devolvió `result_count: 0` para el nombre INN "CICLOSPORINA". Esto puede deberse a que el fármaco está registrado b» | Ya no aparece tras regenerar el informe (2026-11-16: The report was regenerated on 2026-11-16 with new predictions; this sentence is no longer on the page; antes: Corregido) | [PAMI – Medicamentos para entidades (datos abiertos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-11-06 | Eliminado: «TFDA o» | Ya no aparece tras regenerar el informe (2026-11-16: The report was regenerated on 2026-11-16 with new predictions; this sentence is no longer on the page; antes: Corregido) | [PAMI – Medicamentos para entidades (datos abiertos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cyclosporine, Modfied (cyclosporine) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5baaf78c-90f6-abcf-52c8-814490f3cf9f) |
| 2026-12-01 | «las cuatro vigentes» → monofármaco; cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 4 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 8 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

