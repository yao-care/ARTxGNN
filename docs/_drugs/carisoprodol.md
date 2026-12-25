---
layout: default
title: Carisoprodol
parent: Solo Predicción del Modelo (L5)
nav_order: 83
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Carisoprodol: nueva indicación predicha, Insomnio (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "CARISOPRODOL"
predicted_indications: ["insomnia (disease)"]
---

# Carisoprodol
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

## Carisoprodol: De Indicación Original No Especificada a Insomnio
{: .text-alpha }

## Resumen en Una Frase

Carisoprodol es un relajante muscular de acción central, comercializado en Argentina en múltiples presentaciones, aunque los datos compilados no incluyen el texto de la indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **insomnio**,
con **0 ensayos clínicos** y **1 publicación** (indirectamente relacionada) que actualmente respaldan esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Insomnio |
| Puntaje de Predicción TxGNN | 0.9902 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (10 de 10) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 10 (vigentes: 10) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Carisoprodol (traducción no oficial): «No se ha identificado con claridad el mecanismo de acción del carisoprodol para aliviar las molestias asociadas a afecciones musculoesqueléticas agudas dolorosas. En estudios en animales, la relajación muscular inducida por el carisoprodol se asocia a una alteración de la actividad interneuronal en la médula espinal y en la formación reticular descendente del encéfalo.» Texto original en inglés: "The mechanism of action of carisoprodol in relieving discomfort associated with acute painful musculoskeletal conditions has not been clearly identified. In animal studies, muscle relaxation induced by carisoprodol is associated with altered interneuronal activity in the spinal cord and in the descending reticular formation of the brain." ([DailyMed: Carisoprodol Tablets, Usp, 350 Mg (carisoprodol) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1f08f4af-37c2-49b5-a4e3-284414f866fa), versión del 2026-11-03; consultado el 2026-11-19). Según la información farmacológica general, carisoprodol es un relajante muscular de acción central. Su metabolito activo, el meprobamato, tiene efectos sedantes y ansiolíticos de tipo barbitúrico, y el propio carisoprodol modula los receptores GABA-A. Esto es una inferencia a partir de farmacología general y no proviene de los datos proporcionados.

Esa actividad sedante ofrece una justificación biológica plausible para promover el sueño. Además, los calambres musculares nocturnos pueden alterar el sueño, lo que conecta de forma indirecta el uso como relajante muscular con el insomnio.

Debe tenerse en cuenta que el puntaje de 0.9902 es una predicción computacional y no constituye evidencia clínica. La similitud entre la indicación original y la nueva no pudo evaluarse por falta de datos.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [22963024](https://pubmed.ncbi.nlm.nih.gov/22963024/) | 2012 | Revisión | American Family Physician | Revisión sobre calambres nocturnos en las piernas, que pueden causar insomnio intenso. Trata los calambres, no el tratamiento del insomnio, por lo que la relevancia es solo indirecta |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 49423 | LISTAFLEX | comp.x 30 | Finadiet | Vigente |
| 15750 | LISTAFLEX | comp.x 20 | Finadiet | Vigente |
| 40275 | NAPRUX DISTEN | comp.x 30 | Andrómaco | Vigente |
| 8367 | FLEXICAMIN | comp.x 20 | Roemmers | Vigente |
| 8258 | SOLOCALM FLEX | comp.x 20 | Laboratorios Be | Vigente |

La tabla muestra 5 de los 10 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Además de LISTAFLEX (monofármaco), los productos son asociaciones de carisoprodol con piroxicam o con naproxeno.

<!-- review:begin ar-lic-20261124-carisoprodol-1 -->

> **Corrección de verificación (2026-11-24)**: Texto original: «Se muestran 5 de las 10 autorizaciones vigentes (todas de monofármaco).» Corregido: según los datos (listado de medicamentos de PAMI), salvo LISTAFLEX, los productos son asociaciones de carisoprodol con piroxicam (FLEXICAMIN, SOLOCALM) o con naproxeno (NAPRUX DISTEN); las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261124-carisoprodol-1 -->

<!-- review:begin ar-lf-20261225-carisoprodol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Carisoprodol los datos contienen 10 producto(s): 10 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Roemmers | 4 |
| Laboratorio | Finadiet | 2 |
| Laboratorio | Andrómaco | 2 |
| Laboratorio | Laboratorios Be | 2 |
| Marca comercial | LISTAFLEX | 2 |
| Marca comercial | NAPRUX DISTEN | 2 |
| Marca comercial | FLEXICAMIN B12 | 2 |
| Marca comercial | FLEXICAMIN | 1 |
| Marca comercial | SOLOCALM FLEX | 1 |
| Marca comercial | FLEXICAMIN A | 1 |
| Marca comercial | otros 1 valor(es) | 1 |
| Principio activo o asociación | piroxicam+carisoprodol+asoc. | 4 |
| Principio activo o asociación | carisoprodol | 2 |
| Principio activo o asociación | naproxeno+carisoprodol | 2 |
| Principio activo o asociación | piroxicam+carisoprodol | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 10 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-carisoprodol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (relaciones fármaco-enfermedad del modelo, no texto de prospecto): epilepsia, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, hipotiroidismo, úlcera péptica, enfermedad inflamatoria intestinal, hiperplasia prostática benigna, trastornos hipotensivos, gota, abuso/dependencia de sustancias, hemofilia, anemias, colitis por *Clostridium difficile*, paro cardíaco súbito, enfermedades de la conducción cardíaca, insuficiencia respiratoria e insuficiencia suprarrenal (incluida la enfermedad de Addison), entre otras.
- **Interacciones farmacológicas**: se registraron 100 interacciones. Entre las principales:
  - Gravedad **mayor**: morfina y morfina liposomal.
  - Gravedad **moderada**: dronabinol, metoclopramida, nabilona, opio, sibutramina, difenoxina y difenoxilato.
  - Otras interacciones de gravedad no determinada: fentermina, pantoprazol, glimepirida, mesalazina, doxiciclina, clotrimazol, metformina, omeprazol, sucralfato, rosiglitazona y lansoprazol.
- **Consideraciones adicionales** (según el análisis de la predicción): potencial de abuso y dependencia, síndrome de abstinencia y depresión aditiva del sistema nervioso central, especialmente combinado con opioides, benzodiacepinas y otros sedantes.

No se dispone de las advertencias ni contraindicaciones del prospecto de ANMAT; consultar el prospecto para completar la información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (L5), sin ensayos clínicos y con una sola publicación de relevancia indirecta. Además, el perfil de seguridad (abuso, dependencia, depresión del SNC e interacciones con opioides y sedantes) pesa de forma importante en contra de un uso hipnótico.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias, contraindicaciones e indicación aprobada)
- Datos del mecanismo de acción (MOA) desde DrugBank
- Búsqueda de estudios clínicos y literatura específicos sobre carisoprodol o meprobamato en insomnio
- Evaluación del riesgo de abuso y dependencia frente a alternativas existentes para el insomnio
- Análisis de compatibilidad de vía de administración y similitud con la indicación original

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Carisoprodol Tablets, Usp, 350 Mg (carisoprodol) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1f08f4af-37c2-49b5-a4e3-284414f866fa) |
| 2026-11-24 | «todas de monofármaco» → la mayoría asociaciones | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 10 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

