---
layout: default
title: Epinastina
parent: Solo Predicción del Modelo (L5)
nav_order: 155
evidence_level: L5
indication_count: 2
drugbank_id: DB00751
monitor_inn: "Epinastine"
predicted_indications: ["rosacea conjunctivitis", "allergic urticaria"]
last_modified_at: 2026-11-24
description: "Epinastina: nueva indicación predicha, conjuntivitis rosácea (rosacea conjunctivitis) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 3 (en el listado vigente: 3)"
---

# Epinastina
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

## Epinastina: conjuntivitis rosácea (rosacea conjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Epinastina es un antagonista del receptor H1 de histamina con actividad estabilizadora de mastocitos, comercializado en Argentina como solución oftálmica.
El modelo TxGNN predice que podría ser efectivo para **conjuntivitis rosácea (rosacea conjunctivitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden directamente esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | conjuntivitis rosácea (rosacea conjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9957 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (3 de 3) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Epinastina (traducción no oficial): «La epinastina es un antagonista directo del receptor H 1, de acción tópica, y un inhibidor de la liberación de histamina desde el mastocito. La epinastina es selectiva para el receptor H 1 de la histamina y tiene afinidad por el receptor H 2 de la histamina.» Texto original en inglés: "Epinastine is a topically active, direct H 1 -receptor antagonist and an inhibitor of the release of histamine from the mast cell. Epinastine is selective for the histamine H 1 -receptor and has affinity for the histamine H 2 -receptor." ([DailyMed: epinastine hydrochloride prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4ee45c-e58f-4b7c-b389-898f5c27f54d), versión del 2025-03-22; consultado el 2026-11-19). Según la información conocida, la epinastina es un antagonista del receptor H1 con actividad estabilizadora de mastocitos, y se comercializa como agente oftálmico para la conjuntivitis alérgica.

Mecanísticamente, el alivio sintomático de la inflamación y el prurito de la superficie ocular es plausible. Sin embargo, la rosácea ocular depende principalmente de la disfunción de las glándulas de Meibomio, factores microbianos y de *Demodex*, e inflamación innata, por lo que el beneficio de un antihistamínico es especulativo.

La predicción probablemente refleja la similitud con la conjuntivitis alérgica y no evidencia específica para la rosácea. Por ello, debe interpretarse con cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 41748 | RELESTAT | sol.oft.x 5 ml | Abbvie | Vigente |
| 39943 | EPIOFTAL | sol.oft.x 5 ml | Lab Internacion | Vigente |
| 36698 | ALKET | sol.oft.x 5 ml | Max Vision | Vigente |

La tabla muestra los 3 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-epinastina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Epinastina los datos contienen 3 producto(s): 3 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Abbvie | 1 |
| Laboratorio | Lab Internacion | 1 |
| Laboratorio | Max Vision | 1 |
| Marca comercial | RELESTAT | 1 |
| Marca comercial | EPIOFTAL | 1 |
| Marca comercial | ALKET | 1 |
| Principio activo o asociación | epinastina | 3 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 3 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-epinastina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es muy alto, pero no existe ningún ensayo clínico ni publicación que estudie la conjuntivitis rosácea con este fármaco, y la plausibilidad mecanística es limitada frente a los factores que originan la enfermedad.

**Para avanzar se necesita:**
- Estudios (preclínicos o clínicos) que evalúen la epinastina directamente en rosácea ocular o conjuntivitis rosácea
- Datos del mecanismo de acción desde fuentes farmacológicas
- Advertencias y contraindicaciones del prospecto de ANMAT
- Evaluar si un posible beneficio sintomático (prurito, inflamación) justifica un estudio exploratorio frente a los tratamientos habituales de la rosácea ocular

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: epinastine hydrochloride prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4ee45c-e58f-4b7c-b389-898f5c27f54d) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 3 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

