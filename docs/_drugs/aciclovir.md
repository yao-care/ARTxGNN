---
layout: default
title: Aciclovir
parent: Solo Predicción del Modelo (L5)
nav_order: 15
evidence_level: L5
indication_count: 10
drugbank_id: DB00787
monitor_inn: "Acyclovir"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "common wart", "post-infectious neuralgia", "hepatitis C induced liver cirrhosis", "eosinophilic pustular folliculitis", "sequela of COVID-19", "vulvovaginal candidiasis", "papular urticaria", "disease of orbital region", "epidemic keratoconjunctivitis"]
last_modified_at: 2026-11-25
description: "Aciclovir: nueva indicación predicha, queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Aciclovir
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Aciclovir: queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumen en Una Frase

Aciclovir es un antiviral análogo de nucleósidos que se comercializa en Argentina en comprimidos, cápsulas, suspensión, liofilizado inyectable y, asociado a hidrocortisona, en presentaciones de uso tópico.
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis)**, pero no hay ensayos clínicos y las **2 publicaciones** recuperadas no estudian directamente esta enfermedad, por lo que la predicción carece de respaldo clínico.

<!-- review:begin ar-lic-20261125-aciclovir-1 -->

> **Corrección de verificación (2026-11-25)**: Texto original: «se comercializa en Argentina en comprimidos, cápsulas, suspensión y liofilizado inyectable.» Corregido: desde el 2026-11-25 se incorporan a los datos los productos del listado vigente de PAMI posteriores a marzo de 2026, con el mismo criterio de recogida; la frase ya no coincidía con ellos. Las cifras actuales están en el resumen rápido y en la tabla de Información de Mercado en Argentina. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261125-aciclovir-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | queratoconjuntivitis epitelial punteada (punctate epithelial keratoconjunctivitis) |
| Puntaje de Predicción TxGNN | 0.9967 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Aciclovir (traducción no oficial): «El aciclovir es un análogo sintético de nucleósido de purina con actividad inhibitoria in vitro e in vivo contra los virus del herpes simple tipo 1 (VHS-1) y tipo 2 (VHS-2) y el virus de la varicela-zóster (VVZ). La actividad inhibitoria del aciclovir es altamente selectiva debido a su afinidad por la enzima timidina cinasa (TK) codificada por el VHS y el VVZ.» Texto original en inglés: "Acyclovir is a synthetic purine nucleoside analogue with in vitro and in vivo inhibitory activity against herpes simplex virus types 1 (HSV-1), 2 (HSV-2), and varicella-zoster virus (VZV). The inhibitory activity of acyclovir is highly selective due to its affinity for the enzyme thymidine kinase (TK) encoded by HSV and VZV." ([DailyMed: acyclovir prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=499c6a98-0614-4ded-8526-909942bae8a4), versión del 2026-06-26; consultado el 2026-11-19). Por conocimiento general, aciclovir es un análogo de nucleósidos que, tras ser activado por la timidina quinasa viral, inhibe la ADN polimerasa de los herpesvirus (HSV, VZV).

La queratoconjuntivitis epitelial punteada puede tener causa viral (por ejemplo, HSV o adenovirus), por lo que existe un vínculo plausible solo en los casos de origen herpético. Los adenovirus carecen de timidina quinasa viral, por lo que no cabe esperar eficacia en ese contexto.

La literatura recuperada trata de queratoconjuntivitis microsporidial y de lipidosis corneal en pacientes con SIDA, dos cuadros que no responden a aciclovir. El puntaje alto del modelo no está respaldado por evidencia clínica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21934222](https://pubmed.ncbi.nlm.nih.gov/21934222/) | 2011 | Serie de casos | Indian J Pathol Microbiol | Características de la queratoconjuntivitis microsporidial en una cohorte del este de la India; no evalúa aciclovir ni la enfermedad predicha |
| [7825685](https://pubmed.ncbi.nlm.nih.gov/7825685/) | 1995 | Serie de casos | Am J Ophthalmol | Lipidosis corneal inducida por fármacos en dos pacientes con SIDA; no aborda la enfermedad predicha |

---

<!-- review:begin ar-lt-20261225-aciclovir-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Aciclovir como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT03443869](https://clinicaltrials.gov/study/NCT03443869) | Letermovir Versus Valganciclovir to Prevent Human Cytomegalovirus Disease in Kidney Transplant Recipients (MK-8228-002) | Phase 3 | Completed | 601 | Hospital El Cruce Nestor Carlos Kirchner ( Site 0351) · CEMIC ( Site 0352) · Instituto de Nefrologia Nephrology S.A. ( Site 0182) y 3 centro(s) más | 2018-05-03 – 2022-04-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-aciclovir-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 15577 | LISOVYR 800 | comp.rec.x 20 | Elea | Vigente |
| 17127 | XICLOVIR 800 | comp.x 40 | Lazar | Vigente |
| 17126 | XICLOVIR 800 | comp.x 20 | Lazar | Vigente |
| 50570 | XICLOVIR | 400 mg comp. x 20 | Lazar | Vigente |
| 49805 | VIROSTATIC 800 | comp.x 20 | Cassará | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

La lista puede ser parcial: los datos solo incluyen una parte de los productos (las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección).

<!-- review:begin ar-lic-20261201s-aciclovir-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «se registran al menos 20 autorizaciones, todas vigentes.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-aciclovir-1 -->

---

<!-- review:begin ar-lf-20261225-aciclovir-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Aciclovir los datos contienen 20 producto(s): 20 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Lafedar | 5 |
| Laboratorio | Elea | 4 |
| Laboratorio | Lazar | 4 |
| Laboratorio | Roemmers | 4 |
| Laboratorio | Cassará | 1 |
| Laboratorio | Filaxis Farmac. | 1 |
| Laboratorio | otros 1 valor(es) | 1 |
| Marca comercial | LAFEVIR | 5 |
| Marca comercial | POVIRAL | 4 |
| Marca comercial | LISOVYR 800 | 2 |
| Marca comercial | XICLOVIR 800 | 2 |
| Marca comercial | XICLOVIR | 2 |
| Marca comercial | VIROSTATIC 800 | 1 |
| Marca comercial | otros 4 valor(es) | 4 |
| Principio activo o asociación | aciclovir | 20 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 20 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-aciclovir-1 -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen aciclovir en queratoconjuntivitis epitelial punteada; la literatura recuperada se refiere a otras enfermedades. Por ello el nivel de evidencia es L5 y el puntaje del modelo no basta por sí solo para avanzar.

**Para avanzar se necesita:**
- Definir si el cuadro predicho corresponde a casos de etiología herpética, único escenario con mecanismo plausible.
- Búsqueda dirigida de estudios clínicos de aciclovir en queratoconjuntivitis viral epitelial.
- Datos del mecanismo de acción y del prospecto aprobado por ANMAT (advertencias y contraindicaciones).
- Evaluar la vía de administración (por ejemplo, oftálmica).

<!-- review:begin ar-lic-20261125-aciclovir-2 -->

> **Corrección de verificación (2026-11-25)**: Texto original: «Evaluar la vía de administración (por ejemplo, oftálmica), ya que las presentaciones locales son orales y un liofilizado inyectable.» Corregido: desde el 2026-11-25 se incorporan a los datos los productos del listado vigente de PAMI posteriores a marzo de 2026, con el mismo criterio de recogida; la frase ya no coincidía con ellos. Las cifras actuales están en el resumen rápido y en la tabla de Información de Mercado en Argentina. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades).

<!-- review:end ar-lic-20261125-aciclovir-2 -->

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-06 | Eliminado: «3. **Ausencia de datos regulatorios en Argentina**: El fármaco no cuenta con autorizaciones de comercialización registradas en Argentina (0 » | Ya no aparece tras regenerar el informe (2026-11-16: The report was regenerated on 2026-11-16 with new predictions; this sentence is no longer on the page; antes: Corregido) | [PAMI – Medicamentos para entidades (datos abiertos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-11-06 | Eliminado: «No se identificaron autorizaciones de comercialización vigentes (total de licencias: 0)» | Ya no aparece tras regenerar el informe (2026-11-16: The report was regenerated on 2026-11-16 with new predictions; this sentence is no longer on the page; antes: Corregido) | [PAMI – Medicamentos para entidades (datos abiertos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: acyclovir prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=499c6a98-0614-4ded-8526-909942bae8a4) |
| 2026-11-25 | Se añaden las presentaciones tópicas | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-11-25 | Próximos pasos: eliminada la premisa sobre las presentaciones locales | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv); [PAMI – Medicamentos para entidades (ficha del conjunto de datos)](https://datos.pami.org.ar/api/3/action/package_show?id=medicamentos-para-entidades) |
| 2026-12-01 | «al menos 20, todas vigentes» → recogida parcial; cifras y estado en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 20 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

