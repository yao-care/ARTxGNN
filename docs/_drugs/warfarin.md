---
layout: default
title: Warfarin
parent: Solo Predicción del Modelo (L5)
nav_order: 246
evidence_level: L5
indication_count: 7
monitor_inn: "warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
last_modified_at: 2026-11-24
description: "Warfarin: nueva indicación predicha, Deficiencia del cofactor II de la heparina (heparin cofactor 2 deficiency) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 4 (en el listado vigente: 4)"
---

# Warfarin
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

## Warfarina: antagonista de la vitamina K → deficiencia del cofactor II de la heparina (heparin cofactor 2 deficiency)
{: .text-alpha }

## Resumen en Una Frase

Warfarina es un anticoagulante oral que inhibe los factores de coagulación dependientes de la vitamina K.
El modelo TxGNN predice que podría ser útil para la **deficiencia del cofactor II de la heparina (heparin cofactor 2 deficiency)**, pero la evidencia actual se limita a **3 reportes de caso** y no hay ensayos clínicos registrados para esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Deficiencia del cofactor II de la heparina (heparin cofactor 2 deficiency) |
| Puntaje de Predicción TxGNN | 0,9987 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (4 de 4) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Warfarin (traducción no oficial): «La warfarina actúa inhibiendo la síntesis de los factores de la coagulación dependientes de la vitamina K, que incluyen los factores II, VII, IX y X, y las proteínas anticoagulantes C y S. La vitamina K es un cofactor esencial para la síntesis posribosómica de los factores de la coagulación dependientes de la vitamina K. La vitamina K promueve la biosíntesis de residuos de ácido γ-carboxiglutámico en las proteínas, que son esenciales para la actividad biológica.» Texto original en inglés: "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730), versión del 2026-10-28; consultado el 2026-11-19). Según la información conocida, la warfarina es un antagonista de la vitamina K que reduce la síntesis de los factores II, VII, IX y X.

La deficiencia del cofactor II de la heparina es una trombofilia hereditaria que predispone a trombosis venosa. Por ello, es mecanísticamente plausible emplear un anticoagulante como la warfarina para la profilaxis secundaria. Sin embargo, esto se solapa con el uso antitrombótico habitual del fármaco y no constituye un mecanismo nuevo.

Conviene tener cautela: los tres reportes de caso describen pacientes con trombosis o deficiencias de factores de coagulación tratados con warfarina, pero uno de ellos trata de una deficiencia de antitrombina y otro de una familia con trombosis sin causa hereditaria conocida. Ningún estudio evalúa de forma directa la eficacia de la warfarina en esta enfermedad. Por esa razón, el nivel de evidencia se fija en L5 (solo predicción del modelo).

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | Reporte de caso | Kyobu geka | Trombo ventricular derecho en una paciente de 14 años con deficiencia familiar del cofactor II de la heparina; extirpado quirúrgicamente |
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | Reporte de caso | Nihon Kyobu Shikkan Gakkai zasshi | Mujer de 48 años con deficiencia congénita de antitrombina e infarto pulmonar, tratada con warfarina durante 7 años y luego con heparina |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | Reporte de caso (familia) | Journal of UOEH | Familia con trombosis múltiple, incluida la infancia, sin trombofilia hereditaria conocida; una paciente recibió warfarina |

<!-- review:begin ar-lt-20261225-warfarin-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Warfarin como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00781391](https://clinicaltrials.gov/study/NCT00781391) | Global Study to Assess the Safety and Effectiveness of Edoxaban (DU-176b) vs Standard Practice of Dosing With Warfarin in Patients With Atrial Fibrill… | Phase 3 | Completed | 21105 | Bahía Blanca · Buenos Aires · Corrientes y 14 centro(s) más | 2008-11 – 2013-05 |
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.0523 Boehringer Ingelheim Investigational Site · 1160.26.0524 Boehringer Ingelheim Investigational Site · 1160.26.0533 Boehringer Ingelheim Investigational Site y 10 centro(s) más | 2005-12 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Bahía Blanca · Buenos Aires · Cipolletti y 10 centro(s) más | 2006-12 – 2010-09 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Investigational Site 1100 · Investigational Site 1103 · Investigational Site 1106 y 4 centro(s) más | 2009-10 – 2013-04 |
| [NCT00643201](https://clinicaltrials.gov/study/NCT00643201) | Efficacy and Safety Study of Apixaban for the Treatment of Deep Vein Thrombosis or Pulmonary Embolism | Phase 3 | Completed | 5614 | Local Institution | 2008-07 – 2013-03 |
| [NCT00580216](https://clinicaltrials.gov/study/NCT00580216) | Evaluation of Weekly Idrabiotaparinux Sodium Versus Oral Adjusted-dose Warfarin to Prevent Stroke and Systemic Thromboembolic Events in Patients With… | Phase 3 | Terminated | 3773 | Sanofi-Aventis Investigational Site Number 032007 · Sanofi-Aventis Investigational Site Number 032011 · Sanofi-Aventis Investigational Site Number 032001 y 7 centro(s) más | 2007-12 – 2010-10 |
| [NCT00345618](https://clinicaltrials.gov/study/NCT00345618) | Clinical Study Assessing Idrabiotaparinux Sodium Injections Once-weekly in Pulmonary Embolism Therapeutic Approach | Phase 3 | Completed | 3202 | Sanofi-Aventis Administrative Office | 2006-06 – 2010-10 |
| [NCT00329238](https://clinicaltrials.gov/study/NCT00329238) | Secondary Prevention of Venous Thrombo Embolism (VTE). | Phase 3 | Completed | 2867 | 1160.47.54017 Boehringer Ingelheim Investigational Site · 1160.47.54015 Boehringer Ingelheim Investigational Site · 1160.47.54001 Boehringer Ingelheim Investigational Site y 11 centro(s) más | 2006-05 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Fundación Favaloro · Hospital Italiano de Buenos Aires · Instituto Cardiovascular de Buenos Aires y 6 centro(s) más | 2014-07-22 – 2017-06-05 |
| [NCT00291330](https://clinicaltrials.gov/study/NCT00291330) | Efficacy and Safety of Dabigatran Compared to Warfarin for 6 Month Treatment of Acute Symptomatic Venous Thromboembolism | Phase 3 | Completed | 2564 | 1160.53.54017 Boehringer Ingelheim Investigational Site · 1160.53.54003 Boehringer Ingelheim Investigational Site · 1160.53.54005 Boehringer Ingelheim Investigational Site y 3 centro(s) más | 2006-02 |
| [NCT00097357](https://clinicaltrials.gov/study/NCT00097357) | BMS-562247 in Subjects Undergoing Elective Total Knee Replacement Surgery | Phase 2/3 | Completed | 1238 | Local Institution | 2004-10 – 2005-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 13 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-warfarin-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 20634 | CIRCUVIT | 5 mg comp.x 20 | Ariston | Vigente |
| 38257 | CIRCUVIT | 5 mg comp.x 50 | Ariston | Vigente |
| 20633 | CIRCUVIT | 2 mg comp.x 20 | Ariston | Vigente |
| 38256 | CIRCUVIT | 2 mg comp.x 50 | Ariston | Vigente |

La tabla muestra los 4 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-warfarin-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Warfarin los datos contienen 4 producto(s): 4 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Ariston | 4 |
| Marca comercial | CIRCUVIT | 4 |
| Principio activo o asociación | warfarina | 4 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 4 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-warfarin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 865 interacciones en los datos compilados. Las de nivel mayor incluyen el ácido acetilsalicílico y el metronidazol. Entre las de nivel moderado figuran ranitidina, rabeprazol, doxiciclina, hidrocortisona, metformina, amoxicilina, bupropión, aprepitant, mesalazina, dexametasona y budesonida.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en reportes de caso, sin ensayos clínicos ni estudios que evalúen directamente la warfarina en la deficiencia del cofactor II de la heparina. Además, el uso sería una extensión del uso antitrombótico existente más que un reposicionamiento genuino.

**Para avanzar se necesita:**
- Estudios (observacionales o ensayos) que evalúen directamente la warfarina en esta deficiencia.
- Datos del mecanismo de acción y del prospecto aprobado en Argentina (advertencias y contraindicaciones).
- Evaluación de seguridad, en particular del riesgo hemorrágico y de las interacciones con medicamentos de uso frecuente.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 4 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

