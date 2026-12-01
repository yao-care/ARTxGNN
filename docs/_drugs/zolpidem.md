---
layout: default
title: Zolpidem
parent: Solo Predicción del Modelo (L5)
nav_order: 247
evidence_level: L5
indication_count: 2
monitor_inn: "ZOLPIDEM"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia"]
last_modified_at: 2026-11-25
description: "Zolpidem: nueva indicación predicha, Tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy) (nivel de evidencia L5). Indicación original: No consta en los datos loca…"
---

# Zolpidem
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

## Zolpidem: modulador alostérico positivo del receptor GABA-A → tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy)
{: .text-alpha }

## Resumen en Una Frase

Zolpidem es un hipnótico sedante que actúa sobre el receptor GABA-A y que se comercializa en Argentina con múltiples autorizaciones vigentes.
El modelo TxGNN predice que podría ser efectivo para **tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; es una hipótesis puramente computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Tortícolis paroxística benigna de la infancia (benign paroxysmal torticollis of infancy) |
| Puntaje de Predicción TxGNN | 0,9926 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (16 de 16) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 16 (vigentes: 16) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción original del fármaco. Según el conocimiento farmacológico general, zolpidem es un modulador alostérico positivo del receptor GABA-A con preferencia por la subunidad alfa-1, lo que explica su efecto sedante-hipnótico.

La relación con la nueva indicación es especulativa. La tortícolis paroxística benigna de la infancia es un trastorno motor paroxístico pediátrico que se ha asociado a variantes en CACNA1A (canalopatía). No se ha podido confirmar ningún vínculo mecanístico entre la modulación GABAérgica y este trastorno con los datos disponibles.

Además, el puntaje del modelo es muy alto (0,9926), pero se basa solo en patrones del modelo, sin estudios que lo sustenten. Los hipnóticos sedantes no están establecidos para su uso en lactantes, lo que plantea una preocupación de seguridad importante en esta población.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Los productos de estos datos son de un solo principio activo; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección. Se listan las 5 principales:

<!-- review:begin ar-lic-20261125-zolpidem-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Hay 15 autorizaciones, todas vigentes y de producto de un solo principio activo.» Corregido: desde el 2026-11-25 se incorporan a los datos los productos del listado vigente de PAMI posteriores a marzo de 2026, con el mismo criterio de recogida; la frase ya no coincidía con ellos. Las cifras actuales están en el resumen rápido y en la tabla de Información de Mercado en Argentina. El estado del registro en ANMAT no está incluido en estos datos. Actualizado el 2026-12-01: se quitaron las cifras y los estados fijos de los productos; la situación actual está en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261125-zolpidem-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 46350 | NOCTE 10 | 10 mg comp.subl.x 30 | Bagó | Vigente |
| 36111 | DORMILAN | 10 mg comp.ran.x 30 | Baliarda | Vigente |
| 54718 | ZOLDEM | 10 mg comp.rec.x 30 | Biotechno Pharm | Vigente |
| 42613 | AMBIEN CR | 12.5 mg comp.x 28 | Sanofi-Aventis | Vigente |
| 54332 | ZOLPIDEM TEVA | 10 mg tab.x 30 | Teva Argentina | Vigente |

La tabla muestra 5 de los 16 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (100 interacciones registradas; se destacan las principales):
  - Gravedad mayor: morfina y morfina liposomal (riesgo de depresión del sistema nervioso central y respiratoria).
  - Gravedad moderada: bupropión, aprepitant, dexametasona, cimetidina, claritromicina, metoclopramida, miconazol, clotrimazol, dronabinol y nabilona, entre otros.
- **Riesgos generales a considerar en las poblaciones relevantes**: dependencia, conductas complejas durante el sueño y deterioro al día siguiente; además, no está establecido el uso de hipnóticos sedantes en lactantes.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no tiene ningún ensayo clínico ni publicación que la respalde (nivel L5), el mecanismo es especulativo y la población objetivo (lactantes) plantea un problema de seguridad importante.

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre tortícolis paroxística benigna de la infancia y el papel de la vía GABAérgica.
- Datos detallados del mecanismo de acción y del prospecto aprobado por ANMAT (advertencias y contraindicaciones).
- Evaluación de la plausibilidad biológica y de la seguridad en población pediátrica antes de formular cualquier pregunta de investigación.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | Número de autorizaciones eliminado | Corregido (revisado el 2026-12-01; versión anterior conservada en el registro) | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

