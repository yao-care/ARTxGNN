---
layout: default
title: Valsartán
parent: Solo Predicción del Modelo (L5)
nav_order: 387
evidence_level: L5
indication_count: 6
drugbank_id: DB00177
monitor_inn: "Valsartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease", "Prinzmetal angina"]
last_modified_at: 2026-12-22
description: "Valsartán: nueva indicación predicha, Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Valsartán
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

## Valsartán: Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)
{: .text-alpha }

## Resumen en Una Frase

Valsartán es un antagonista del receptor de angiotensina II (ARA-II) que bloquea el sistema renina-angiotensina-aldosterona (SRAA) y se comercializa en Argentina en numerosos productos de un solo principio activo.
El modelo TxGNN predice que podría ser efectivo para **enfermedad renal hipertensiva maligna (malignant hypertensive renal disease)**,
pero actualmente no hay ensayos clínicos registrados y la única publicación vinculada estudia otro fármaco (avosentán) en un modelo animal.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad renal hipertensiva maligna (malignant hypertensive renal disease) |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Valsartán (traducción no oficial): «La angiotensina II se forma a partir de la angiotensina I en una reacción catalizada por la enzima convertidora de angiotensina (ECA, cininasa II). La angiotensina II es el principal agente presor del sistema renina-angiotensina, con efectos que incluyen vasoconstricción, estimulación de la síntesis y liberación de aldosterona, estimulación cardíaca y reabsorción renal de sodio. […] Diovan (valsartán) bloquea los efectos vasoconstrictores y secretores de aldosterona de la angiotensina II al bloquear selectivamente la unión de la angiotensina II al receptor AT 1 en muchos tejidos, como el músculo liso vascular y la glándula suprarrenal.» Texto original en inglés: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Diovan (valsartan) blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213), versión del 2026-08-11; consultado el 2026-12-21). Según la información conocida, valsartán pertenece a la clase de los ARA-II: bloquea el receptor AT1 de la angiotensina II, reduce la presión arterial y disminuye el daño renal impulsado por el SRAA.

Mecanísticamente, es plausible que el bloqueo del SRAA beneficie a un riñón dañado por hipertensión severa, porque la angiotensina II contribuye a la vasoconstricción, la inflamación y la fibrosis renal.

Sin embargo, esta es una predicción computacional. La única publicación vinculada (PMID 24368192) estudia avosentán, un antagonista de endotelina, en ratas transgénicas; no estudia valsartán ni a pacientes. Por ello, el nivel de evidencia se fija en L5: ningún estudio citado evalúa directamente valsartán en esta enfermedad.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24368192](https://pubmed.ncbi.nlm.nih.gov/24368192/) | 2014 | Preclínico (modelo animal, otro fármaco) | Pharmacological Research | Avosentán, un antagonista de endotelina, protegió contra la nefropatía hipertensiva en ratas transgénicas a dosis que no causaron retención de líquidos. No evalúa valsartán. |

<!-- review:begin ar-lt-20261225-valsartán-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Valsartán como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT04023227](https://clinicaltrials.gov/study/NCT04023227) | Efficacy and Safety of Sacubitril/Valsartan Compared With Enalapril on Morbidity, Mortality, and NT-proBNP Change in Patients With CCC | Phase 4 | Completed | 922 | Novartis Investigative Site | 2019-12-10 – 2025-03-31 |
| [NCT00239538](https://clinicaltrials.gov/study/NCT00239538) | SMOOTH - Blood Pressure Control in Diabetic/Obese Patients | Phase 4 | Completed | 840 | Boehringer Ingelheim Investigational Site | 2003-01 – 2004-12 |
| [NCT00367562](https://clinicaltrials.gov/study/NCT00367562) | Inhibition of the Renin Angiotensin System Plus Corticosteroids for the Treatment of Proteinuria in IGA Nephropathy | Phase 4 | Completed | 20 | Hospital Britanico de Buenos Aires | 1996-01 – 2005-12 |
| [NCT00097786](https://clinicaltrials.gov/study/NCT00097786) | Long-term Study of Nateglinide+Valsartan to Prevent or Delay Type II Diabetes Mellitus and Cardiovascular Complications | Phase 3 | Completed | 9306 | Investigative Site | 2002-01 – 2009-10 |
| [NCT02924727](https://clinicaltrials.gov/study/NCT02924727) | Prospective ARNI vs ACE Inhibitor Trial to DetermIne Superiority in Reducing Heart Failure Events After MI | Phase 3 | Completed | 5669 | Novartis Investigative Site | 2016-12-09 – 2021-02-26 |
| [NCT01920711](https://clinicaltrials.gov/study/NCT01920711) | Efficacy and Safety of LCZ696 Compared to Valsartan, on Morbidity and Mortality in Heart Failure Patients With Preserved Ejection Fraction | Phase 3 | Completed | 4822 | Novartis Investigative Site | 2014-07-18 – 2019-06-07 |
| [NCT03066804](https://clinicaltrials.gov/study/NCT03066804) | A Randomized, Double-blind Controlled Study Comparing LCZ696 to Medical Therapy for Comorbidities in HFpEF Patients | Phase 3 | Completed | 2572 | Novartis Investigative Site | 2017-08-22 – 2019-10-28 |
| [NCT00696436](https://clinicaltrials.gov/study/NCT00696436) | An Efficacy and Safety Study of Azilsartan Medoxomil Compared to Valsartan and Olmesartan in Participants With Essential Hypertension. | Phase 3 | Completed | 1291 | Carlos Paz · Córdoba · Guaymayen y 11 centro(s) más | 2008-04 – 2009-08 |
| [NCT00437645](https://clinicaltrials.gov/study/NCT00437645) | Efficacy and Safety of Valsartan/Amlodipine Compared to Amlodipine in Patients With Essential Hypertension | Phase 3 | Completed | 1183 | sites in Argentina | 2007-01 – 2007-11 |
| [NCT05056727](https://clinicaltrials.gov/study/NCT05056727) | A Study to Evaluate the Effect of Sodium Zirconium Cyclosilicate on Chronic Kidney Disease (CKD) Progression in Participants With CKD and Hyperkalaemi… | Phase 3 | Terminated | 1112 | Research Site | 2021-09-30 – 2024-02-07 |
| [NCT02884206](https://clinicaltrials.gov/study/NCT02884206) | Efficacy and Safety of LCZ696 Compared to Valsartan on Cognitive Function in Patients With Chronic Heart Failure and Preserved Ejection Fraction | Phase 3 | Completed | 592 | Novartis Investigative Site | 2016-11-23 – 2022-05-16 |
| [NCT03785405](https://clinicaltrials.gov/study/NCT03785405) | Open-label Extension Study to Evaluate Long-term Safety of Sacubitril/Valsartan in Pediatric Patients With HF | Phase 3 | Completed | 216 | Novartis Investigative Site | 2019-05-02 – 2023-12-29 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 15 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-valsartán-1 -->

## Información de Mercado en Argentina

Se listan 20 autorizaciones vigentes de valsartán como único principio activo; la lista puede ser parcial. Los datos locales no incluyen el texto de indicación aprobada.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 54916 | DILCORAN | 160 mg comp.rec.x 56 | Casasco | Vigente |
| 38032 | SARVAL | 80 mg comp.rec.x 15 | Baliarda | Vigente |
| 54917 | DILCORAN | 320 mg comp.rec.x 56 | Casasco | Vigente |
| 57481 | PALIAX | 320 mg comp.rec.x 30 | Gador | Vigente |
| 50883 | SEMANAR | 160 mg comp.rec.x 14 | Microsules Arg. | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-valsartán-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Valsartán los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Casasco | 4 |
| Laboratorio | Siegfried | 3 |
| Laboratorio | Montpellier | 3 |
| Laboratorio | Baliarda | 2 |
| Laboratorio | Microsules Arg. | 2 |
| Laboratorio | Roemmers | 2 |
| Laboratorio | otros 4 valor(es) | 4 |
| Marca comercial | DILCORAN | 4 |
| Marca comercial | SARVAL | 2 |
| Marca comercial | SEMANAR | 2 |
| Marca comercial | DIOVAN | 2 |
| Marca comercial | DIAPRESAN 160 | 2 |
| Marca comercial | RACORVAL | 2 |
| Marca comercial | otros 6 valor(es) | 6 |
| Principio activo o asociación | valsartán | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-valsartán-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje de TxGNN es muy alto (0.9997), pero no existen ensayos clínicos ni estudios que evalúen valsartán en esta enfermedad. La única publicación corresponde a otro fármaco en un modelo animal.

**Para avanzar se necesita:**
- Estudios preclínicos o clínicos que evalúen directamente valsartán (u otros ARA-II) en enfermedad renal hipertensiva maligna
- Datos del mecanismo de acción y del prospecto de ANMAT (advertencias y contraindicaciones)
- Evaluación de seguridad renal específica, en particular riesgo de hiperpotasemia y deterioro de la función renal
- Revisión de la literatura clínica existente sobre bloqueo del SRAA en hipertensión maligna

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

