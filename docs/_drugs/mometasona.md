---
layout: default
title: Mometasona
parent: Solo Predicción del Modelo (L5)
nav_order: 282
evidence_level: L5
indication_count: 1
drugbank_id: DB00764
monitor_inn: "Mometasone"
predicted_indications: ["primary cutaneous T-cell lymphoma"]
last_modified_at: 2026-12-22
description: "Mometasona: nueva indicación predicha, linfoma cutáneo primario de células T (primary cutaneous T-cell lymphoma) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 3 (en el listado vigente: 3)"
---

# Mometasona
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

## Mometasona: linfoma cutáneo primario de células T (primary cutaneous T-cell lymphoma)
{: .text-alpha }

## Resumen en Una Frase

Mometasona es un corticoide con efectos antiinflamatorios, inmunosupresores y antiproliferativos mediados por el receptor de glucocorticoides.
El modelo TxGNN predice que podría ser efectivo para **linfoma cutáneo primario de células T (primary cutaneous T-cell lymphoma)**,
pero hasta ahora no hay ensayos clínicos registrados y solo hay **2 publicaciones** (ambos reportes de caso) que lo mencionan de forma indirecta.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | linfoma cutáneo primario de células T (primary cutaneous T-cell lymphoma) |
| Puntaje de Predicción TxGNN | 0.9936 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (3 de 3) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mometasona (traducción no oficial): «El furoato de mometasona es un corticosteroide que demuestra una potente actividad antiinflamatoria. Se desconoce el mecanismo preciso de la acción de los corticosteroides sobre el asma. La inflamación es un componente importante de la patogénesis del asma.» Texto original en inglés: "Mometasone furoate is a corticosteroid demonstrating potent anti-inflammatory activity. The precise mechanism of corticosteroid action on asthma is not known. Inflammation is an important component in the pathogenesis of asthma." ([DailyMed: Asmanex Hfa (mometasone furoate) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c6d63da-41bc-4894-bead-198e66c848ac), versión del 2026-07-07; consultado el 2026-12-21). Según la información conocida, mometasona es un corticoide potente de uso tópico, con efectos antiinflamatorios, inmunosupresores y antiproliferativos mediados por la señalización del receptor de glucocorticoides.

Los corticoides tópicos son una opción dirigida a la piel establecida para la micosis fungoide en estadio temprano (parches y placas), la forma más frecuente de linfoma cutáneo primario de células T. Por eso, un fundamento mecanístico es plausible.

Sin embargo, el puntaje de 0,9936 es solo una predicción computacional. El mecanismo de acción se cita más arriba, con su fuente ([DailyMed](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c6d63da-41bc-4894-bead-198e66c848ac)).

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40821495](https://pubmed.ncbi.nlm.nih.gov/40821495/) | 2025 | Reporte de caso | Proceedings (Baylor University. Medical Center) | Pseudolinfoma cutáneo refractario en una mujer de 62 años; mometasona y tacrolimus no fueron efectivos y el caso se trató con tapinarof. Es una condición que imita al linfoma, no linfoma propiamente dicho. |
| [25442255](https://pubmed.ncbi.nlm.nih.gov/25442255/) | 2015 | Reporte de caso | Journal of Cutaneous Pathology | Micosis fungoide infantil con inmunofenotipo citotóxico CD8+ CD56+ en un niño de 11 años; el resumen disponible no describe tratamiento con mometasona. |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 15342 | NOVASONE | loc.x 30 ml | MSD Argentina S | Vigente |
| 49181 | HEXALER BRONQUIAL DUO | 200/10mcg cáps.p/inh.x60 | Siegfried | Vigente |
| 49180 | HEXALER BRONQUIAL DUO | 400/10mcg cáps.p/inh.x60 | Siegfried | Vigente |

La tabla muestra los 3 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo y en un racional mecanístico plausible. No hay ensayos clínicos y ninguna de las dos publicaciones estudia directamente a mometasona en linfoma cutáneo primario de células T, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de mometasona
- Información de seguridad del prospecto de ANMAT (advertencias y contraindicaciones)
- Estudios clínicos o literatura que evalúen directamente mometasona en linfoma cutáneo primario de células T
- Verificación de la compatibilidad de las vías de administración y formas farmacéuticas con la nueva indicación

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Asmanex Hfa (mometasone furoate) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c6d63da-41bc-4894-bead-198e66c848ac) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Asmanex Hfa (mometasone furoate) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c6d63da-41bc-4894-bead-198e66c848ac) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Asmanex Hfa (mometasone furoate) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c6d63da-41bc-4894-bead-198e66c848ac) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Asmanex Hfa (mometasone furoate) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c6d63da-41bc-4894-bead-198e66c848ac) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

