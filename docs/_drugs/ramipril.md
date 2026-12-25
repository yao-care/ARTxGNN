---
layout: default
title: Ramipril
parent: Solo Predicción del Modelo (L5)
nav_order: 222
evidence_level: L5
indication_count: 9
monitor_inn: "RAMIPRIL"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "brain stem infarction", "Prinzmetal angina", "intracerebral hemorrhage", "ABri amyloidosis", "cerebral artery occlusion"]
last_modified_at: 2026-11-24
description: "Ramipril: nueva indicación predicha, Hipertensión pulmonar por enfermedad pulmonar y/o hipoxia (pulmonary hypertension owing to lung disease and/or hypoxia) (nivel de evidencia L5). Indicación origin…"
---

# Ramipril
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

## Ramipril: inhibidor de la enzima convertidora de angiotensina (ECA) → hipertensión pulmonar por enfermedad pulmonar y/o hipoxia (pulmonary hypertension owing to lung disease and/or hypoxia)
{: .text-alpha }

## Resumen en Una Frase

Ramipril es un inhibidor de la enzima convertidora de angiotensina (ECA) que se comercializa en Argentina.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar por enfermedad pulmonar y/o hipoxia (pulmonary hypertension owing to lung disease and/or hypoxia)**,
pero actualmente no hay ensayos clínicos registrados y solo existe un estudio preclínico en ratas que aborda directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipertensión pulmonar por enfermedad pulmonar y/o hipoxia (pulmonary hypertension owing to lung disease and/or hypoxia) |
| Puntaje de Predicción TxGNN | 0,9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (9 de 9) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 9 (vigentes: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ramipril (traducción no oficial): «El ramipril y el ramiprilato inhiben la ECA en seres humanos y en animales. La enzima convertidora de angiotensina es una peptidil dipeptidasa que cataliza la conversión de la angiotensina I en la sustancia vasoconstrictora angiotensina II. La angiotensina II también estimula la secreción de aldosterona por la corteza suprarrenal.» Texto original en inglés: "Ramipril and ramiprilat inhibit ACE in human subjects and animals. Angiotensin converting enzyme is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59), versión del 2026-11-11; consultado el 2026-11-19). Con base en el conocimiento general, ramipril inhibe la ECA y reduce la formación de angiotensina II, un vasoconstrictor que participa en la remodelación vascular.

Un estudio preclínico de 1996 (PMID 9200213) en ratas expuestas a hipoxia crónica durante tres semanas y tratadas con ramipril (10 mg/kg diarios) mostró menor presión de perfusión basal en el pulmón aislado. Esto sugiere que la inhibición de la ECA atenúa los efectos de la hipoxia crónica sobre los vasos pulmonares, lo que respalda el vínculo mecanístico con esta predicción.

Sin embargo, el resto de los artículos recuperados tratan temas indirectamente relacionados (infarto de miocardio, pérdida capilar renal, necrosis cerebral por radiación, entre otros). No hay evidencia en humanos, y el puntaje elevado del modelo es solo una predicción computacional.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9200213](https://pubmed.ncbi.nlm.nih.gov/9200213/) | 1996 | Preclínico (animal) | Physiological research | En ratas con hipoxia crónica, ramipril redujo la presión de perfusión pulmonar basal y atenuó los efectos de la hipoxia sobre los vasos pulmonares |
| [12069940](https://pubmed.ncbi.nlm.nih.gov/12069940/) | 2002 | Preclínico (animal) | Am J Physiol Regul Integr Comp Physiol | Función cardíaca ante hipoxia-reoxigenación en ratas transgénicas con renina-angiotensinógeno; relación indirecta |
| [15671045](https://pubmed.ncbi.nlm.nih.gov/15671045/) | 2005 | Preclínico/tejido humano | Eur Heart J | Aumento de la expresión de ECA2 tras infarto de miocardio en ratas y humanos; relación indirecta |
| [19380417](https://pubmed.ncbi.nlm.nih.gov/19380417/) | 2009 | Preclínico (animal) | Cardiovasc Res | La inhibición de la ECA favorece las células progenitoras endoteliales en sobrecarga de presión cardíaca; relación indirecta |
| [18464162](https://pubmed.ncbi.nlm.nih.gov/18464162/) | 2008 | Preclínico (animal) | Microcirculation | Ramipril o valsartán atenúan la pérdida de capilares peritubulares; relación indirecta |
| [24907870](https://pubmed.ncbi.nlm.nih.gov/24907870/) | 2014 | Preclínico (animal) | Basic Res Cardiol | Activación de guanilil ciclasa soluble tras infarto frente a inhibición de la ECA; relación indirecta |

<!-- review:begin ar-lt-20261225-ramipril-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ramipril como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00153101](https://clinicaltrials.gov/study/NCT00153101) | Effectiveness and Safety of Ramipril Alone Compared With Telmisartan Alone and in Combination With Ramipril in Patients at High Risk for Cardiovascula… | Phase 4 | Completed | 31546 | 502.373.350 Boehringer Ingelheim Investigational Site · 502.373.351 Boehringer Ingelheim Investigational Site · 502.373.352 Boehringer Ingelheim Investigational Site y 21 centro(s) más | 2001-11 |
| [NCT00631917](https://clinicaltrials.gov/study/NCT00631917) | A Study Evaluating the Gastrointestinal (GI) Safety and Tolerability of Aliskiren Compared to Ramipril in Essential Hypertension | Phase 4 | Completed | 774 | Investigative Site | 2008-02 – 2009-09 |
| [NCT00507845](https://clinicaltrials.gov/study/NCT00507845) | Use of Ramipril and Felodipine Combination Therapy in Hypertension: An Effectiveness Study With Local Patients in Argentina | Phase 4 | Completed | 271 | Sanofi-aventis administrative office | 2007-06 |
| [NCT00502242](https://clinicaltrials.gov/study/NCT00502242) | Study Evaluating The Effect Of Ramipril On Urinary Protein Excretion In Renal Transplant Patients Converted To Sirolimus | Phase 4 | Completed | 229 | Pfizer Investigational Site | 2007-12 – 2013-09 |
| [NCT02924727](https://clinicaltrials.gov/study/NCT02924727) | Prospective ARNI vs ACE Inhibitor Trial to DetermIne Superiority in Reducing Heart Failure Events After MI | Phase 3 | Completed | 5669 | Novartis Investigative Site | 2016-12-09 – 2021-02-26 |
| [NCT01321255](https://clinicaltrials.gov/study/NCT01321255) | Fixed Dose Combination Drug (Polypill)for Secondary Cardiovascular Prevention. | Phase 3 | Completed | 2118 | Sanatorio Güemes · CENUDIAB · Centro Médico GEA 3 Privado y 21 centro(s) más | 2012-01 – 2014-06 |
| [NCT00281593](https://clinicaltrials.gov/study/NCT00281593) | Telmisartan (Micardis) and Ramipril (Altace) - Factorial Design Study for the Treatment of Hypertension | Phase 3 | Completed | 1354 | 1236.1.601 Boehringer Ingelheim Investigational Site · 1236.1.604 Boehringer Ingelheim Investigational Site · 1236.1.605 Boehringer Ingelheim Investigational Site y 18 centro(s) más | 2006-04 |
| [NCT00389519](https://clinicaltrials.gov/study/NCT00389519) | A Study of the Effectiveness and Safety of Ramipril in the Treatment of Hypertension in Children and Adolescents | Phase 3 | Terminated | 422 | Hospital de Niños "Dr. Ricardo Gutiérrez" · Hospital General Interzonal "Dr. José Penna" · Hospital Interzonal Especializado Materno Infantil y 3 centro(s) más | 2006-10 – 2007-11 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 8 registros; la tabla muestra 8, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-ramipril-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 21981 | LOSTAPRES | 2.5 mg comp.x 30 | Temis-Lostaló | Vigente |
| 45497 | TRITACE | 10 mg comp.x 30 | PharmaDorf | Vigente |
| 20465 | TRITACE | 2.5 mg comp.x 30 | PharmaDorf | Vigente |
| 47211 | LOSTAPRES | 10 mg comp.x 30 | Temis-Lostaló | Vigente |
| 20467 | TRITACE | 5 mg comp.x 30 | PharmaDorf | Vigente |

La tabla muestra 5 de los 9 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Se listan las autorizaciones principales; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-ramipril-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Las 9 autorizaciones registradas están vigentes; se listan las 5 principales.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-ramipril-1 -->

<!-- review:begin ar-lf-20261225-ramipril-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Ramipril los datos contienen 9 producto(s): 9 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | PharmaDorf | 6 |
| Laboratorio | Temis-Lostaló | 3 |
| Marca comercial | TRITACE | 4 |
| Marca comercial | LOSTAPRES | 3 |
| Marca comercial | TRITACE 5 HCT | 1 |
| Marca comercial | TRITACE 10 HCT | 1 |
| Principio activo o asociación | ramipril | 7 |
| Principio activo o asociación | ramipril+hidroclorotiazida | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 9 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-ramipril-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (100 interacciones registradas; ejemplos):
  - Mayor: citrato de potasio, bicarbonato de potasio.
  - Moderada: hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida, ácido acetilsalicílico, morfina, bupropión, metformina, glimepirida, alogliptina, canagliflozina, dapagliflozina, empagliflozina, clorpropamida, dronabinol, ácido picosulfúrico y polietilenglicol con electrolitos.

No se dispone de advertencias ni contraindicaciones extraídas del prospecto; consultar el prospecto para el resto de la información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya en un único estudio preclínico en ratas sobre hipoxia crónica y no existen ensayos clínicos ni estudios en humanos. El puntaje del modelo (0,9993) es una predicción computacional y no sustituye evidencia clínica.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción (MOA)
- Revisión del prospecto de ANMAT (advertencias y contraindicaciones), aún pendiente
- Estudios preclínicos adicionales y, de ser posibles, estudios clínicos en pacientes con hipertensión pulmonar asociada a enfermedad pulmonar o hipoxia
- Evaluación de seguridad en esta población, especialmente en cuanto a hipotensión y función renal

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59) |
| 2026-12-01 | «las 9 vigentes» → cifras y estado en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 9 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 8 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

