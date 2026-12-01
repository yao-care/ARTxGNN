---
layout: default
title: Pantoprazol
parent: Solo Predicción del Modelo (L5)
nav_order: 291
evidence_level: L5
indication_count: 1
drugbank_id: DB00213
monitor_inn: "Pantoprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-11-24
description: "Pantoprazol: nueva indicación predicha, obstrucción duodenal (duodenal obstruction) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 2 (en el listado vigente: 2)"
---

# Pantoprazol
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

## Pantoprazol: obstrucción duodenal (duodenal obstruction)
{: .text-alpha }

## Resumen en Una Frase

Pantoprazol es un inhibidor de la bomba de protones que reduce la secreción de ácido gástrico. El modelo TxGNN predice que podría ser útil para **obstrucción duodenal (duodenal obstruction)**, pero actualmente solo hay **1 publicación** (un reporte de caso) y **ningún ensayo clínico** que se relacione con esta dirección, por lo que la evidencia es muy limitada.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | obstrucción duodenal (duodenal obstruction) |
| Puntaje de Predicción TxGNN | 0.9921 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pantoprazol (traducción no oficial): «El pantoprazol es un IBP que suprime el paso final de la producción de ácido gástrico mediante su unión covalente al sistema enzimático (H +, K + )-ATPasa en la superficie secretora de la célula parietal gástrica. Este efecto conduce a la inhibición de la secreción de ácido gástrico tanto basal como estimulada, independientemente del estímulo.» Texto original en inglés: "Pantoprazole is a PPI that suppresses the final step in gastric acid production by covalently binding to the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. This effect leads to inhibition of both basal and stimulated gastric acid secretion irrespective of the stimulus." ([DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b), versión del 2026-11-06; consultado el 2026-11-19). Según la información conocida, pantoprazol pertenece a la clase de los inhibidores de la bomba de protones, que suprimen la secreción de ácido gástrico.

Mecanísticamente, un fármaco de este tipo podría, en teoría, aliviar la lesión de la mucosa relacionada con el ácido (por ejemplo, úlcera péptica o inflamación que contribuya a una estenosis duodenal). Sin embargo, no trata la obstrucción mecánica o estructural (tumor, páncreas anular, adherencias, síndrome de la arteria mesentérica superior o bezoar).

Por ello, no se ha establecido un vínculo mecanístico creíble. El puntaje elevado (0,9921) es solo una predicción basada en el modelo y no está respaldado por datos clínicos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35305006](https://pubmed.ncbi.nlm.nih.gov/35305006/) | 2022 | Reporte de caso | Acta Gastro-Enterologica Belgica | Paciente de 63 años con cáncer de amígdala en quimioterapia de inducción, con vómitos y pérdida de peso. Los síntomas persistieron pese a pantoprazol intravenoso, procinéticos y sonda nasogástrica; describe una causa inesperada de obstrucción del intestino delgado proximal. Pantoprazol no resolvió el cuadro. |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 23256 | PANTOP | IV iny.x 1 | Adium | Vigente |
| 32555 | PANTUS IV | 40 mg IV f.a.liof.x 1 | Baliarda | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo; no hay ensayos clínicos y la única publicación es un reporte de caso en el que pantoprazol no resolvió la obstrucción. Además, el mecanismo del fármaco no actúa sobre las causas estructurales de la obstrucción duodenal. Ningún estudio aborda directamente esta enfermedad como indicación del fármaco, por lo que el nivel es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y revisión del prospecto aprobado en ANMAT (advertencias y contraindicaciones)
- Estudios clínicos o observacionales que evalúen pantoprazol en obstrucción duodenal
- Definir si existe algún subgrupo (por ejemplo, estenosis de origen inflamatorio por ácido) donde el fármaco tendría sentido biológico

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

