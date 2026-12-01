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

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

