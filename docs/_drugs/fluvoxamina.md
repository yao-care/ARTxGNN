---
layout: default
title: Fluvoxamina
parent: Solo Predicción del Modelo (L5)
nav_order: 188
evidence_level: L5
indication_count: 9
drugbank_id: DB00176
monitor_inn: "Fluvoxamine"
predicted_indications: ["paranoid personality disorder", "schizotypal personality disorder", "histrionic personality disorder (disease)", "schizoid personality disorder", "anxiety disorder", "agoraphobia", "benign paroxysmal torticollis of infancy", "dependent personality disorder", "narcissistic personality disorder"]
last_modified_at: 2026-11-24
description: "Fluvoxamina: nueva indicación predicha, Trastorno de personalidad paranoide (paranoid personality disorder) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 2 (en el listado vigente: 2)"
---

# Fluvoxamina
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

## Fluvoxamina: Trastorno de personalidad paranoide (paranoid personality disorder)
{: .text-alpha }

## Resumen en Una Frase

Fluvoxamina es un antidepresivo del grupo de los inhibidores selectivos de la recaptación de serotonina, comercializado en Argentina bajo la marca LUVOX.
El modelo TxGNN predice como principal nueva indicación el **trastorno de personalidad paranoide (paranoid personality disorder)**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno de personalidad paranoide (paranoid personality disorder) |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Fluvoxamina (traducción no oficial): «Se presume que el mecanismo de acción del maleato de fluvoxamina en el trastorno obsesivo-compulsivo está relacionado con su inhibición específica de la recaptación de serotonina en las neuronas cerebrales. Se ha demostrado en estudios preclínicos, tanto in vitro como in vivo, que la fluvoxamina es un potente inhibidor del transportador de recaptación de serotonina.» Texto original en inglés: "The mechanism of action of fluvoxamine maleate in obsessive compulsive disorder is presumed to be linked to its specific serotonin reuptake inhibition in brain neurons. Fluvoxamine has been shown to be a potent inhibitor of the serotonin reuptake transporter in preclinical studies, both in vitro and in vivo." ([DailyMed: fluvoxamine maleate prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9972efbb-46cd-45b7-b71c-35032311b70c), versión del 2026-10-26; consultado el 2026-11-19). Según la información conocida, la fluvoxamina es un ISRS y además un agonista potente del receptor sigma-1.

El vínculo con los rasgos paranoides es especulativo. El puntaje alto probablemente refleja la cercanía de la fluvoxamina con otros trastornos de personalidad en la red de relaciones del modelo, y no una evidencia farmacológica directa. No se identificó ningún estudio que evalúe la fluvoxamina en esta condición, por lo que la predicción debe tratarse como una hipótesis sin respaldo empírico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 49097 | LUVOX | 100 mg comp.ran.x 30 | Abbott EPD | Vigente |
| 49096 | LUVOX | 100 mg comp.rec.x 15 | Abbott EPD | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-fluvoxamina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Fluvoxamina los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Abbott EPD | 2 |
| Marca comercial | LUVOX | 2 |
| Principio activo o asociación | fluvoxamina | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-fluvoxamina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**

**Para avanzar se necesita:**
- Evidencia clínica o preclínica que evalúe directamente la fluvoxamina en el trastorno de personalidad paranoide
- Datos del mecanismo de acción que justifiquen un vínculo plausible con esta condición
- Información de seguridad del prospecto aprobado por ANMAT (advertencias y contraindicaciones)
- Verificación de las interacciones farmacológicas, dado el conocido riesgo por inhibición de CYP1A2 y CYP2C19

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: fluvoxamine maleate prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9972efbb-46cd-45b7-b71c-35032311b70c) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

