---
layout: default
title: Fenobarbital
parent: Solo Predicción del Modelo (L5)
nav_order: 173
evidence_level: L5
indication_count: 3
drugbank_id: DB01174
monitor_inn: "Phenobarbital"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-11-24
description: "Fenobarbital: nueva indicación predicha, neoplasia del nervio trigémino (trigeminal nerve neoplasm) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 7 (en el listado vigente: 7)"
---

# Fenobarbital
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

## Fenobarbital: neoplasia del nervio trigémino (trigeminal nerve neoplasm)
{: .text-alpha }

## Resumen en Una Frase

Fenobarbital es un fármaco anticonvulsivante de la clase de los barbitúricos, con productos en los datos del listado de medicamentos de PAMI (las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado).
El modelo TxGNN predice que podría ser efectivo para **neoplasia del nervio trigémino (trigeminal nerve neoplasm)**, pero no hay ensayos clínicos y la única publicación vinculada (una serie de casos sobre síndrome de Sturge-Weber) no estudia esta enfermedad, por lo que la evidencia es mínima.

<!-- review:begin ar-lic-20261201s-fenobarbital-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «con 7 autorizaciones vigentes en Argentina.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-fenobarbital-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | neoplasia del nervio trigémino (trigeminal nerve neoplasm) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (7 de 7) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 7 (vigentes: 7) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fenobarbital (traducción no oficial): «El mecanismo de acción preciso del fenobarbital para el tratamiento de las crisis convulsivas neonatales no se conoce por completo, pero se cree que implica la potenciación de la inhibición sináptica mediante una acción sobre el receptor GABA A.» Texto original en inglés: "The precise mechanism of action for phenobarbital for the treatment of neonatal seizures is not fully understood, but it is thought to involve potentiation of synaptic inhibition through an action on the GABA A receptor." ([DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a), versión del 2026-10-23; consultado el 2026-11-19). Según el conocimiento farmacológico general, el fenobarbital es un modulador alostérico positivo del receptor GABA-A que refuerza la inhibición neuronal y reduce la excitabilidad, lo que explica su uso para controlar convulsiones.

Ese mecanismo no tiene una conexión directa conocida con una actividad antitumoral sobre tumores del nervio trigémino. La única publicación asociada es una serie de 14 casos de síndrome de Sturge-Weber (1997), una enfermedad vascular neurocutánea en la que el fenobarbital se usa para controlar convulsiones. La relación con el tumor del trigémino probablemente sea un artefacto del modelo, vinculado a la distribución trigeminal de las lesiones faciales y al contexto del manejo de convulsiones, y no a evidencia de eficacia tumoral.

En el mejor de los casos, el fármaco podría servir como tratamiento sintomático de convulsiones asociadas a un tumor, lo que constituye una indicación distinta a la predicha. Por lo tanto, el puntaje alto del modelo no está respaldado por un mecanismo plausible.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Serie de casos | Anales españoles de pediatría | Revisión de 14 casos de síndrome de Sturge-Weber seguidos durante 25 años (características clínicas, evolución y respuesta terapéutica). No estudia neoplasias del nervio trigémino. |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 17477 | LUMINAL | comp.x 60 | Bayer (PH) | Vigente |
| 12624 | ALEPSAL | comp.x 60 | Ariston | Vigente |
| 48440 | FENROS | 15 mg comp.x 30 | Rospaw | Vigente |
| 48442 | FENROS | 100 mg comp.x 60 | Rospaw | Vigente |
| 48441 | FENROS | 100 mg comp.x 20 | Rospaw | Vigente |

La tabla muestra 5 de los 7 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-fenobarbital-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Fenobarbital los datos contienen 7 producto(s): 7 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Rospaw | 3 |
| Laboratorio | Bayer (PH) | 2 |
| Laboratorio | Ariston | 2 |
| Marca comercial | FENROS | 3 |
| Marca comercial | ALEPSAL | 2 |
| Marca comercial | LUMINAL | 1 |
| Marca comercial | LUMINALETAS | 1 |
| Principio activo o asociación | fenobarbital | 7 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 7 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-fenobarbital-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es muy alto, pero no hay ensayos clínicos, la única publicación no aborda esta enfermedad y no existe un mecanismo plausible que vincule al fenobarbital con tumores del nervio trigémino. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank) y un análisis de si existe algún vínculo mecanístico real con la enfermedad predicha
- Estudios preclínicos o clínicos que evalúen directamente neoplasias del nervio trigémino
- Información de seguridad del prospecto de ANMAT (advertencias y contraindicaciones)
- Aclarar si el vínculo del modelo se debe a un artefacto (Sturge-Weber, control de convulsiones) antes de invertir en más estudios

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |
| 2026-12-01 | «7 vigentes en Argentina» → productos en los datos de PAMI; cifras en el resumen rápido | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 7 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

