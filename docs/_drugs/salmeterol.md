---
layout: default
title: Salmeterol
parent: Solo Predicción del Modelo (L5)
nav_order: 227
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "SALMETEROL"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "atopic eczema"]
description: "Salmeterol: nueva indicación predicha, malformación respiratoria (respiratory malformation) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Salmeterol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Salmeterol: malformación respiratoria (respiratory malformation)
{: .text-alpha }

## Resumen en Una Frase

Salmeterol es un agonista beta-2 adrenérgico de acción prolongada (broncodilatador inhalado) que se comercializa en Argentina en asociación con otros principios activos.
El modelo TxGNN predice que podría ser efectivo para **malformación respiratoria (respiratory malformation)**, pero la evidencia es muy limitada: **2 ensayos clínicos** relacionados solo de forma indirecta y **8 publicaciones** que no estudian directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | malformación respiratoria (respiratory malformation) |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Salmeterol (traducción no oficial): «El salmeterol es un LABA selectivo. Los estudios in vitro muestran que el salmeterol es al menos 50 veces más selectivo por los adrenorreceptores beta 2 que el albuterol. Aunque los adrenorreceptores beta 2 son los receptores adrenérgicos predominantes en el músculo liso bronquial y los adrenorreceptores beta 1 son los receptores predominantes en el corazón, también existen adrenorreceptores beta 2 en el corazón humano, que constituyen entre el 10% y el 50% del total de adrenorreceptores beta.» Texto original en inglés: "Salmeterol is a selective LABA. In vitro studies show salmeterol to be at least 50 times more selective for beta 2 -adrenoceptors than albuterol. Although beta 2 -adrenoceptors are the predominant adrenergic receptors in bronchial smooth muscle and beta 1 -adrenoceptors are the predominant receptors in the heart, there are also beta 2 -adrenoceptors in the human heart comprising 10% to 50% of the total beta-adrenoceptors." ([DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4), versión del 2022-10-10; consultado el 2026-11-19). Por su clase, salmeterol estimula los receptores beta-2 y produce broncodilatación sostenida; también hay estudios preclínicos que sugieren efectos sobre la función ciliar y la inflamación en otras enfermedades respiratorias.

El análisis no identificó un vínculo mecanístico claro con la malformación respiratoria. El puntaje alto del modelo probablemente refleja asociaciones compartidas con otras enfermedades respiratorias (como fibrosis quística o discinesia ciliar) y no un efecto terapéutico sobre una anomalía estructural.

La broncodilatación podría aliviar síntomas en algunas condiciones relacionadas, pero esto no está respaldado para las malformaciones en sí. La predicción debe considerarse solo una hipótesis computacional.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00005110](https://clinicaltrials.gov/study/NCT00005110) | No aplica | Suspendido | No disponible | Efecto a largo plazo de salmeterol vs. albuterol o placebo en fibrosis quística (6 meses, dos inhalaciones diarias); condición relacionada pero distinta, sin resultados |
| [NCT01681979](https://clinicaltrials.gov/study/NCT01681979) | No aplica | Completado | 1 | Tratamiento del asma en el embarazo y resultados adversos del embarazo; no aborda malformación respiratoria |

## Evidencia de Literatura

Ninguna de las publicaciones estudia directamente la malformación respiratoria.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [34902004](https://pubmed.ncbi.nlm.nih.gov/34902004/) | 2022 | ECA / revisión | JAMA Pediatrics | Corticoides inhalados solos o con beta-agonistas de acción prolongada para la función pulmonar reducida en niños nacidos prematuros |
| [15293609](https://pubmed.ncbi.nlm.nih.gov/15293609/) | 2004 | Estudio cruzado aleatorizado | Eur Respir J | Efecto de salmeterol sobre la respuesta ventilatoria al ejercicio en EPOC |
| [26229457](https://pubmed.ncbi.nlm.nih.gov/26229457/) | 2015 | Revisión | Int J Chron Obstruct Pulmon Dis | Doble broncodilatación en el manejo de la EPOC |
| [20528601](https://pubmed.ncbi.nlm.nih.gov/20528601/) | 2010 | Revisión | J Asthma | Eficacia y seguridad de budesonida/formoterol en asma persistente |
| [22608352](https://pubmed.ncbi.nlm.nih.gov/22608352/) | 2012 | Observacional | Respir Med | Frecuencia de batido ciliar disminuida en células nasales de pacientes con EPOC |
| [30021361](https://pubmed.ncbi.nlm.nih.gov/30021361/) | 2018 | In vitro | Biomed Pharmacother | Extracto de tomillo aumenta la frecuencia de batido ciliar en células de pacientes con EPOC |
| [20703071](https://pubmed.ncbi.nlm.nih.gov/20703071/) | 2010 | Reporte de caso | Arerugi | Discinesia ciliar primaria tratada inicialmente como asma |
| [37327273](https://pubmed.ncbi.nlm.nih.gov/37327273/) | 2023 | Reporte de caso | Medicine | Infección pulmonar por Aspergillus tratada con omalizumab |

<!-- review:begin ar-lt-20261225-salmeterol-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Salmeterol como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT03034915](https://clinicaltrials.gov/study/NCT03034915) | A 24-week Study to Compare Umeclidinium/Vilanterol (UMEC/VI), UMEC and Salmeterol in Subjects With Chronic Obstructive Pulmonary Disease (COPD) | Phase 4 | Completed | 2696 | GSK Investigational Site | 2017-06-16 – 2018-06-18 |
| [NCT02603393](https://clinicaltrials.gov/study/NCT02603393) | Evaluation of the Efficacy and Safety of QVA149 (110/50 μg o.d.) vs Tiotropium (18 µg o.d.) + Salmeterol/Fluticasone Propionate FDC (50/500 µg b.i.d.)… | Phase 4 | Completed | 1053 | Novartis Investigative Site | 2015-11-20 – 2017-07-18 |
| [NCT01110200](https://clinicaltrials.gov/study/NCT01110200) | Chronic Obstructive Pulmonary Disease (COPD) Post-hospitalization Study | Phase 4 | Completed | 639 | GSK Investigational Site | 2010-04-30 – 2012-05-08 |
| [NCT00452348](https://clinicaltrials.gov/study/NCT00452348) | A 12-Month Study Comparing Fluticasone Propionate/Salmeterol (ADVAIR) DISKUS Combination Product 250/50mcg Twice Daily To Fluticasone Propionate (FLOV… | Phase 4 | Completed | 628 | GSK Investigational Site | 2007-05 – 2009-04 |
| [NCT00452699](https://clinicaltrials.gov/study/NCT00452699) | A 12-Month Study Comparing Fluticasone Propionate/Salmeterol (ADVAIR) DISKUS Combination Product 250/50mcg BID To Fluticasone Propionate (FLOVENT) DIS… | Phase 4 | Completed | 621 | GSK Investigational Site | 2007-05 – 2009-05 |
| [NCT01555138](https://clinicaltrials.gov/study/NCT01555138) | Comparison of Indacaterol 150 mcg Once Daily (o.d.) With Salmeterol/Fluticasone Propionate 50 mcg/500 mcg Twice Daily (b.i.d.) | Phase 4 | Completed | 581 | Novartis Investigative Site | 2012-02 – 2014-02 |
| [NCT00542880](https://clinicaltrials.gov/study/NCT00542880) | Evaluation of Onset of Effect in Patients With Severe Chronic Obstructive Pulmonary Disease (COPD) Treated With Symbicort® Compared to Seretide® | Phase 4 | Completed | 442 | Research Site | 2007-09 – 2008-08 |
| [NCT02055352](https://clinicaltrials.gov/study/NCT02055352) | Study to Evaluate Efficacy/Safety of Combination Budesonide/Indacaterol vs Fluticasone/Salmeterol in Patients With COPD | Phase 4 | Completed | 222 | Novartis Investigative Site | 2014-05-30 – 2016-01-26 |
| [NCT00268216](https://clinicaltrials.gov/study/NCT00268216) | Survival Of Subjects With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 6228 | GSK Investigational Site | 2000-09 – 2005-11 |
| [NCT02571777](https://clinicaltrials.gov/study/NCT02571777) | Study to Compare the Efficacy and Safety of QVM149 With QMF149 in Patients With Asthma | Phase 3 | Completed | 3092 | Novartis Investigative Site | 2015-12-08 – 2019-06-14 |
| [NCT02924688](https://clinicaltrials.gov/study/NCT02924688) | A Phase III Parallel Group Study, Comparing the Efficacy, Safety and Tolerability of the Fixed Dose Combination (FDC) of Fluticasone Furoate+Umeclidin… | Phase 3 | Completed | 2436 | GSK Investigational Site | 2016-10-13 – 2019-02-22 |
| [NCT00242775](https://clinicaltrials.gov/study/NCT00242775) | Comparison of the Efficacy/Safety of Symbicort® Turbuhaler®,Seretide™ Diskus™ 50/500 µg & Terbutaline Turbuhaler® 0.4 mg | Phase 3 | Completed | 2100 | Research Site | 2005-05 – 2006-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 24 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-salmeterol-1 -->

## Información de Mercado en Argentina

Todos los productos de estos datos son asociaciones de salmeterol con fluticasona; la lista puede ser parcial. Principales autorizaciones:

<!-- review:begin ar-lic-20261124-salmeterol-1 -->

> **Corrección de verificación (2026-11-24)**: Texto original: «Se registran 20 autorizaciones vigentes, todas de producto con un solo principio activo según los registros; la lista puede ser parcial.» Corregido: según los datos (listado de medicamentos de PAMI), todos los productos de estos datos son asociaciones de salmeterol con fluticasona; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261124-salmeterol-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 43666 | PROAIR BRONQUIAL | 250/25mcg aer.x 120dosis | Montpellier | Vigente |
| 54355 | VETALONE | 250/25 mcg aer.ds.x 120 | Lersan | Vigente |
| 45233 | PROAIR BRONQUIAL 500/50 | cáps.p/inh.x 60+aplic. | Montpellier | Vigente |
| 47968 | FLUTIVENT HFA | 250/25 mcg dosis x 120 | Cassará | Vigente |
| 26250 | SERETIDE DISKUS | 50/500 mcg dosis x 60 | GlaxoSmithKline | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-salmeterol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Salmeterol los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Montpellier | 4 |
| Laboratorio | Cassará | 4 |
| Laboratorio | GlaxoSmithKline | 4 |
| Laboratorio | Denver Farma | 3 |
| Laboratorio | Elea | 2 |
| Laboratorio | Lersan | 1 |
| Laboratorio | otros 2 valor(es) | 2 |
| Marca comercial | FLUTIVENT HFA | 3 |
| Marca comercial | SERETIDE DISKUS | 3 |
| Marca comercial | ASMABRON | 3 |
| Marca comercial | PROAIR BRONQUIAL | 2 |
| Marca comercial | VETALONE | 1 |
| Marca comercial | PROAIR BRONQUIAL 500/50 | 1 |
| Marca comercial | otros 7 valor(es) | 7 |
| Principio activo o asociación | fluticasona+salmeterol | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-salmeterol-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (100 interacciones registradas; ejemplos principales):
  - Mayor: claritromicina.
  - Moderadas: epinefrina, acarbosa, famotidina, isometepteno, albiglutida, alogliptina, canagliflozina, dapagliflozina, empagliflozina, dulaglutida, clorpropamida, dietilpropión, dolasetrón.
  - Menores: corticoides como hidrocortisona, triamcinolona, dexametasona, beclometasona, betametasona y budesonida.

Para advertencias y contraindicaciones consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún estudio citado aborda directamente la malformación respiratoria, el vínculo mecanístico no es claro y el puntaje alto del modelo parece reflejar asociaciones con otras enfermedades respiratorias. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y un fundamento biológico plausible para una anomalía estructural.
- Estudios preclínicos o clínicos que evalúen directamente esta enfermedad.
- Revisión del prospecto aprobado en Argentina para advertencias y contraindicaciones.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4) |
| 2026-11-24 | «de un solo principio activo» → asociaciones con fluticasona | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

