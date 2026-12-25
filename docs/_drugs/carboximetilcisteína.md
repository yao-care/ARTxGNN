---
layout: default
title: Carboximetilcisteína
parent: Solo Predicción del Modelo (L5)
nav_order: 82
evidence_level: L5
indication_count: 1
drugbank_id: DB04339
monitor_inn: "Carbocisteine"
predicted_indications: ["gout"]
last_modified_at: 2026-11-24
description: "Carboximetilcisteína: nueva indicación predicha, gota (gout) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 5 (en el listado vigente: 3)"
---

# Carboximetilcisteína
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

## Carboximetilcisteína: gota (gout)
{: .text-alpha }

## Resumen en Una Frase

La carbocisteína es un fármaco mucolítico que se comercializa en Argentina en jarabes y comprimidos efervescentes.
El modelo TxGNN predice que podría ser efectivo para **gota (gout)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | gota (gout) |
| Puntaje de Predicción TxGNN | 0.9967 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (3 de 5) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 5 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es razonable esta predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información general, la carbocisteína es un mucolítico que modula la secreción de glucoproteínas del moco y tiene propiedades antioxidantes y antiinflamatorias.

Una conexión con la gota sería, en el mejor de los casos, hipotética: podría atenuar el estrés oxidativo o la inflamación mediada por neutrófilos durante los ataques provocados por cristales de urato. Sin embargo, esto no está respaldado por ningún ensayo ni publicación de los datos compilados para este informe.

Además, la carbocisteína no tiene un efecto conocido sobre la producción ni la excreción de ácido úrico, que son los principales objetivos terapéuticos en la gota. El puntaje del modelo es solo una predicción computacional, no evidencia clínica, y podría reflejar proximidad en la red de relaciones o un artefacto del modelo.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 44979 | MUCOLITIC | comp.eferv.x 10 | Roemmers | Vigente |
| 55261 | SUPRITOS | jbe.x 100 ml | Casasco | Vigente |
| 10234 | MUCOLITIC ANTITUSIVO | jbe.x 100 ml | Roemmers | Vigente |
| 2952 | MUCOLITIC | jbe.x 150 ml | Roemmers | Ya no figura en el listado de PAMI |
| 37832 | SALVITOS | jbe.x 120 ml | Ronnet | Ya no figura en el listado de PAMI |

La tabla muestra los 5 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-carboximetilcisteína-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Carboximetilcisteína los datos contienen 5 producto(s): 3 en el listado vigente y 2 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Roemmers | 2 |
| Laboratorio | Casasco | 1 |
| Marca comercial | MUCOLITIC | 1 |
| Marca comercial | SUPRITOS | 1 |
| Marca comercial | MUCOLITIC ANTITUSIVO | 1 |
| Principio activo o asociación | carboximetilcisteína | 1 |
| Principio activo o asociación | carbocisteína+dextrometorfano br | 1 |
| Principio activo o asociación | carboximetilcisteína+dextrometor | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 3 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-carboximetilcisteína-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin estudios que evalúen la carbocisteína en gota y sin un vínculo mecanístico plausible con el manejo del ácido úrico.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de ANMAT
- Estudios preclínicos o clínicos que evalúen la carbocisteína en gota o en inflamación inducida por cristales de urato
- Evaluación de compatibilidad de vías de administración y similitud con la indicación original

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 3 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

