---
layout: default
title: Trimetoprima
parent: Solo Predicción del Modelo (L5)
nav_order: 353
evidence_level: L5
indication_count: 1
drugbank_id: DB00440
monitor_inn: "Trimethoprim"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-11-24
description: "Trimetoprima: nueva indicación predicha, queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5)."
---

# Trimetoprima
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

## Trimetoprima: queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Trimetoprima es un antibacteriano que actúa inhibiendo la vía del folato y que cuenta con productos en los datos del listado de medicamentos de PAMI (las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado).
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción específica.

<!-- review:begin ar-lic-20261201s-trimetoprima-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «que cuenta con 17 autorizaciones vigentes en Argentina.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-trimetoprima-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9957 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (17 de 17) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 17 (vigentes: 17) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Trimetoprima es un inhibidor de la dihidrofolato reductasa con actividad antibacteriana. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que este resumen se basa en el conocimiento general de la molécula.

La queratoconjuntivitis epitelial punteada suele ser de origen viral (por ejemplo, adenoviral) o no infeccioso. Por ello, un antibacteriano tendría poco beneficio esperado, salvo en un subgrupo de casos de origen bacteriano. El puntaje alto (0,9957) es solo una predicción del modelo, probablemente influida por la cercanía con términos de infección conjuntival y ocular, y no constituye evidencia clínica.

No se dispone de datos para evaluar la similitud con la indicación original ni la compatibilidad de vías de administración.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Todos los productos son asociaciones de trimetoprima con sulfametoxazol. Principales autorizaciones:

<!-- review:begin ar-lic-20261124-trimetoprima-1 -->

> **Corrección de verificación (2026-11-24)**: Texto original: «Hay 17 autorizaciones vigentes, todas de productos con trimetoprima como único principio activo.» Corregido: según los datos (listado de medicamentos de PAMI), todos los productos son asociaciones de trimetoprima con sulfametoxazol; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261124-trimetoprima-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 18740 | BACTRIM | comp.x 20 | Siegfried | Vigente |
| 18317 | BACTICEL | comp.x 12 | Bagó | Vigente |
| 10614 | BACTRIM | IV a.x 5 x 5 ml | Siegfried | Vigente |
| 14645 | ADRENOL | comp.x 10 | Fabra | Vigente |
| 31642 | TRITENK FORTE | comp.x 10 | Biotenk | Vigente |

La tabla muestra 5 de los 17 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo, sin ensayos ni publicaciones sobre esta enfermedad. Además, el origen habitualmente viral o no infeccioso del cuadro hace poco plausible un beneficio de un antibacteriano.

**Para avanzar se necesita:**
- Estudios clínicos o de literatura que evalúen directamente la queratoconjuntivitis epitelial punteada
- Datos del mecanismo de acción y de la similitud con la indicación original
- Información de seguridad del prospecto (advertencias y contraindicaciones)
- Evaluación de la compatibilidad de vías de administración (p. ej., formulación oftálmica)

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | «como único principio activo» → asociaciones con sulfametoxazol | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-01 | «17 vigentes» → productos en los datos de PAMI; cifras en el resumen rápido | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

