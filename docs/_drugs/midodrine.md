---
layout: default
title: Midodrine
parent: Solo Predicción del Modelo (L5)
nav_order: 190
evidence_level: L5
indication_count: 10
monitor_inn: "MIDODRINE"
predicted_indications: ["variably protease-sensitive prionopathy", "faciodigitogenital syndrome", "attention deficit-hyperactivity disorder", "hypotensive disorder", "attention deficit hyperactivity disorder, inattentive type", "sinoatrial node disease", "monogenic obesity", "specific developmental disorder", "obsolete hypertelorism (disease)", "sinoatrial block"]
last_modified_at: 2026-11-24
description: "Midodrine: nueva indicación predicha, Prionopatía variablemente sensible a proteasas (variably protease-sensitive prionopathy) (nivel de evidencia L5). Indicación original: No consta en los datos loc…"
---

# Midodrine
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

## Midodrina: agonista alfa-1 adrenérgico → prionopatía variablemente sensible a proteasas (variably protease-sensitive prionopathy)
{: .text-alpha }

## Resumen en Una Frase

Midodrina es un agonista alfa-1 adrenérgico de acción periférica que produce vasoconstricción arteriolar y venosa y eleva la presión arterial.
El modelo TxGNN predice que podría ser efectivo para la **prionopatía variablemente sensible a proteasas (variably protease-sensitive prionopathy)**, pero actualmente no hay ensayos clínicos ni publicaciones que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Prionopatía variablemente sensible a proteasas (variably protease-sensitive prionopathy) |
| Puntaje de Predicción TxGNN | 0,9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado. Según la información conocida, la midodrina es un profármaco cuyo metabolito activo, la desglimidodrina, actúa como agonista alfa-1 periférico sobre el tono vascular.

La prionopatía variablemente sensible a proteasas es un trastorno neurodegenerativo por plegamiento anómalo de proteínas. No se identifica un vínculo mecanístico evidente con la acción vasoconstrictora de la midodrina. El puntaje alto del modelo es una predicción basada en redes de relaciones y probablemente refleje vecinos compartidos de tipo autonómico o neurodegenerativo.

Podría plantearse, de forma especulativa, que la insuficiencia autonómica sintomática ocurra en enfermedades priónicas, pero ningún dato aportado lo respalda. Esta predicción debe considerarse una hipótesis sin sustento clínico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 43726 | GUTRON | 2.5 mg comp.x 20 | Domínguez | Vigente |
| 43727 | GUTRON | 2.5 mg comp.x 50 | Domínguez | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-midodrine-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Midodrine los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Domínguez | 2 |
| Marca comercial | GUTRON | 2 |
| Principio activo o asociación | midodrine | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-midodrine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones a tener en cuenta (según relaciones recopiladas, no según texto de prospecto)**: feocromocitoma (suprarrenal), paraganglioma simpático, cáncer de glándula suprarrenal, cáncer de duodeno, cáncer de intestino delgado, cáncer de corazón, tirotoxicosis, hipertiroidismo y enfermedad de Graves.
- **Interacciones Farmacológicas**: se registraron 81 interacciones. Entre las de nivel moderado figuran isometepteno, epinefrina (incluidas las formas oftálmica y tópica), efedrina (incluida la nasal), bupropión, lorcaserina, dietilpropión, fentermina, trospio, glicerol fenilbutirato, mazindol, rolapitant y sibutramina. Con ranitidina, metformina y cimetidina las interacciones son de nivel menor.
- **Consideración adicional**: la midodrina puede provocar bradicardia refleja y hipertensión en posición supina, por lo que se debe extremar la precaución en pacientes con trastornos de conducción o del nodo sinusal.

Para advertencias y contraindicaciones oficiales, consultar el prospecto aprobado, ya que no se dispone de ese texto en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto en el modelo, pero no cuenta con ensayos clínicos, literatura ni un mecanismo plausible que la sustente; por ello el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Una justificación mecanística plausible entre la acción alfa-1 periférica y la fisiopatología de la enfermedad priónica
- Estudios preclínicos o series de casos que evalúen la midodrina en esta enfermedad
- Obtención y análisis del prospecto aprobado en Argentina para completar la evaluación de seguridad
- Datos detallados del mecanismo de acción (MOA) del fármaco

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

