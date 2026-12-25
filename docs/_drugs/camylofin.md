---
layout: default
title: Camylofin
parent: Solo Predicción del Modelo (L5)
nav_order: 74
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Camylofin: nueva indicación predicha, Insomnio (nivel de evidencia L5). Indicación original: No registrada en la licencia de ANMAT"
monitor_inn: "camylofin"
drugbank_id: DB13738
predicted_indications: ["insomnia (disease)"]
---

# Camylofin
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

## Camylofin: De Indicación Original No Registrada a Insomnio
{: .text-alpha }

## Resumen en Una Frase

Camylofin es un antiespasmódico; en los datos del listado de medicamentos de PAMI su producto es APASMO, y estos datos no incluyen el texto de su indicación aprobada (las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado).
El modelo TxGNN predice que podría ser efectivo para **insomnio**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción computacional.

<!-- review:begin ar-lic-20261201s-camylofin-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Camylofin es un antiespasmódico comercializado en Argentina bajo el nombre APASMO; la licencia de ANMAT no registra el texto de su indicación aprobada.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-camylofin-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No registrada en la licencia de ANMAT |
| Nueva Indicación Predicha | Insomnio |
| Puntaje de Predicción TxGNN | 0.9939 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados para este informe. Según la información general conocida, camylofin es un antiespasmódico que combina actividad anticolinérgica (antimuscarínica) con relajación directa del músculo liso, posiblemente mediante inhibición de fosfodiesterasas (PDE).

La relación con el insomnio no puede verificarse con los datos disponibles. Una vía hipotética podría involucrar efectos anticolinérgicos o antihistamínicos centrales, o la modulación de señales relacionadas con el sueño. Sin embargo, esto es especulativo: los fármacos anticolinérgicos también pueden empeorar la calidad del sueño o afectar la cognición.

Como no hay indicación original registrada, tampoco es posible evaluar la similitud entre la indicación original y la nueva. La predicción debe tratarse únicamente como una hipótesis computacional.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 50332 | APASMO | gts.x 20 ml | Laboratorio Mil | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-camylofin-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Camylofin los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Laboratorio Mil | 1 |
| Marca comercial | APASMO | 1 |
| Principio activo o asociación | camilofina+dipirona | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-camylofin-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en un puntaje alto de TxGNN (nivel L5), sin ensayos clínicos ni literatura de respaldo, sin mecanismo de acción documentado y sin datos de seguridad disponibles. Además, el posible efecto anticolinérgico podría ser contraproducente para el sueño.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones), requisito previo para cualquier evaluación de seguridad
- Confirmar el mecanismo de acción en DrugBank u otras fuentes
- Documentar la indicación aprobada de la licencia 50332
- Realizar una búsqueda de literatura y ensayos clínicos sobre camylofin e insomnio
- Evaluar la compatibilidad de la vía de administración (actualmente presentación en gotas orales)
- Generar evidencia preclínica o mecanística que respalde el vínculo con el insomnio

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado como APASMO» → producto APASMO en los datos de PAMI; estado en el resumen rápido | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

