---
layout: default
title: Nimodipina
parent: Solo Predicción del Modelo (L5)
nav_order: 274
evidence_level: L5
indication_count: 2
drugbank_id: DB00393
monitor_inn: "Nimodipine"
predicted_indications: ["homozygous familial hypercholesterolemia", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-11-24
description: "Nimodipina: nueva indicación predicha, hipercolesterolemia familiar homocigota (homozygous familial hypercholesterolemia) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Nimodipina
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

## Nimodipina: hipercolesterolemia familiar homocigota (homozygous familial hypercholesterolemia)
{: .text-alpha }

## Resumen en Una Frase

Nimodipina es un bloqueador de los canales de calcio de tipo L (dihidropiridina) con actividad preferente sobre la circulación cerebral.
El modelo TxGNN predice que podría ser efectivo para **hipercolesterolemia familiar homocigota (homozygous familial hypercholesterolemia)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hipercolesterolemia familiar homocigota (homozygous familial hypercholesterolemia) |
| Puntaje de Predicción TxGNN | 0.9929 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Nimodipina (traducción no oficial): «El nimodipino es un bloqueante de los canales de calcio del grupo de las dihidropiridinas. Los procesos contráctiles de las células del músculo liso dependen de los iones de calcio, que entran en estas células durante la despolarización como corrientes iónicas transmembrana lentas.» Texto original en inglés: "Nimodipine is a dihydropyridine calcium channel blocker. The contractile processes of smooth muscle cells are dependent upon calcium ions, which enter these cells during depolarization as slow ionic transmembrane currents." ([DailyMed: Nymalize (nimodipine) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e660fa26-b5c4-4d6d-8887-9e22b6666a10), versión del 2024-08-30; consultado el 2026-11-19). Según la información conocida, la nimodipina es un bloqueador de los canales de calcio de tipo L de la clase de las dihidropiridinas, con acción preferente sobre los vasos cerebrales.

La hipercolesterolemia familiar homocigota se debe a una deficiencia del receptor de LDL que provoca niveles muy elevados de colesterol LDL. No se identifica un vínculo mecanístico establecido entre el bloqueo de canales de calcio y este defecto de base. Cualquier relación sería especulativa (por ejemplo, efectos vasculares o antiaterogénicos indirectos) y no corregiría el problema subyacente del receptor.

El puntaje alto (0,9929) es solo una predicción computacional. Sin estudios que la respalden, no puede considerarse una señal de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

Los datos compilados muestran productos con nimodipina como único principio activo y asociaciones (por ejemplo, NIVAS PLUS, con citicolina); la lista puede ser parcial. Principales autorizaciones:

<!-- review:begin ar-lic-20261124-nimodipina-1 -->

> **Corrección de verificación (2026-11-24)**: Texto original: «Los datos compilados muestran al menos 20 autorizaciones vigentes de productos con nimodipina como único principio activo (la lista puede ser parcial).» Corregido: según los datos (listado de medicamentos de PAMI), varios productos son asociaciones de nimodipina con citicolina (NIVAS PLUS) o con idebenona, por lo que no hay al menos 20 productos de nimodipina como único principio activo; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261124-nimodipina-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 12530 | NIVAS FORTE | 60 mg comp.rec.x 60 | Adium | Vigente |
| 17442 | NIVAS | 30 mg comp.rec.x 30 | Adium | Vigente |
| 34915 | NIMODILAT | comp.rec.x 30 | Lazar | Vigente |
| 8483 | NIMOTOP | 30 mg comp.x 60 | Bayer (PH) | Vigente |
| 27828 | EXPLANER | 30 mg comp.x 60 | Casasco | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo (nivel L5), sin ensayos ni literatura, y no existe un vínculo mecanístico plausible con el defecto del receptor de LDL.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de la nimodipina para evaluar un posible vínculo con el metabolismo lipídico
- Estudios preclínicos o clínicos que evalúen directamente la hipercolesterolemia familiar homocigota
- Revisión de las advertencias y contraindicaciones del prospecto de ANMAT para completar el análisis de seguridad

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nymalize (nimodipine) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e660fa26-b5c4-4d6d-8887-9e22b6666a10) |
| 2026-11-24 | «al menos 20 … como único principio activo» → también asociaciones | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

