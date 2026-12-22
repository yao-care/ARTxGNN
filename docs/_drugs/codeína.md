---
layout: default
title: Codeína
parent: Solo Predicción del Modelo (L5)
nav_order: 126
evidence_level: L5
indication_count: 3
drugbank_id: DB00318
monitor_inn: "Codeine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
last_modified_at: 2026-12-22
description: "Codeína: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 10 (en el listado vigente: 10)"
---

# Codeína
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

## Codeína: Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

La codeína es un analgésico opioide que, según los datos locales, se comercializa en Argentina únicamente dentro de productos combinados.
El modelo TxGNN predice que podría ser efectivo para **enfermedad de la cavidad nasal (nasal cavity disease)**, pero la única publicación disponible es un reporte de caso en el que la codeína aparece como causa de patología nasal, no como tratamiento.
No hay ensayos clínicos que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (10 de 10) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 10 (vigentes: 10) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Codeína (traducción no oficial): «El sulfato de codeína es un agonista opioide relativamente selectivo del receptor opioide mu, pero con una afinidad mucho más débil que la morfina. Se ha especulado que las propiedades analgésicas de la codeína provienen de su conversión en morfina, aunque el mecanismo exacto de la acción analgésica sigue sin conocerse.» Texto original en inglés: "Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown." ([DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293), versión del 2026-01-16; consultado el 2026-12-22). Por conocimiento general, la codeína es un profármaco agonista de los receptores opioides mu que se convierte en morfina mediante CYP2D6, y se utiliza por su efecto analgésico.

No se identifica un vínculo terapéutico creíble entre este mecanismo y las enfermedades de la cavidad nasal. La única publicación recuperada describe un caso de rinolitiasis (una piedra nasal) formada alrededor de material opioide compuesto por codeína y opio: la codeína aparece como causa de la patología, no como tratamiento.

El puntaje elevado del modelo (0,9993) no está respaldado por evidencia clínica y debe interpretarse con cautela como una señal computacional sin confirmación. Dado que ningún estudio citado evalúa un beneficio terapéutico en esta enfermedad, el nivel de evidencia es L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | Reporte de caso | Ear, Nose & Throat Journal | Rinolito unilateral formado alrededor de un cuerpo extraño: una mezcla endurecida de codeína y opio envuelta en nailon ("opioma"). Se extrajo bajo anestesia local. No muestra beneficio terapéutico. |

## Información de Mercado en Argentina

Según los datos locales, todas las autorizaciones son de productos combinados (la codeína se asocia con otros principios activos) y están vigentes. No se registra texto de indicación aprobada para ninguna de ellas.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 33904 | MENSALGIN | comp.x 2 | Soubeiran Chobe | Vigente |
| 51035 | NOVO KLOSIDOL E-3 | comp.rec.x 36 | Bagó | Vigente |
| 49488 | DOLOFRIX | 30 mg comp.x 30 | Richmond | Vigente |
| 26659 | MENSALGIN | comp.x 20 | Soubeiran Chobe | Vigente |
| 54762 | DOLOFRIX PLUS | 50 mg comp.x 30 | Richmond | Vigente |

La tabla muestra 5 de los 10 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe evidencia de beneficio terapéutico de la codeína en enfermedades de la cavidad nasal: la única publicación la describe como causa de patología nasal, y el puntaje alto del modelo no tiene respaldo clínico. No se recomienda avanzar.

**Para avanzar se necesita:**
- Estudios clínicos o preclínicos que evalúen directamente la codeína en enfermedades de la cavidad nasal
- Datos del mecanismo de acción que justifiquen un vínculo terapéutico plausible
- Advertencias y contraindicaciones del prospecto de ANMAT para completar la evaluación de seguridad

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

