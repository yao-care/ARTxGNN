---
layout: default
title: Hidrocortisona
parent: Evidencia Alta (L1-L2)
nav_order: 201
evidence_level: L1
indication_count: 9
drugbank_id: DB00741
monitor_inn: "Hydrocortisone"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo"]
last_modified_at: 2026-11-25
description: "Hidrocortisona: nueva indicación predicha, Alopecia areata (nivel de evidencia L1). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Hidrocortisona
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **9** 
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

## Hidrocortisona: Alopecia areata
{: .text-alpha }

## Resumen en Una Frase

La hidrocortisona es un corticosteroide con actividad antiinflamatoria e inmunosupresora, comercializado en Argentina en varias presentaciones, entre ellas tópicas, rectales (pomadas y supositorios), óticas, orales e inyectables. El modelo TxGNN predice que podría ser efectiva para **alopecia areata (alopecia areata)**, con **1 ensayo clínico** y **20 publicaciones** asociadas. Sin embargo, el único ensayo usó la hidrocortisona como comparador de baja potencia, por lo que no demuestra su eficacia.

<!-- review:begin ar-lic-20261201f-hidrocortisona-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «comercializado en Argentina en presentaciones tópicas, orales e inyectables.» Se corrigió la descripción de las formas farmacéuticas (verificación 2026-12-01): la frase se basaba solo en parte de los productos; se contrastó con todos los productos de este principio activo en el listado de medicamentos de PAMI (versión 2026-03 y listado vigente). Las cifras y el estado actuales están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos (datos abiertos; versión 2026-03 y listado vigente)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201f-hidrocortisona-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Alopecia areata |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L1 (ver nota en la conclusión) |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Hidrocortisona (traducción no oficial): «La hidrocortisona es un glucocorticoide. Los glucocorticoides, esteroides corticosuprarrenales, causan efectos metabólicos variados. Además, modifican las respuestas inmunitarias del organismo a diversos estímulos..» Texto original en inglés: "Hydrocortisone is a glucocorticoid. Glucocorticoids, adrenocortical steroids, cause varied metabolic effects. In addition, they modify the body's immune responses to diverse stimuli.." ([DailyMed: Alkindi Sprinkle (hydrocortisone) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26c13a5f-7119-4c6a-bf10-fda4e07d7682), versión del 2026-04-21; consultado el 2026-11-19). Según la información conocida, la hidrocortisona es un corticosteroide de baja potencia con efecto antiinflamatorio e inmunosupresor.

La alopecia areata es una enfermedad autoinmune mediada por linfocitos T que atacan los folículos pilosos. Un corticosteroide local podría reducir la inflamación alrededor del folículo, lo que explica la plausibilidad mecanística de la predicción.

Hay una limitación importante: en alopecia areata suelen preferirse corticosteroides de mayor potencia. Existen además informes históricos (décadas de 1950 y 1960) de inyecciones intradérmicas de hidrocortisona, de baja calidad metodológica.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01453686](https://clinicaltrials.gov/study/NCT01453686) | Fase 3 | Completado | 41 | Clobetasol 0,05 % en crema frente a hidrocortisona 1 % en crema en niños con alopecia areata. La hidrocortisona fue el comparador de baja potencia, no el fármaco en estudio. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24226568](https://pubmed.ncbi.nlm.nih.gov/24226568/) | 2014 | ECA | JAMA Dermatology | Clobetasol 0,05 % frente a hidrocortisona 1 % en niños con alopecia areata; publicación del ensayo NCT01453686. |
| [13368875](https://pubmed.ncbi.nlm.nih.gov/13368875/) | 1956 | Serie de casos histórica | Medical Times | Tratamiento de alopecia areata con cortisona, hidrocortisona y análogos. |
| [13610145](https://pubmed.ncbi.nlm.nih.gov/13610145/) | 1958 | Reporte clínico histórico | Der Hautarzt | Crecimiento de pelo tras inyección intracutánea de hidrocortisona. |
| [14158891](https://pubmed.ncbi.nlm.nih.gov/14158891/) | 1963 | Reporte clínico histórico | Actas Dermo-Sifiliográficas | Inyecciones intradérmicas de hidrocortisona en alopecia areata. |
| [13525930](https://pubmed.ncbi.nlm.nih.gov/13525930/) | 1958 | Revisión | J Med Soc New Jersey | Revisión de alopecia areata y otros problemas del cuero cabelludo. |
| [15692503](https://pubmed.ncbi.nlm.nih.gov/15692503/) | 2005 | Reporte de casos | J Am Acad Dermatol | Cuatro casos de alopecia areata congénita tratados con minoxidil y diversos tópicos. |
| [28094416](https://pubmed.ncbi.nlm.nih.gov/28094416/) | 2017 | Reporte de caso veterinario | Tierarztl Prax K | Alopecia areata en un perro; el acetato de hidrocortisona tópico no fue eficaz. |

<!-- review:begin ar-lt-20261225-hidrocortisona-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Hidrocortisona como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Hospital Británico de Buenos Aires-Oncology ( Site 0202) · Instituto de Investigaciones Clínicas Mar del Plata ( Site 0201) · Asociación de Beneficencia Hospital Sirio Libanés ( Site 0205) y 4 centro(s) más | 2023-12-31 – 2030-03-29 |
| [NCT02303821](https://clinicaltrials.gov/study/NCT02303821) | Study of Carfilzomib in Combination With Induction Chemotherapy in Children With Relapsed or Refractory Acute Lymphoblastic Leukemia | Phase 1 | Completed | 141 | Hospital Aleman · Hospital Italiano de Buenos Aires · Hospital Universitario Austral | 2015-02-16 – 2024-06-28 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-hidrocortisona-1 -->

## Información de Mercado en Argentina

Los datos solo incluyen una parte de los productos y la lista puede ser parcial; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección. Los textos de indicación aprobada no están registrados en los datos locales.

<!-- review:begin ar-lic-20261125b-hidrocortisona-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Se listan 20 autorizaciones vigentes; el total es de al menos 20 y la lista puede ser parcial.» Corregido: los datos de este medicamento solo incluyen una parte de los productos del listado de PAMI, y la frase daba como total o como número de filas mostradas una cifra fija que no coincide con ellos. Las cifras actuales están en el resumen rápido y en la tabla de Información de Mercado en Argentina. El estado del registro en ANMAT no está incluido en estos datos. Actualizado el 2026-12-01: se quitaron las cifras y los estados fijos de los productos; la situación actual está en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261125b-hidrocortisona-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 26462 | ALFACORT | 1% emuls.x 15 ml | Cassará | Vigente |
| 24231 | ALFACORT | 1% cr.x 30 g | Cassará | Vigente |
| 38925 | DEMACORT | cr.x 15 g | Andrómaco | Vigente |
| 2048 | MICROSONA | 1% cr.x 15 g | Siegfried | Vigente |
| 7742 | HIDROCORTISONA RICHET | 500 mg liof.f.a.x 1 | Richet | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-hidrocortisona-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Hidrocortisona los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Cassará | 4 |
| Laboratorio | Siegfried | 3 |
| Laboratorio | Andrómaco | 2 |
| Laboratorio | Klonal | 2 |
| Laboratorio | Fortbenton | 2 |
| Laboratorio | Nolter | 2 |
| Laboratorio | otros 5 valor(es) | 5 |
| Marca comercial | ALFACORT | 3 |
| Marca comercial | MICROSONA | 3 |
| Marca comercial | HIDROCORTISONA | 2 |
| Marca comercial | MEDROCIL | 2 |
| Marca comercial | PROCTYL HC | 2 |
| Marca comercial | DEMACORT | 1 |
| Marca comercial | otros 7 valor(es) | 7 |
| Principio activo o asociación | hidrocortisona | 15 |
| Principio activo o asociación | lidocaína+hidrocortisona | 3 |
| Principio activo o asociación | oxitetraciclina+hidrocortisona | 1 |
| Principio activo o asociación | hidrocortisona+asoc. | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-hidrocortisona-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo de Fase 3 completado en alopecia areata, pero la hidrocortisona fue solo el comparador de baja potencia y el resto de la literatura es histórica o de casos. El nivel L1 asignado en los datos es discutible: no hay dos ECA de Fase 3 que prueben la hidrocortisona como fármaco en estudio, por lo que una lectura conservadora sería un nivel inferior.

**Para avanzar se necesita:**
- Revisar el resultado del ensayo NCT01453686 y su publicación (PMID 24226568) para cuantificar la respuesta con hidrocortisona 1 %.
- Datos de mecanismo de acción y del prospecto (advertencias y contraindicaciones) de las autorizaciones locales.
- Comparación con corticosteroides de mayor potencia, que son los preferidos en la práctica.
- Un estudio controlado que evalúe la hidrocortisona como intervención principal.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Alkindi Sprinkle (hydrocortisone) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26c13a5f-7119-4c6a-bf10-fda4e07d7682) |
| 2026-12-01 | «Se listan 20» → sin cifra | Corregido (revisado el 2026-12-01; versión anterior conservada en el registro) | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-01 | presentaciones: también rectales y óticas | Corregido | [PAMI – Listado de precios de medicamentos (datos abiertos; versión 2026-03 y listado vigente)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

