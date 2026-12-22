---
layout: default
title: Telmisartán
parent: Solo Predicción del Modelo (L5)
nav_order: 366
evidence_level: L5
indication_count: 9
drugbank_id: DB00966
monitor_inn: "Telmisartan"
predicted_indications: ["Prinzmetal angina", "brain stem infarction", "ABri amyloidosis", "cerebral artery occlusion", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "intracerebral hemorrhage", "Braddock syndrome"]
last_modified_at: 2026-12-22
description: "Telmisartán: nueva indicación predicha, Angina de Prinzmetal (Prinzmetal angina) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Telmisartán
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

## Telmisartán: Angina de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Resumen en Una Frase

Telmisartán es un antagonista del receptor de angiotensina II tipo 1 (con actividad parcial sobre PPARγ) que se comercializa en Argentina.
El modelo TxGNN predice que podría ser efectivo para **Angina de Prinzmetal (Prinzmetal angina)**, con un puntaje de 0.9998.
Actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección, por lo que se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Angina de Prinzmetal (Prinzmetal angina) |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Telmisartán (traducción no oficial): «La angiotensina II se forma a partir de la angiotensina I en una reacción catalizada por la enzima convertidora de angiotensina (ECA, cininasa II). La angiotensina II es el principal agente presor del sistema renina-angiotensina, con efectos que incluyen vasoconstricción, estimulación de la síntesis y liberación de aldosterona, estimulación cardíaca y reabsorción renal de sodio. […] El telmisartán bloquea los efectos vasoconstrictores y secretores de aldosterona de la angiotensina II al bloquear selectivamente la unión de la angiotensina II al receptor AT 1 en muchos tejidos, como el músculo liso vascular y la glándula suprarrenal.» Texto original en inglés: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Telmisartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: telmisartan prescribing information, NuCare Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=623837fa-c63b-a492-e063-6394a90a0723), versión del 2026-12-09; consultado el 2026-12-21). Por lo conocido de la clase, telmisartán bloquea el receptor AT1 de la angiotensina II y puede activar parcialmente PPARγ.

La angina de Prinzmetal se debe a vasoespasmo coronario. Una hipótesis especulativa es que el bloqueo del receptor AT1 o los efectos endoteliales mediados por PPARγ podrían influir en ese vasoespasmo. No se recuperaron ensayos ni literatura que lo respalden.

El puntaje del modelo (0.9998) es una predicción computacional y no constituye evidencia clínica. La similitud con la indicación original no pudo evaluarse.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Hay al menos 20 autorizaciones registradas y la lista puede ser parcial. Se muestran las 5 principales. El texto de indicación aprobada no figura en los datos locales.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 59379 | MISARTAL | 40 mg comp.x 30 | Baliarda | Vigente |
| 58213 | TELCARDIA | 40 mg comp.x 28 | Richmond | Vigente |
| 23783 | MICARDIS | 80 mg comp.x 28 | Boehringer Inge | Vigente |
| 59380 | MISARTAL | 80 mg comp.x 30 | Baliarda | Vigente |
| 61059 | TAROPLEN | 80 mg comp.x 30 | Lazar | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para angina de Prinzmetal se basa únicamente en el modelo, sin ensayos clínicos ni literatura, por lo que no hay sustento para avanzar.

**Para avanzar se necesita:**
- Estudios preclínicos o clínicos que evalúen directamente telmisartán en vasoespasmo coronario
- Datos del mecanismo de acción
- Advertencias y contraindicaciones del prospecto de ANMAT para el análisis de seguridad

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: telmisartan prescribing information, NuCare Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=623837fa-c63b-a492-e063-6394a90a0723) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

