---
layout: default
title: Clotrimazol
parent: Solo Predicción del Modelo (L5)
nav_order: 124
evidence_level: L5
indication_count: 2
drugbank_id: DB00257
monitor_inn: "Clotrimazole"
predicted_indications: ["acne (disease)", "postmenopausal atrophic vaginitis"]
last_modified_at: 2026-11-24
description: "Clotrimazol: nueva indicación predicha, acné (acne (disease)) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 9 (en el listado vigente: 9)"
---

# Clotrimazol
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

## Clotrimazol: acné (acne (disease))
{: .text-alpha }

## Resumen en Una Frase

Clotrimazol es un antifúngico imidazólico de uso tópico, comercializado en Argentina en cremas, spray y polvo dérmico.
El modelo TxGNN predice que podría ser efectivo para **acné (acne (disease))**, pero la evidencia es muy limitada: **1 ensayo clínico** suspendido (con un producto combinado) y **ninguna publicación** respaldan esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | acné (acne (disease)) |
| Puntaje de Predicción TxGNN | 0.9986 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (9 de 9) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 9 (vigentes: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clotrimazol (traducción no oficial): «El clotrimazol es un agente antifúngico de amplio espectro que inhibe el crecimiento de levaduras patógenas al alterar la permeabilidad de las membranas celulares. La acción del clotrimazol es fungistática a concentraciones del fármaco de hasta 20 mcg/mL y puede ser fungicida in vitro contra Candida albicans y otras especies del género Candida a concentraciones más altas.» Texto original en inglés: "Clotrimazole is a broad-spectrum antifungal agent that inhibits the growth of pathogenic yeasts by altering the permeability of cell membranes. The action of clotrimazole is fungistatic at concentrations of drug up to 20 mcg/mL and may be fungicidal in vitro against Candida albicans and other species of the genus Candida at higher concentrations." ([DailyMed: clotrimazole prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=980736aa-751a-4642-ab85-a309435fd02f), versión del 2025-03-27; consultado el 2026-11-19). Según la información conocida, el clotrimazol es un antifúngico imidazólico que inhibe la síntesis de ergosterol fúngico (lanosterol 14-alfa-desmetilasa, CYP51). También se han descrito cierta actividad antibacteriana y antiinflamatoria, y acción frente a *Malassezia*, levadura implicada en algunas afecciones foliculares y acneiformes.

Este vínculo es indirecto y especulativo. No hay evidencia directa que relacione al clotrimazol con la fisiopatología del acné vulgar (*Cutibacterium acnes*, producción de sebo, hiperqueratinización folicular, inflamación). El puntaje elevado del modelo es una predicción computacional y no reemplaza la evidencia clínica.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01244256](https://clinicaltrials.gov/study/NCT01244256) | Fase 2/3 | Suspendido | 80 | Eficacia comparativa de la combinación betametasona/beclometasona + gentamicina + clotrimazol en crema en dermatosis contaminada con lesiones bilaterales simétricas. Sin resultados disponibles. |

Este ensayo evalúa un producto combinado, por lo que cualquier efecto no puede atribuirse al clotrimazol solo. Además, la descripción apunta a una dermatosis contaminada y no necesariamente a acné vulgar. Su relevancia se considera débil e indirecta (grado C).

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 34526 | MYCANDEN | cr.x 20 g | Ronnet | Vigente |
| 2042 | MICOMAZOL | cr.derm.x 30 g | Siegfried | Vigente |
| 32028 | MYCANDEN | spray x 60 ml | Ronnet | Vigente |
| 20139 | IKOLAN | 1% cr.x 25 g | Siegfried | Vigente |
| 32425 | MICOSEP | pasta dérm.x 30 g | Cassará | Vigente |

La tabla muestra 5 de los 9 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Además de los productos de clotrimazol como único principio activo, hay asociaciones con betametasona (LOTRICOMB) o con gentamicina y betametasona (METAMAR PLUS, DICASONE COMPLEX).

<!-- review:begin ar-lic-20261124-clotrimazol-1 -->

> **Corrección de verificación (2026-11-24)**: Texto original: «Se muestran las 5 primeras de 9 autorizaciones vigentes, todas de productos de un solo principio activo.» Corregido: según los datos (listado de medicamentos de PAMI), LOTRICOMB, METAMAR PLUS y DICASONE COMPLEX son asociaciones de clotrimazol con betametasona (y gentamicina); las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261124-clotrimazol-1 -->

<!-- review:begin ar-lf-20261225-clotrimazol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Clotrimazol los datos contienen 9 producto(s): 9 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Ronnet | 3 |
| Laboratorio | Siegfried | 2 |
| Laboratorio | Cassará | 1 |
| Laboratorio | Organon Arg. | 1 |
| Laboratorio | Mar | 1 |
| Laboratorio | Baliarda | 1 |
| Marca comercial | MYCANDEN | 3 |
| Marca comercial | MICOMAZOL | 1 |
| Marca comercial | IKOLAN | 1 |
| Marca comercial | MICOSEP | 1 |
| Marca comercial | LOTRICOMB | 1 |
| Marca comercial | METAMAR PLUS | 1 |
| Marca comercial | otros 1 valor(es) | 1 |
| Principio activo o asociación | clotrimazol | 6 |
| Principio activo o asociación | gentamicina+clotrimazol+betamet. | 2 |
| Principio activo o asociación | clotrimazol+betametasona | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 9 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-clotrimazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo: no hay estudios que evalúen directamente el clotrimazol en acné, y el único ensayo registrado está suspendido y usa una combinación con corticoide y antibiótico. Por ello el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones) de ANMAT
- Estudios preclínicos o clínicos que evalúen clotrimazol solo en acné
- Confirmar la relevancia del único ensayo registrado y su indicación real
- Evaluar la compatibilidad de vías de administración y la similitud con la indicación original

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: clotrimazole prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=980736aa-751a-4642-ab85-a309435fd02f) |
| 2026-11-24 | «todas de un solo principio activo» → también asociaciones | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 9 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

