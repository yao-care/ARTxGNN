---
layout: default
title: Naratriptán
parent: Solo Predicción del Modelo (L5)
nav_order: 291
evidence_level: L5
indication_count: 2
drugbank_id: DB00952
monitor_inn: "Naratriptan"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis"]
last_modified_at: 2026-12-22
description: "Naratriptán: nueva indicación predicha, atrofodermia vermiculada (atrophoderma vermiculata) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Naratriptán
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

## Naratriptán: atrofodermia vermiculada (atrophoderma vermiculata)
{: .text-alpha }

## Resumen en Una Frase

Naratriptán es un fármaco de la clase de los triptanes, con una autorización vigente en Argentina.
El modelo TxGNN predice que podría ser efectivo para **atrofodermia vermiculada (atrophoderma vermiculata)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | atrofodermia vermiculada (atrophoderma vermiculata) |
| Puntaje de Predicción TxGNN | 0.9974 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Naratriptán (traducción no oficial): «El naratriptán se une con alta afinidad a los receptores 5-HT 1B/1D humanos clonados. Las migrañas se deben probablemente a la vasodilatación craneal local y/o a la liberación de neuropéptidos sensoriales (incluidos la sustancia P y el péptido relacionado con el gen de la calcitonina) a través de las terminaciones nerviosas del sistema trigémino.» Texto original en inglés: "Naratriptan binds with high affinity to human cloned 5-HT 1B/1D receptors. Migraines are likely due to local cranial vasodilatation and/or to the release of sensory neuropeptides (including substance P and calcitonin gene-related peptide) through nerve endings in the trigeminal system." ([DailyMed: naratriptan prescribing information, ASCLEMED USA INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63ea356f-0895-4540-b242-8e611eacd938), versión del 2026-08-07; consultado el 2026-12-21). Por la clase a la que pertenece, naratriptán actúa sobre receptores de serotonina, pero no hay información que vincule ese mecanismo con la atrofodermia vermiculada.

El análisis de vínculo mecanístico y de similitud con la indicación original está pendiente. La predicción debe entenderse como una hipótesis generada por el modelo, sin respaldo experimental ni clínico en los datos disponibles. El puntaje de 0.9974 es una salida del modelo y no equivale a evidencia de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 47926 | NARAMIG | 2.5 mg comp.rec.x 7 | GlaxoSmithKline | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-naratriptán-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Naratriptán los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | GlaxoSmithKline | 1 |
| Marca comercial | NARAMIG | 1 |
| Principio activo o asociación | naratriptán | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-naratriptán-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura sobre esta enfermedad, y sin datos de seguridad ni de mecanismo de acción.

**Para avanzar se necesita:**
- Obtener el prospecto de ANMAT y extraer advertencias y contraindicaciones (brecha bloqueante para el análisis de seguridad)
- Obtener datos del mecanismo de acción para evaluar el vínculo con la atrofodermia vermiculada
- Revisión de literatura dirigida a esta enfermedad y a su fisiopatología
- Evaluar la compatibilidad de la vía de administración con la enfermedad objetivo

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: naratriptan prescribing information, ASCLEMED USA INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63ea356f-0895-4540-b242-8e611eacd938) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

