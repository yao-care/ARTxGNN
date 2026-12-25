---
layout: default
title: Etoricoxib
parent: Solo Predicción del Modelo (L5)
nav_order: 139
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
description: "Etoricoxib: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L5). Indicación original: No disponible en las licencias de ANMAT (uso clínico conocido: artrit…"
monitor_inn: "ETORICOXIB"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis", "pulmonary hypertension", "benign prostatic hyperplasia (disease)", "kyphoscoliotic heart disease", "headache disorder", "trigeminal autonomic cephalalgia"]
---

# Etoricoxib
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Etoricoxib: De Indicación No Especificada en la Licencia a Trastorno de Migraña
{: .text-alpha }

## Resumen en Una Frase

Etoricoxib es un inhibidor selectivo de la COX-2 comercializado en Argentina, aunque los registros de ANMAT compilados para este informe no incluyen el texto de la indicación aprobada. Su uso clínico conocido abarca artritis reumatoide, artrosis, lumbalgia crónica, espondilitis anquilosante, dolor agudo y gota.
El modelo TxGNN predice que podría ser efectivo para **trastorno de migraña**, pero actualmente no hay **ningún ensayo clínico** registrado y solo **1 publicación** vinculada (una revisión de alcance no específica del fármaco). La predicción se apoya esencialmente en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en las licencias de ANMAT (uso clínico conocido: artritis reumatoide, artrosis, lumbalgia crónica, espondilitis anquilosante, dolor agudo y gota) |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Etoricoxib es un inhibidor selectivo de la COX-2 que reduce la síntesis de prostaglandina E2 (PGE2). Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Etoricoxib es (traducción no oficial): «Inhibidor de la ciclooxigenasa-2». Texto original en inglés: "Cyclooxygenase-2 inhibitor" ([ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146), CC BY-SA 3.0; consultado el 2026-11-19).

La PGE2 contribuye a la inflamación neurogénica y a la sensibilización trigeminovascular en la migraña, por lo que el mecanismo es plausible. Un estudio preclínico en ganglios trigeminales de rata (PMID 29209105, asociado a una entrada relacionada de susceptibilidad a migraña) evaluó el efecto de AINE, incluido etoricoxib, sobre la liberación de CGRP y PGE2, lo que ofrece apoyo mecanístico indirecto.

Sin embargo, la única publicación vinculada directamente a esta predicción es una revisión de alcance sobre cefalea inducida por ayuno en Ramadán, que no aporta datos de eficacia de etoricoxib en migraña. El puntaje elevado de TxGNN es solo una predicción.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [42841395](https://pubmed.ncbi.nlm.nih.gov/42841395/) | 2026 | Revisión | Pain management | Revisión de alcance sobre la cefalea atribuida al ayuno durante Ramadán; no ofrece datos específicos de etoricoxib en migraña |

<!-- review:begin ar-lt-20261225-etoricoxib-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Etoricoxib como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00792376](https://clinicaltrials.gov/study/NCT00792376) | "NSAIDs in Acute Achilles Tendinopathy: Effect on Pain Control, Leg Stiffness and Functional Recovery in Athletes" | Phase 4 | Completed | 56 | Argentine Tennis Association | 2009-08 – 2012-02 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-etoricoxib-1 -->

## Información de Mercado en Argentina

Los productos recogidos en estos datos son de monofármaco; los datos solo incluyen una parte de los productos (las cifras están en el resumen rápido). Los textos de indicación aprobada no figuran en los datos compilados. Se listan las 5 principales:

<!-- review:begin ar-lic-20261125b-etoricoxib-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Se registran 20 autorizaciones vigentes, todas de monofármaco (sin combinaciones ni canceladas).» Corregido: los datos de este medicamento solo incluyen una parte de los productos del listado de PAMI, y la frase daba como total o como número de filas mostradas una cifra fija que no coincide con ellos. Las cifras actuales están en el resumen rápido y en la tabla de Información de Mercado en Argentina. El estado del registro en ANMAT no está incluido en estos datos. Actualizado el 2026-12-01: se quitaron las cifras y los estados fijos de los productos; la situación actual está en el resumen rápido y en la tabla de la información de mercado. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261125b-etoricoxib-1 -->

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 54070 | BLOKIUM COX | 60 mg comp.x 28 | Casasco | Vigente |
| 58427 | FLOGOCOX CB 90 | 90 mg cáps. bl. x 14 | Bagó | Vigente |
| 33993 | ARCOXIA | 60 mg comp.rec.x 28 | Organon Arg. | Vigente |
| 54075 | FLOGOCOX 60 | 60 mg comp.x 28 | Bagó | Vigente |
| 54048 | DORICOXIB 120 | 120 mg comp.rec.x 10 | Roemmers | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-etoricoxib-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Etoricoxib los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Bagó | 3 |
| Laboratorio | Casasco | 2 |
| Laboratorio | Organon Arg. | 2 |
| Laboratorio | Roemmers | 2 |
| Laboratorio | Eczane | 2 |
| Laboratorio | Craveri | 2 |
| Laboratorio | otros 6 valor(es) | 7 |
| Marca comercial | BLOKIUM COX | 2 |
| Marca comercial | ARCOXIA | 2 |
| Marca comercial | OXUS 90 | 2 |
| Marca comercial | ETOREX | 2 |
| Marca comercial | ETIX | 2 |
| Marca comercial | FLOGOCOX CB 90 | 1 |
| Marca comercial | otros 9 valor(es) | 9 |
| Principio activo o asociación | etoricoxib | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-etoricoxib-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: la consulta se completó con un único registro, que corresponde a la diana farmacológica (COX-2) y no a una interacción con otro medicamento; no hay interacciones clínicas detalladas.
- **Señales de seguridad en la literatura vinculada a indicaciones relacionadas**:
  - Un reporte de caso describe hiperpotasemia potencialmente mortal y disfunción renal aguda con etoricoxib en un paciente tratado con telmisartán.
  - Un reporte de caso describe un posible síndrome de vasoconstricción cerebral reversible inducido por etoricoxib.
  - Como clase, los inhibidores de la COX-2 se asocian a riesgo cardiovascular y renal.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para migraña se basa únicamente en el modelo (nivel L5): no hay ensayos clínicos y la única publicación vinculada no aporta datos de eficacia. Aunque el mecanismo COX-2/PGE2 es plausible, no hay evidencia directa que justifique avanzar.

**Para avanzar se necesita:**
- Obtener el prospecto de ANMAT (advertencias, contraindicaciones e indicaciones aprobadas)
- Completar los datos del mecanismo de acción desde DrugBank
- Revisión sistemática de la literatura sobre inhibidores de COX-2 en migraña, incluyendo comparaciones con AINE establecidos
- Estudios clínicos controlados que evalúen eficacia en migraña, con evaluación del perfil de riesgo cardiovascular y renal

**Nota complementaria:** entre las demás predicciones, la **cefalea (headache disorder)** y la **cefalea autonómica trigeminal** tienen evidencia nivel L4 con serie de casos y reportes de caso (etoricoxib en cefalea punzante primaria, cefaleas sensibles a indometacina y cefalea tusígena secundaria). Podrían ser líneas de investigación más sólidas que la migraña, aunque aún sin ensayos controlados.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; versión anterior conservada en el registro) | [ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146) |
| 2026-12-01 | «20 autorizaciones» → sin cifra | Corregido (revisado el 2026-12-01; versión anterior conservada en el registro) | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

