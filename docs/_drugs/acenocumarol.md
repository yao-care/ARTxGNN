---
layout: default
title: Acenocumarol
parent: Solo Predicción del Modelo (L5)
nav_order: 11
evidence_level: L5
indication_count: 3
drugbank_id: DB01418
monitor_inn: "Acenocoumarol"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2"]
last_modified_at: 2026-11-24
description: "Acenocumarol: nueva indicación predicha, deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 5 (en el listado vigente: 5)"
---

# Acenocumarol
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

## Acenocumarol: deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency)
{: .text-alpha }

## Resumen en Una Frase

Acenocumarol es un anticoagulante oral antagonista de la vitamina K. El modelo TxGNN predice que podría ser útil para la **deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency)**, con un puntaje de 0.9984. Actualmente no hay ensayos clínicos ni publicaciones en los datos compilados para este informe que respalden esta dirección; se trata de una predicción exclusivamente del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | deficiencia de cofactor II de la heparina (heparin cofactor 2 deficiency) |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (5 de 5) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción. Según la información farmacológica general, el acenocumarol inhibe VKORC1 y reduce la síntesis de los factores de coagulación dependientes de vitamina K (II, VII, IX y X) y de las proteínas C y S.

La deficiencia de cofactor II de la heparina es una trombofilia hereditaria en la que la inhibición de la trombina mediada por dermatán sulfato/heparina está alterada. La anticoagulación oral prolongada es una vía plausible para manejar el fenotipo trombótico, pero este vínculo se infiere del razonamiento general sobre anticoagulación en trombofilias y no de datos específicos del fármaco.

El puntaje alto (0.9984) es solo una predicción del modelo. No se aportaron ensayos ni literatura que la sustenten, por lo que debe considerarse una hipótesis.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 35327 | FORTONOL | 4 mg comp.x 20 | Microsules Arg. | Vigente |
| 53398 | SINTROM | 1 mg comp.x 20 | Siegfried | Vigente |
| 2232 | SINTROM | 4 mg comp.x 20 | Siegfried | Vigente |
| 40384 | ACENOCOUMAROL ROSPAW | 4 mg comp.x 20 | Rospaw | Vigente |
| 37909 | AZECAR | 4 mg comp.x 30 | Bagó | Vigente |

La tabla muestra los 5 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de un solo principio activo; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-acenocumarol-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Las cinco autorizaciones están vigentes y corresponden a productos de un solo principio activo.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-acenocumarol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (nivel L5), sin ensayos clínicos ni publicaciones que estudien directamente esta enfermedad.

**Para avanzar se necesita:**
- Búsqueda de literatura y ensayos específicos sobre acenocumarol (o antagonistas de vitamina K) en deficiencia de cofactor II de la heparina
- Obtener advertencias y contraindicaciones del prospecto de ANMAT
- Confirmar el mecanismo de acción con una fuente farmacológica
- Evaluación de seguridad (interacciones, riesgo hemorrágico, monitoreo de INR) antes de cualquier consideración clínica

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «las cinco vigentes, monofármaco» → monofármaco; cifras y estado en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

