---
layout: default
title: Vincamina
parent: Solo Predicción del Modelo (L5)
nav_order: 393
evidence_level: L5
indication_count: 1
drugbank_id: DB13374
monitor_inn: "Vincamine"
predicted_indications: ["subarachnoid hemorrhage (disease)"]
last_modified_at: 2026-12-22
description: "Vincamina: nueva indicación predicha, Subarachnoid hemorrhage (disease) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Vincamina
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

## Vincamina: Subarachnoid hemorrhage (disease)
{: .text-alpha }

## Resumen en Una Frase

Vincamina es un fármaco descrito en la literatura general como vasodilatador y potenciador del metabolismo cerebral.
El modelo TxGNN predice que podría ser efectivo para **hemorragia subaracnoidea (subarachnoid hemorrhage)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** en los datos compilados que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Subarachnoid hemorrhage (disease) |
| Puntaje de Predicción TxGNN | 0.9916 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Vincamina es (traducción no oficial): «Desconocido». Texto original en inglés: "Unknown" ([ChEMBL CHEMBL1165342 (vincamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1165342), CC BY-SA 3.0; consultado el 2026-12-21). Según la información general conocida, la vincamina se describe como vasodilatador y potenciador del metabolismo cerebral.

Mecanísticamente, esa acción podría relacionarse con la perfusión cerebral tras una hemorragia subaracnoidea, por ejemplo ante vasoespasmo o isquemia cerebral tardía. Sin embargo, este vínculo es hipotético y no está respaldado por los datos disponibles.

El puntaje de 0,9916 es solo una predicción computacional: no establece un mecanismo ni un beneficio clínico. La similitud con la indicación original no pudo evaluarse, porque no hay texto de indicación en los registros locales.

## Información de Mercado en Argentina

El estado de mercado en Argentina es **comercializado**. La única autorización registrada corresponde a un producto en combinación, por lo que no describe la situación regulatoria de la vincamina como principio activo único.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 9067 | EUROLAND | comp.x 50 | Eurofarma | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-vincamina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Vincamina los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Eurofarma | 1 |
| Marca comercial | EUROLAND | 1 |
| Principio activo o asociación | vincamina+cinarizina | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-vincamina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. En los datos compilados no se encontraron interacciones farmacológicas registradas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo computacional (nivel L5), sin ensayos clínicos ni literatura que estudien directamente la hemorragia subaracnoidea, y faltan datos de seguridad y de mecanismo.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones), un vacío de datos bloqueante para el cribado de seguridad
- Documentar el mecanismo de acción desde DrugBank
- Revisión sistemática de literatura y ensayos clínicos sobre vincamina en hemorragia subaracnoidea
- Evaluar la compatibilidad de vías de administración, hoy pendiente

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1165342 (vincamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1165342) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1165342 (vincamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1165342) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

