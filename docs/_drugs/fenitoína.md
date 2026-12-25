---
layout: default
title: Fenitoína
parent: Solo Predicción del Modelo (L5)
nav_order: 178
evidence_level: L5
indication_count: 3
drugbank_id: DB00252
monitor_inn: "Phenytoin"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-12-22
description: "Fenitoína: nueva indicación predicha, Neoplasia del nervio trigémino (trigeminal nerve neoplasm) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 8 (en el listado vigente: 8)"
---

# Fenitoína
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

## Fenitoína: Neoplasia del nervio trigémino (trigeminal nerve neoplasm)
{: .text-alpha }

## Resumen en Una Frase

Fenitoína es un fármaco anticonvulsivante que, según los datos compilados para este informe, cuenta con 8 autorizaciones vigentes en Argentina. El modelo TxGNN predice que podría ser efectivo para **neoplasia del nervio trigémino (trigeminal nerve neoplasm)**, pero actualmente no hay ensayos clínicos ni estudios que evalúen directamente esta enfermedad: la predicción se apoya solo en el modelo (nivel L5).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Neoplasia del nervio trigémino (trigeminal nerve neoplasm) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (8 de 8) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 8 (vigentes: 8) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fenitoína (traducción no oficial): «No se ha establecido el mecanismo preciso por el cual la fenitoína ejerce su efecto terapéutico, pero se cree que implica el bloqueo dependiente del voltaje de los canales de sodio de la membrana, lo que produce una reducción de las descargas neuronales sostenidas de alta frecuencia.» Texto original en inglés: "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb), versión del 2026-11-30; consultado el 2026-12-22). Por conocimiento farmacológico general, la fenitoína bloquea los canales de sodio dependientes de voltaje de forma uso-dependiente y estabiliza las membranas neuronales hiperexcitables.

El puntaje alto del modelo probablemente refleja la cercanía en la red de relaciones con la neuralgia del trigémino, y no un efecto antitumoral. A lo sumo, la fenitoína podría aliviar de forma sintomática el dolor facial neuropático asociado a una neoplasia, pero no hay evidencia de que actúe sobre la biología del tumor.

Los dos artículos recuperados son una revisión general sobre neuralgia del trigémino y una serie de casos de síndrome de Sturge-Weber (manejo de convulsiones). Ninguno respalda el uso en neoplasia del nervio trigémino. Se trata de una señal basada solo en la predicción, sin evidencia clínica.

## Evidencia de Literatura

Ninguno de los estudios recuperados evalúa directamente la neoplasia del nervio trigémino; ambos son indirectos.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Revisión | Expert Review of Neurotherapeutics | Revisión de los tratamientos médicos y quirúrgicos de la neuralgia del trigémino; no aborda neoplasias |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Serie de casos (indirecta) | Anales Españoles de Pediatría | Experiencia con 14 casos de síndrome de Sturge-Weber: características clínicas, evolución y respuesta terapéutica |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 30092 | EPAMIN | cáps.x 30 | Elea | Vigente |
| 50381 | FENITENK | 100 mg comp.rec.x 60 | Biotenk | Vigente |
| 30221 | FENITOINA DENVER FARMA | 100 mg cáps.x 50 | Denver Farma | Vigente |
| 6316 | EPAMIN | líq.x 120 ml | Elea | Vigente |
| 49487 | EPAMIN | cáps.x 90 | Elea | Vigente |

La tabla muestra 5 de los 8 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-fenitoína-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Fenitoína los datos contienen 8 producto(s): 8 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Elea | 4 |
| Laboratorio | Biotenk | 2 |
| Laboratorio | Denver Farma | 2 |
| Marca comercial | EPAMIN | 4 |
| Marca comercial | FENITENK | 2 |
| Marca comercial | FENITOINA DENVER FARMA | 2 |
| Principio activo o asociación | fenitoína | 8 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 8 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-fenitoína-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura que estudien directamente la neoplasia del nervio trigémino, y no hay evidencia de un efecto sobre la biología tumoral. Por ello el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Estudios preclínicos o clínicos que evalúen directamente la fenitoína en neoplasia del nervio trigémino
- Datos detallados del mecanismo de acción y su relación con la biología tumoral
- Información de seguridad del prospecto de ANMAT (advertencias y contraindicaciones)
- Aclarar si el interés real es el control sintomático del dolor neuropático facial, que sería una pregunta clínica distinta

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 8 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

