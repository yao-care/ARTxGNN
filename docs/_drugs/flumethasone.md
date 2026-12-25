---
layout: default
title: Flumethasone
parent: Solo Predicción del Modelo (L5)
nav_order: 145
evidence_level: L5
indication_count: 10
monitor_inn: "flumethasone"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "hereditary hypotrichosis with recurrent skin vesicles", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "primary cutaneous B-cell lymphoma", "alopecia universalis onychodystrophy vitiligo"]
last_modified_at: 2026-11-24
description: "Flumethasone: nueva indicación predicha, alopecia areata (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Flumethasone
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

## Flumetasona: corticosteroide tópico → alopecia areata (alopecia areata)
{: .text-alpha }

## Resumen en Una Frase

Flumetasona es un corticosteroide de uso tópico; en los datos del listado de medicamentos de PAMI su producto es TRESITE F (crema/pomada).
El modelo TxGNN predice que podría ser efectivo para **alopecia areata (alopecia areata)**, pero actualmente no hay ensayos clínicos ni publicaciones incluidos en los datos compilados que respalden esta dirección; el respaldo es solo la predicción del modelo.

<!-- review:begin ar-lic-20261201s-flumethasone-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Flumetasona es un corticosteroide de uso tópico comercializado en Argentina como crema/pomada (TRESITE F).» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-flumethasone-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | alopecia areata (alopecia areata) |
| Puntaje de Predicción TxGNN | 0,9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción específico de flumetasona. Se sabe que es un corticosteroide, y esta clase de fármacos ejerce efectos antiinflamatorios e inmunosupresores.

La alopecia areata es una enfermedad en la que el sistema inmunitario ataca los folículos pilosos. Los corticosteroides tópicos o intralesionales son una clase terapéutica establecida para esta enfermedad, al suprimir ese ataque inmunomediado. Este respaldo es indirecto y de nivel de clase: no hay datos propios de flumetasona en esta enfermedad.

Por ello, la plausibilidad mecanística es razonable, pero la predicción debe considerarse una hipótesis de investigación. Dado que no se aportó ningún estudio que evalúe directamente flumetasona en alopecia areata, el nivel de evidencia se mantiene en L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 48735 | TRESITE F | pomo x 40 g | Temis-Lostaló | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-flumethasone-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Flumethasone los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Temis-Lostaló | 1 |
| Marca comercial | TRESITE F | 1 |
| Principio activo o asociación | triiodotironina+flumetasona | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-flumethasone-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo y en un argumento de clase farmacológica, sin ensayos ni publicaciones que estudien flumetasona en alopecia areata.

**Para avanzar se necesita:**
- Revisión bibliográfica dirigida sobre corticosteroides tópicos de potencia similar en alopecia areata
- Datos del mecanismo de acción específico de flumetasona
- Prospecto de ANMAT con advertencias y contraindicaciones
- Evaluación de compatibilidad de la vía de administración y la formulación disponible con el cuero cabelludo
- Estudios clínicos que evalúen directamente flumetasona en esta enfermedad

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado como crema/pomada (TRESITE F)» → TRESITE F en los datos de PAMI | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

