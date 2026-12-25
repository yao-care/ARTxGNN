---
layout: default
title: Mosapride
parent: Solo Predicción del Modelo (L5)
nav_order: 196
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Mosapride: nueva indicación predicha, Insomnio (nivel de evidencia L5). Indicación original: Trastornos gastrointestinales (uso procinético"
monitor_inn: "MOSAPRIDE"
drugbank_id: DB11675
predicted_indications: ["insomnia (disease)"]
---

# Mosapride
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

## Mosaprida: De Trastornos Gastrointestinales a Insomnio
{: .text-alpha }

## Resumen en Una Frase

Mosaprida es un agonista selectivo del receptor 5-HT4, utilizado como procinético gastrointestinal para acelerar el vaciamiento gástrico en los países donde está autorizado.
El modelo TxGNN predice que podría ser efectivo para **insomnio**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Trastornos gastrointestinales (uso procinético; el texto de indicación no figura en las autorizaciones locales) |
| Nueva Indicación Predicha | Insomnio |
| Puntaje de Predicción TxGNN | 0.9987 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (10 de 10) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 10 (vigentes: 10) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Mosaprida es un agonista selectivo del receptor 5-HT4 (gen HTR4) con actividad procinética gastrointestinal. Su metabolito activo principal (M1) también presenta actividad antagonista sobre el receptor 5-HT3. Actualmente no se dispone de datos detallados y verificados sobre el mecanismo de acción dentro de los datos compilados para este informe.

Un vínculo plausible, pero no validado, pasaría por la modulación serotoninérgica del eje intestino-cerebro: las molestias gastrointestinales pueden alterar el sueño y la señalización por serotonina participa en la regulación del ciclo sueño-vigilia.

Sin embargo, no existe en los datos disponibles un mecanismo directo que conecte el agonismo 5-HT4 con una mejora del sueño, y este no es un mecanismo hipnótico reconocido. El puntaje alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; no constituye evidencia clínica, y la predicción debe tratarse solo como generadora de hipótesis.

<!-- review:begin ar-lt-20261225-mosapride-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Mosapride como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT02056405](https://clinicaltrials.gov/study/NCT02056405) | Effect of Mosapride on Postoperative Ileus in Patients Undergoing Colorectal Surgery | Phase 4 | Unknown | 90 | Italian Hospital of Buenos Aires | 2015-12 – 2017-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-mosapride-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 31829 | VAGANTYL | 5 mg comp.rec.x 30 | Sidus | Vigente |
| 42057 | GASTROKIN | 5 mg comp.rec.x 30 | Sanitas | Vigente |
| 37453 | LEVUSID | 5 mg comp.x 30 | Eurofarma | Vigente |
| 37452 | LEVUSID | 5 mg comp.x 20 | Eurofarma | Vigente |
| 27070 | INTESUL | 5 mg comp.rec.x 60 | Beta | Vigente |

La tabla muestra 5 de los 10 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de monofármaco (entre ellos MOSAR de Elea y una presentación en gotas de VAGANTYL, 5 mg/ml x 20 ml); las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-mosapride-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Existen 10 autorizaciones vigentes en total, todas de monofármaco (también hay MOSAR de Elea y una presentación en gotas de VAGANTYL, 5 mg/ml x 20 ml).» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-mosapride-1 -->

<!-- review:begin ar-lf-20261225-mosapride-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Mosapride los datos contienen 10 producto(s): 10 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Sidus | 3 |
| Laboratorio | Eurofarma | 2 |
| Laboratorio | Beta | 2 |
| Laboratorio | Elea | 2 |
| Laboratorio | Sanitas | 1 |
| Marca comercial | VAGANTYL | 3 |
| Marca comercial | LEVUSID | 2 |
| Marca comercial | INTESUL | 2 |
| Marca comercial | MOSAR | 2 |
| Marca comercial | GASTROKIN | 1 |
| Principio activo o asociación | mosapride | 10 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 10 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-mosapride-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La única base de la predicción es un puntaje computacional alto, sin ensayos clínicos, literatura ni mecanismo directo que la sustente (nivel L5). Además, no se dispone de información de seguridad del prospecto local.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias y contraindicaciones)
- Completar los datos del mecanismo de acción desde DrugBank
- Revisión de literatura preclínica y clínica sobre receptores 5-HT4/5-HT3 y regulación del sueño
- Establecer una hipótesis mecanística verificable antes de plantear estudios exploratorios
- Evaluar la compatibilidad de vías de administración y el perfil de seguridad en la población con insomnio

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «10 vigentes» → monofármaco (MOSAR, VAGANTYL gotas); cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 10 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

