---
layout: default
title: Fentanilo
parent: Solo Predicción del Modelo (L5)
nav_order: 182
evidence_level: L5
indication_count: 2
drugbank_id: DB00813
monitor_inn: "Fentanyl"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
last_modified_at: 2026-12-22
description: "Fentanilo: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis) (nivel de evidencia L5)."
---

# Fentanilo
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

## Fentanilo: Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Resumen en Una Frase

Fentanilo es un opioide sintético, comercializado en Argentina en forma de parches transdérmicos.
El modelo TxGNN predice que podría ser efectivo para **Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis)**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis) |
| Puntaje de Predicción TxGNN | 0.9946 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (5 de 5) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado del fármaco. Por conocimiento general, el fentanilo es un agonista potente del receptor opioide mu.

Para esta predicción no se identifica un vínculo mecanístico que la respalde. El síndrome nefrogénico de antidiuresis inapropiada se debe a variantes de ganancia de función del receptor V2 de vasopresina (AVPR2), que provocan actividad constitutiva del receptor y retención de agua independiente de la vasopresina. Los opioides pueden estimular la liberación de hormona antidiurética y se asocian con hiponatremia o efectos similares al SIADH, lo que tendería a empeorar la antidiuresis y no a tratarla.

El puntaje alto del modelo parece ser una predicción computacional sin fundamento biológico, y la dirección del efecto probablemente sea opuesta a un beneficio terapéutico. La falta de datos de mecanismo de acción limita además la evaluación.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 38083 | DUROGESIC D-TRANS | 50 mcg/h parch.matriz.x5 | Janssen-Cilag | Vigente |
| 38082 | DUROGESIC D-TRANS | 25 mcg/h parch.matriz.x5 | Janssen-Cilag | Vigente |
| 35838 | TALNUR | 50 mcg/h parches x 5 | Novartis-Sandoz | Vigente |
| 35837 | TALNUR | 25 mcg/h parches x 5 | Novartis-Sandoz | Vigente |
| 35839 | TALNUR | 75 mcg/h parches x 5 | Novartis-Sandoz | Vigente |

La tabla muestra los 5 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-fentanilo-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Fentanilo los datos contienen 5 producto(s): 5 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Novartis-Sandoz | 3 |
| Laboratorio | Janssen-Cilag | 2 |
| Marca comercial | TALNUR | 3 |
| Marca comercial | DUROGESIC D-TRANS | 2 |
| Principio activo o asociación | fentanilo | 5 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 5 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-fentanilo-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni publicaciones sobre esta indicación, y el mecanismo conocido del fármaco sugiere un efecto opuesto al deseado. El puntaje del modelo no basta por sí solo para avanzar.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco
- Prospecto de ANMAT con advertencias y contraindicaciones
- Evidencia preclínica o clínica que estudie directamente esta enfermedad
- Una justificación biológica que explique por qué un agonista opioide podría beneficiar un cuadro de antidiuresis inapropiada

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 5 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

