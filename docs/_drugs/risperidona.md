---
layout: default
title: Risperidona
parent: Solo Predicción del Modelo (L5)
nav_order: 318
evidence_level: L5
indication_count: 4
drugbank_id: DB00734
monitor_inn: "Risperidone"
predicted_indications: ["gaze palsy, familial horizontal, with progressive scoliosis", "amelocerebrohypohidrotic syndrome", "Phelan-McDermid syndrome", "trichotillomania"]
last_modified_at: 2026-11-24
description: "Risperidona: nueva indicación predicha, síndrome de parálisis de la mirada horizontal familiar con escoliosis progresiva (gaze palsy, familial horizontal, with progressive scoliosis) (nivel de evidencia L5)."
---

# Risperidona
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Risperidona: síndrome de parálisis de la mirada horizontal familiar con escoliosis progresiva (gaze palsy, familial horizontal, with progressive scoliosis)
{: .text-alpha }

## Resumen en Una Frase

Risperidona es un antipsicótico atípico comercializado en Argentina con múltiples autorizaciones vigentes.
El modelo TxGNN predice que podría ser efectivo para la **síndrome de parálisis de la mirada horizontal familiar con escoliosis progresiva (gaze palsy, familial horizontal, with progressive scoliosis)**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | síndrome de parálisis de la mirada horizontal familiar con escoliosis progresiva (gaze palsy, familial horizontal, with progressive scoliosis) |
| Puntaje de Predicción TxGNN | 0.9976 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Risperidona (traducción no oficial): «Se desconoce el mecanismo de acción de la risperidona en la esquizofrenia. La actividad terapéutica del fármaco en la esquizofrenia podría estar mediada por una combinación de antagonismo de los receptores de dopamina tipo 2 (D 2 ) y de serotonina tipo 2 (5HT 2 ).» Texto original en inglés: "The mechanism of action of risperidone in schizophrenia is unclear. The drug's therapeutic activity in schizophrenia could be mediated through a combination of dopamine Type 2 (D 2 ) and serotonin Type 2 (5HT 2 ) receptor antagonism." ([DailyMed: Risperdal (risperidone) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e117c7e-02fc-4343-92a1-230061dfc5e0), versión del 2026-10-23; consultado el 2026-11-19). Por conocimiento general, risperidona bloquea receptores dopaminérgicos D2 y serotoninérgicos 5-HT2A.

La enfermedad predicha es un trastorno del neurodesarrollo ultra raro, asociado a mutaciones en ROBO3, que afectan la guía axonal. No se identifica un vínculo mecanístico plausible entre el bloqueo D2/5-HT2A y esta patología, y no sería esperable que risperidona modifique la alteración de base ni sus manifestaciones motoras y esqueléticas.

Por lo tanto, el puntaje alto (0,9976) debe interpretarse solo como una señal computacional, sin respaldo mecanístico ni clínico en los datos disponibles.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Hay al menos 20 autorizaciones vigentes de productos con risperidona como único principio activo (la lista puede ser parcial). Se muestran las 5 principales:

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 27060 | DROPICINE | 1 mg comp.rec.x 20 | Beta | Vigente |
| 33527 | RIATUL 0.5 | 0.5 mg comp.rec.ran.x 20 | Baliarda | Vigente |
| 34303 | DROPICINE | 0.5 mg comp.rec.x 20 | Beta | Vigente |
| 35248 | RISPEX | 1 mg comp.x 60 | Vannier | Vigente |
| 14548 | RISPERIN | 1 mg comp.x 20 | Gador | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos, de literatura y de un mecanismo plausible; se basa solo en el puntaje computacional del modelo. No hay base para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de risperidona (DrugBank) y análisis de su relación con la vía de ROBO3
- Evidencia preclínica o clínica que estudie directamente esta enfermedad
- Información de seguridad del prospecto de ANMAT (advertencias y contraindicaciones)

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Risperdal (risperidone) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e117c7e-02fc-4343-92a1-230061dfc5e0) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

