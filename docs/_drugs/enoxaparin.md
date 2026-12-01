---
layout: default
title: Enoxaparin
parent: Solo Predicción del Modelo (L5)
nav_order: 133
evidence_level: L5
indication_count: 1
monitor_inn: "enoxaparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive"]
last_modified_at: 2026-11-24
description: "Enoxaparin: nueva indicación predicha, Trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency… (nivel de evidencia L5). Indicación original: No cons…"
---

# Enoxaparin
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

## Enoxaparina: heparina de bajo peso molecular (anticoagulante) → Trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## Resumen en Una Frase

Enoxaparina es una heparina de bajo peso molecular con acción anticoagulante, comercializada en Argentina.
El modelo TxGNN predice que podría ser útil para **trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive)**, con un puntaje de 0.9958.
Actualmente no hay ensayos clínicos ni publicaciones en los datos compilados que respalden esta dirección; se trata de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trombofilia por deficiencia de proteína C, autosómica recesiva (thrombophilia due to protein C deficiency, autosomal recessive) |
| Puntaje de Predicción TxGNN | 0.9958 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (12 de 12) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 12 (vigentes: 12) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados no incluyen el mecanismo de acción detallado. Según la farmacología general, la enoxaparina potencia la antitrombina e inhibe el factor Xa (y, en menor grado, la trombina), lo que reduce la generación de trombina.

En la deficiencia grave autosómica recesiva de proteína C se pierde la actividad anticoagulante natural de esta proteína. Esto deja sin freno la generación de trombina y puede causar púrpura fulminante neonatal y trombosis recurrentes. Anticoagular por la vía de la antitrombina podría compensar parcialmente esa pérdida, por lo que el vínculo es biológicamente plausible.

Conviene tener cautela: el puntaje alto probablemente refleja la cercanía del modelo con condiciones relacionadas (púrpura fulminante, coagulación intravascular diseminada, tromboembolismo) y no constituye evidencia clínica. El tratamiento habitual de la deficiencia grave congénita es concentrado de proteína C o plasma fresco congelado, más anticoagulación a largo plazo (antagonistas de la vitamina K o heparinas de bajo peso molecular). Es posible que la enoxaparina ya se use fuera de indicación en este contexto, pero no se aportó ningún estudio que lo respalde.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Los productos de estos datos tienen enoxaparina como único principio activo; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección. Los registros no incluyen texto de indicación aprobada.

<!-- review:begin ar-lic-20261201s-enoxaparin-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Hay 12 autorizaciones vigentes, todas de productos con enoxaparina como único principio activo.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-enoxaparin-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 13528 | CLEXANE | 20 mg jga.prell.x 10 | Sanofi-Aventis | Vigente |
| 56201 | OMATEX | 40 mg jga.prell.x 2 | Elea | Vigente |
| 18694 | CLEXANE | 80 mg jga.prell.x 10 | Sanofi-Aventis | Vigente |
| 41210 | OMATEX | 80 mg jga.prell.x 10 | Elea | Vigente |
| 18693 | CLEXANE | 60 mg jga.prell.x 10 | Sanofi-Aventis | Vigente |

La tabla muestra 5 de los 12 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 174 interacciones. Entre las de nivel mayor figuran ácido acetilsalicílico, ibuprofeno, ketorolaco, alteplasa, abciximab, acalabrutinib, deferasirox, trastuzumab emtansina, ibritumomab tiuxetán y tositumomab (en general por mayor riesgo de sangrado). Entre las de nivel moderado figuran fenfluramina, dexfenfluramina, sibutramina, aliskiren, sugammadex y yoduro I-123/I-131.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto, pero no hay ensayos clínicos ni publicaciones que estudien directamente esta enfermedad, por lo que la evidencia es solo predictiva (L5). Además, el mecanismo de acción y el prospecto no están disponibles en los datos compilados.

**Para avanzar se necesita:**
- Revisión sistemática de la literatura sobre el uso de heparinas de bajo peso molecular en deficiencia grave de proteína C
- Datos del mecanismo de acción y del prospecto aprobado por ANMAT (advertencias y contraindicaciones)
- Evaluación clínica de la práctica actual (uso fuera de indicación) y de la comparación con el tratamiento estándar
- Evaluación de riesgo de sangrado en esta población, incluida la población neonatal/pediátrica

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «12 vigentes» → enoxaparina como único principio activo; cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

