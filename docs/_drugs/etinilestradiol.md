---
layout: default
title: Etinilestradiol
parent: Solo Predicción del Modelo (L5)
nav_order: 163
evidence_level: L5
indication_count: 1
drugbank_id: DB00977
monitor_inn: "Ethinylestradiol"
predicted_indications: ["zinc, elevated plasma"]
last_modified_at: 2026-12-01
description: "Etinilestradiol: nueva indicación predicha, Zinc plasmático elevado (zinc, elevated plasma) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Etinilestradiol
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

## Etinilestradiol: Zinc plasmático elevado (zinc, elevated plasma)
{: .text-alpha }

## Resumen en Una Frase

Etinilestradiol es un estrógeno sintético que se comercializa en Argentina principalmente en anticonceptivos hormonales (comprimidos, grageas y anillo vaginal).
El modelo TxGNN predice que podría ser efectivo para **Zinc plasmático elevado (zinc, elevated plasma)**,
pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Zinc plasmático elevado (zinc, elevated plasma) |
| Puntaje de Predicción TxGNN | 0.9963 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para norgestimate and ethinyl estradiol (combinación que contiene Etinilestradiol) (traducción no oficial): «Si bien la combinación de etinilestradiol y norgestimato aumenta la globulina fijadora de hormonas sexuales (SHBG) y disminuye la testosterona libre, no se ha establecido la relación entre estos cambios y una disminución de la gravedad del acné facial en mujeres por lo demás sanas que presentan esta afección cutánea.» Texto original en inglés: "While the combination of ethinyl estradiol and norgestimate increases sex hormone-binding globulin (SHBG) and decreases free testosterone, the relationship between these changes and a decrease in the severity of facial acne in otherwise healthy women with this skin condition has not been established." ([DailyMed: Tri-Sprintec (norgestimate and ethinyl estradiol) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1f8b9aad-f31f-4cda-861d-c08a977fc923), versión del 2026-10-12; consultado el 2026-12-01). Etinilestradiol es un estrógeno sintético ampliamente usado en combinaciones anticonceptivas, y no hay un vínculo mecanístico demostrado con esta nueva indicación.

Un vínculo indirecto posible, aunque especulativo, es que los estrógenos pueden modificar los niveles circulantes de oligoelementos, por ejemplo a través de la síntesis hepática de proteínas transportadoras como la ceruloplasmina y la albúmina. Ningún dato aportado respalda esta hipótesis.

Además, el zinc plasmático elevado es un hallazgo de laboratorio y no una enfermedad tratable, por lo que es poco probable que constituya un objetivo terapéutico significativo. El puntaje alto (0,9963) refleja una predicción del modelo y no constituye evidencia de potencial terapéutico real.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Los datos solo incluyen una parte de los productos; las cifras actualizadas y el estado de cada autorización están en el resumen rápido y en la tabla de esta sección. Las principales son:

<!-- review:begin ar-lic-20261201s-etinilestradiol-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Hay al menos 20 autorizaciones registradas, todas vigentes; la lista puede ser parcial.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-etinilestradiol-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 55887 | ELLERING | anillo vaginal sob.x 1 | Elea | Vigente |
| 8317 | TRIQUILAR | blist.grag.x 21 | Adium | Vigente |
| 36244 | DAMSEL | comp.rec.x 28 | Gador | Vigente |
| 38259 | MAXIMA | comp.rec.x 28 | PharmaDorf | Vigente |
| 8305 | PRIMOSISTON | comp.x 30 | Adium | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo, sin ensayos clínicos ni literatura, y la indicación predicha es un hallazgo de laboratorio más que una enfermedad tratable. Además, faltan los datos de seguridad del prospecto.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones)
- Obtener datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Buscar estudios que evalúen directamente la relación entre etinilestradiol y los niveles de zinc plasmático
- Definir si existe una necesidad clínica real que justifique perseguir esta indicación

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «al menos 20, todas vigentes» → recogida parcial; cifras y estado en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tri-Sprintec (norgestimate and ethinyl estradiol) prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1f8b9aad-f31f-4cda-861d-c08a977fc923) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

