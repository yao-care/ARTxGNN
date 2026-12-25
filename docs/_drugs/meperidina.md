---
layout: default
title: Meperidina
parent: Solo Predicción del Modelo (L5)
nav_order: 264
evidence_level: L5
indication_count: 2
drugbank_id: DB00454
monitor_inn: "Meperidine"
predicted_indications: ["Tourette syndrome", "trichotillomania"]
last_modified_at: 2026-12-22
description: "Meperidina: nueva indicación predicha, Síndrome de Tourette (Tourette syndrome) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Meperidina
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

## Meperidina: Síndrome de Tourette (Tourette syndrome)
{: .text-alpha }

## Resumen en Una Frase

Meperidina es un analgésico opioide cuya indicación aprobada no figura en los datos locales compilados para este informe.
El modelo TxGNN predice que podría ser efectivo para **Síndrome de Tourette (Tourette syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: el único sustento es el puntaje del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome de Tourette (Tourette syndrome) |
| Puntaje de Predicción TxGNN | 0.9946 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Meperidina (traducción no oficial): «El clorhidrato de meperidina es un agonista opioide con múltiples acciones cualitativamente similares a las de la morfina; las más destacadas de ellas afectan al sistema nervioso central y a los órganos compuestos de músculo liso. Las principales acciones de valor terapéutico son la analgesia y la sedación.» Texto original en inglés: "Meperidine hydrochloride is an opioid agonist with multiple actions qualitatively similar to those of morphine; the most prominent of these involve the central nervous system and organs composed of smooth muscle. The principal actions of therapeutic value are analgesia and sedation." ([DailyMed: Demerol (meperidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b31d1308-28c3-43f4-e0a6-2f3ed76b8975), versión del 2026-07-20; consultado el 2026-12-21). Por conocimiento general, es un opioide con actividad agonista sobre receptores mu, además de cierta actividad serotoninérgica y anticolinérgica.

No se puede establecer un vínculo mecanístico verificable con el síndrome de Tourette a partir de los datos disponibles. Un nexo con los trastornos de tics sería especulativo y no está respaldado por evidencia aportada. El puntaje del modelo (0,9946) es el único sustento de esta predicción.

Además, la meperidina presenta riesgos conocidos relevantes para cualquier uso neuropsiquiátrico: síndrome serotoninérgico (en especial con inhibidores de la MAO y otros agentes serotoninérgicos), neurotoxicidad por su metabolito normeperidina y potencial de abuso y dependencia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 10056 | MEPERIDINA CHOBET | 100 mg a.x 1 | Soubeiran Chobe | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-meperidina-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Meperidina los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Soubeiran Chobe | 1 |
| Marca comercial | MEPERIDINA CHOBET | 1 |
| Principio activo o asociación | meperidina | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-meperidina-1 -->

## Consideraciones de Seguridad

No se dispone de advertencias ni contraindicaciones en los datos compilados, y no se encontraron interacciones farmacológicas registradas. Consultar el prospecto para información de seguridad.

Como consideración general de la propia predicción: el riesgo de síndrome serotoninérgico y de neurotoxicidad por normeperidina deben tenerse presentes ante cualquier evaluación en indicaciones neuropsiquiátricas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo, sin ensayos clínicos, literatura ni mecanismo verificable, y el perfil de seguridad de la meperidina es desfavorable para una condición crónica.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Prospecto de ANMAT con advertencias y contraindicaciones
- Estudios preclínicos o clínicos que evalúen directamente el síndrome de Tourette
- Evaluación comparativa de riesgo-beneficio frente a alternativas con evidencia en tics

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Demerol (meperidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b31d1308-28c3-43f4-e0a6-2f3ed76b8975) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Demerol (meperidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b31d1308-28c3-43f4-e0a6-2f3ed76b8975) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

