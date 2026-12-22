---
layout: default
title: Olmesartán
parent: Solo Predicción del Modelo (L5)
nav_order: 305
evidence_level: L5
indication_count: 10
drugbank_id: DB00275
monitor_inn: "Olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
last_modified_at: 2026-12-22
description: "Olmesartán: nueva indicación predicha, Angina de Prinzmetal (Prinzmetal angina) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 7 (en el listado vigente: 7)"
---

# Olmesartán
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Olmesartán: Angina de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Resumen en Una Frase

Olmesartán es un antagonista del receptor de angiotensina II tipo 1 (AT1), comercializado en Argentina.
El modelo TxGNN predice que podría ser útil para **angina de Prinzmetal (Prinzmetal angina)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Angina de Prinzmetal (Prinzmetal angina) |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (7 de 7) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 7 (vigentes: 7) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Olmesartán (traducción no oficial): «La angiotensina II se forma a partir de la angiotensina I en una reacción catalizada por la enzima convertidora de angiotensina (ECA, cininasa II). La angiotensina II es el principal agente presor del sistema renina-angiotensina, con efectos que incluyen vasoconstricción, estimulación de la síntesis y liberación de aldosterona, estimulación cardíaca y reabsorción renal de sodio. […] El olmesartán bloquea los efectos vasoconstrictores de la angiotensina II al bloquear selectivamente la unión de la angiotensina II al receptor AT 1 en el músculo liso vascular.» Texto original en inglés: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle." ([DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5b6f8a18-8f8a-4521-81c3-3a39c73c6646), versión del 2023-07-12; consultado el 2026-12-21). Por la clase farmacológica conocida, olmesartán bloquea el receptor AT1 de la angiotensina II, que promueve la vasoconstricción y la disfunción endotelial.

La angina de Prinzmetal (vasoespástica) implica hiperreactividad del músculo liso coronario. Bloquear el receptor AT1 podría, en teoría, reducir la vasoconstricción y la disfunción endotelial. Sin embargo, no se encontraron ensayos ni literatura sobre olmesartán en esta condición. Además, los bloqueadores de los canales de calcio son el tratamiento estándar, por lo que el fundamento mecanístico sigue siendo especulativo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Hay 7 autorizaciones registradas, todas vigentes (5 de monofármaco y 2 de combinación). La lista siguiente incluye solo los productos de monofármaco; los datos locales no registran texto de indicación aprobada.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 60980 | OLTUX | 40 mg comp.rec.x 30 | Nolter | Vigente |
| 40680 | OLMETEC | 40 mg comp.rec.x 28 | MSD Argentina S | Vigente |
| 40679 | OLMETEC | 20 mg comp.rec.x 28 | MSD Argentina S | Vigente |
| 60979 | OLTUX | 20 mg comp.rec.x 30 | Nolter | Vigente |
| 35191 | TENSONIT | 20 mg comp.rec.x 30 | Teva Argentina | Vigente |

La tabla muestra 5 de los 7 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5): no existen ensayos clínicos ni publicaciones sobre olmesartán en angina de Prinzmetal, y el tratamiento estándar (bloqueadores de canales de calcio) ya está establecido.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y análisis mecanístico específico para la angina vasoespástica
- Revisión sistemática de literatura sobre antagonistas del receptor AT1 en vasoespasmo coronario
- Obtención y análisis del prospecto de ANMAT (advertencias y contraindicaciones), actualmente no disponible
- Evidencia preclínica o clínica que sustente la hipótesis antes de considerar cualquier estudio

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5b6f8a18-8f8a-4521-81c3-3a39c73c6646) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5b6f8a18-8f8a-4521-81c3-3a39c73c6646) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

