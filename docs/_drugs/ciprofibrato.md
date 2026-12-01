---
layout: default
title: Ciprofibrato
parent: Solo Predicción del Modelo (L5)
nav_order: 104
evidence_level: L5
indication_count: 2
drugbank_id: DB09064
monitor_inn: "Ciprofibrate"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "fibroma of prostate"]
last_modified_at: 2026-11-24
description: "Ciprofibrato: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nivel de evidencia L5)."
---

# Ciprofibrato
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Ciprofibrato: Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumen en Una Frase

Ciprofibrato es un fibrato que actúa como agonista de PPAR-alfa y modula el metabolismo de los lípidos.
El modelo TxGNN predice que podría ser efectivo para **deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)**, pero no hay ensayos clínicos y solo existe **1 publicación** preclínica e indirecta que se relaciona con esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (4 de 4) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Ciprofibrato es (traducción no oficial): «Agonista del receptor alfa activado por proliferadores de peroxisomas». Texto original en inglés: "Peroxisome proliferator-activated receptor alpha agonist" ([ChEMBL CHEMBL557555 (ciprofibrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL557555), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, el ciprofibrato pertenece a la clase de los fibratos, agonistas de PPAR-alfa, que reducen los triglicéridos y elevan el colesterol HDL.

La deficiencia de la proteína de transferencia de ésteres de colesterol se caracteriza por niveles muy elevados de colesterol HDL. Por ello, un fármaco que modula los lípidos tiene una conexión biológica plausible con la vía del HDL. Sin embargo, esta condición es genética y suele ser benigna, incluso asociada a longevidad, por lo que no está claro qué beneficio terapéutico se buscaría.

El puntaje de 0.9991 es solo una predicción computacional y no está respaldado por datos clínicos. La falta de datos sobre el mecanismo de acción limita aún más la interpretación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [14570884](https://pubmed.ncbi.nlm.nih.gov/14570884/) | 2003 | Preclínico (modelo animal / transferencia génica con adenovirus) | The Journal of Biological Chemistry | En ratones deficientes en apoE, el ciprofibrato agravó la hipercolesterolemia; la sobreexpresión de SR-BI mediante vector adenoviral revirtió ese efecto. No estudia la deficiencia de CETP. |

Este estudio aporta evidencia indirecta sobre los efectos de los fibratos en el metabolismo de lipoproteínas y no evalúa el ciprofibrato en la enfermedad predicha.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 42619 | FIXERIL | 100 mg comp.x 30 | Lazar | Vigente |
| 42620 | FIXERIL | 100 mg comp.x 60 | Lazar | Vigente |
| 14555 | ESTAPROL | 100 mg caps.x 60 | Sanofi-Aventis | Vigente |
| 9522 | ESTAPROL | 100 mg caps.x 30 | Sanofi-Aventis | Vigente |

La tabla muestra los 4 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos y la única publicación es un estudio preclínico indirecto que no evalúa esta enfermedad, por lo que el nivel de evidencia es L5. Además, la deficiencia de CETP suele ser benigna, y el beneficio terapéutico de tratarla no está claro.

**Para avanzar se necesita:**
- Definir si existe una necesidad clínica real de tratar la deficiencia de CETP
- Datos del mecanismo de acción del ciprofibrato
- Información de seguridad del prospecto aprobado en ANMAT (advertencias y contraindicaciones)
- Estudios preclínicos que respalden una hipótesis mecanística específica para esta enfermedad

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; versión anterior conservada en el registro) | [ChEMBL CHEMBL557555 (ciprofibrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL557555) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

