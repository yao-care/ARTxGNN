---
layout: default
title: Olmesartan
parent: Solo Predicción del Modelo (L5)
nav_order: 204
drugbank_id: DB00275
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "OLMESARTAN"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
description: "Olmesartan: nueva indicación predicha, Angina de Prinzmetal (Prinzmetal angina) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 7 (en el listado vigente: 7)"
---

# Olmesartan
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

## Olmesartan: Angina de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Resumen en Una Frase

Olmesartán es un antagonista del receptor AT1 de la angiotensina II, con productos en los datos del listado de medicamentos de PAMI; los datos compilados no incluyen el texto de la indicación aprobada (las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado).
El modelo TxGNN predice que podría ser efectivo para **Angina de Prinzmetal** (puntaje 0,9984), pero para esta predicción **no hay ensayos clínicos ni publicaciones** que la respalden.
La única indicación con evidencia clínica parcial entre las diez predichas es la **migraña** (3 publicaciones, sin ensayos registrados).

<!-- review:begin ar-lic-20261201s-olmesartan-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Olmesartán es un antagonista del receptor AT1 de la angiotensina II, comercializado en Argentina en siete autorizaciones vigentes; los datos compilados no incluyen el texto de la indicación aprobada.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-olmesartan-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Angina de Prinzmetal (Prinzmetal angina) |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (7 de 7) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 7 (vigentes: 7) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados no incluyen una descripción detallada del mecanismo de acción. Según el conocimiento general de la clase, olmesartán es un antagonista del receptor AT1 de la angiotensina II, de uso habitual en hipertensión arterial. Esto es conocimiento farmacológico general y no proviene de la indicación registrada en ANMAT.

Para la angina de Prinzmetal (vasoespástica), un vínculo plausible sería la reducción del vasoespasmo mediante el bloqueo de la angiotensina II y la mejora de la función endotelial. Sin embargo, es solo una hipótesis: no se aportaron ensayos ni literatura que la respalden, y la predicción se basa únicamente en el modelo.

Otras predicciones de alto puntaje merecen una lectura distinta:
- **Migraña** (puntaje 0,9964): es la que cuenta con más respaldo clínico indirecto. Hay un estudio pequeño en pacientes hipertensos/prehipertensos, un comentario y una revisión sistemática de 2019 sobre IECA y ARA-II (nivel L3). El efecto en los estudios específicos de olmesartán puede estar confundido por la reducción de la presión arterial.
- **Hipertensión pulmonar** (0.9961): solo hay estudios preclínicos en ratas y ratones (L4), sin evidencia en humanos.
- **Alopecia y trastornos capilares congénitos**: no hay mecanismo plausible evidente; el puntaje proviene del modelo TxGNN (aprendizaje profundo) y podría reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para Angina de Prinzmetal.

Como referencia, el único ensayo identificado entre las predicciones corresponde a hipertensión pulmonar y se evaluó como no relevante:

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04330300](https://clinicaltrials.gov/study/NCT04330300) | Fase 4 | Suspendido | 2414 | Ensayo en COVID-19 sobre continuar o suspender IECA/ARA-II; no aborda hipertensión pulmonar |

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para Angina de Prinzmetal.

La literatura disponible para la predicción con mayor respaldo (migraña) es:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31515634](https://pubmed.ncbi.nlm.nih.gov/31515634/) | 2019 | Revisión sistemática | Current Pain and Headache Reports | Eficacia de IECA y ARA-II en la prevención de migraña episódica en adultos; respaldo a nivel de clase |
| [16618270](https://pubmed.ncbi.nlm.nih.gov/16618270/) | 2006 | Estudio clínico pequeño | Headache | Efecto de olmesartán sobre la frecuencia y gravedad de la migraña en pacientes con hipertensión/prehipertensión |
| [16942482](https://pubmed.ncbi.nlm.nih.gov/16942482/) | 2006 | Comentario/Carta | Headache | Comentario sobre olmesartán, migraña y presión arterial |

Para hipertensión pulmonar, la evidencia es preclínica (PMID [18209564](https://pubmed.ncbi.nlm.nih.gov/18209564/), [16336959](https://pubmed.ncbi.nlm.nih.gov/16336959/) y [17089097](https://pubmed.ncbi.nlm.nih.gov/17089097/)): en modelos de rata y ratón, olmesartán atenuó la hipertensión pulmonar inducida por monocrotalina e hipoxia, posiblemente mediante la inhibición de ERK1/2 y de señales proinflamatorias.

---

<!-- review:begin ar-lt-20261225-olmesartan-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Olmesartan como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT00696436](https://clinicaltrials.gov/study/NCT00696436) | An Efficacy and Safety Study of Azilsartan Medoxomil Compared to Valsartan and Olmesartan in Participants With Essential Hypertension. | Phase 3 | Completed | 1291 | Carlos Paz · Córdoba · Guaymayen y 11 centro(s) más | 2008-04 – 2009-08 |
| [NCT00696241](https://clinicaltrials.gov/study/NCT00696241) | Efficacy and Safety of Azilsartan Medoxomil in Participants With Essential Hypertension | Phase 3 | Completed | 1275 | Provincia de Buenos Aires · Provincia de Cordoba | 2007-06 – 2008-10 |
| [NCT01876368](https://clinicaltrials.gov/study/NCT01876368) | Efficacy and Safety of LCZ696 Compared to Olmesartan in Essential Hypertensive Patients Not Responsive to Olmesartan | Phase 3 | Completed | 376 | Novartis Investigative Site | 2013-09 – 2014-08 |
| [NCT00151775](https://clinicaltrials.gov/study/NCT00151775) | Assessment of Efficacy and Safety of Olmesartan Medoxomil in Children and Adolescent Patients With High Blood Pressure | Phase 2/3 | Completed | 362 | San Miguel de Tucumán · Bahía Blanca · Buenos Aires y 2 centro(s) más | 2005-05 – 2008-09 |
| [NCT01692301](https://clinicaltrials.gov/study/NCT01692301) | Study of the Safety and Efficacy of LCZ696 on Arterial Stiffness in Elderly Patients With Hypertension | Phase 2 | Completed | 454 | Novartis Investigative Site | 2012-12 – 2015-04 |
| [NCT00362115](https://clinicaltrials.gov/study/NCT00362115) | Safety and Efficacy of Azilsartan Medoxomil in Participants With Mild to Moderate Hypertension | Phase 2 | Completed | 449 | BA · Córdoba · Ushuaia | 2006-05 – 2006-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 6 registros; la tabla muestra 6, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-olmesartan-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 60980 | OLTUX | 40 mg comp.rec.x 30 | Nolter | Vigente |
| 40680 | OLMETEC | 40 mg comp.rec.x 28 | MSD Argentina S | Vigente |
| 40679 | OLMETEC | 20 mg comp.rec.x 28 | MSD Argentina S | Vigente |
| 60979 | OLTUX | 20 mg comp.rec.x 30 | Nolter | Vigente |
| 35191 | TENSONIT | 20 mg comp.rec.x 30 | Teva Argentina | Vigente |

La tabla muestra 5 de los 7 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Entre los productos de estos datos figuran también OLMETEC D 20/12.5 (40681) y OLMETEC D 40/12.5 (40682), de MSD Argentina; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-olmesartan-2 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Hay 7 autorizaciones vigentes en total; se muestran las 5 principales. Las otras dos corresponden a OLMETEC D 20/12.5 (40681) y OLMETEC D 40/12.5 (40682), de MSD Argentina.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-olmesartan-2 -->

---

<!-- review:begin ar-lf-20261225-olmesartan-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Olmesartan los datos contienen 7 producto(s): 7 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | MSD Argentina S | 4 |
| Laboratorio | Nolter | 2 |
| Laboratorio | Teva Argentina | 1 |
| Marca comercial | OLTUX | 2 |
| Marca comercial | OLMETEC | 2 |
| Marca comercial | TENSONIT | 1 |
| Marca comercial | OLMETEC D 20/12.5 | 1 |
| Marca comercial | OLMETEC D 40/12.5 | 1 |
| Principio activo o asociación | olmesartán | 5 |
| Principio activo o asociación | olmesartan+hidroclorotiazida | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 7 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-olmesartan-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 94 interacciones en total. Entre las principales:
  - **Mayor**: cloruro de potasio y bicarbonato de potasio (riesgo de hiperpotasemia).
  - **Moderada**: hidrocortisona, eluxadolina, exenatida, polietilenglicol con electrolitos y múltiples insulinas (humana, aspart, degludec, detemir, glargina, glulisina, lispro, entre otras).

Como contexto de seguridad, un reporte de caso reciente (2026) recuerda que los ARA-II están contraindicados en el embarazo por riesgo de oligohidramnios, disgenesia renal e hipoplasia pulmonar fetal. Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal (angina de Prinzmetal) se apoya solo en el puntaje del modelo (L5), sin ensayos ni publicaciones. La migraña es la línea con más respaldo (L3, "pregunta de investigación"), pero se basa en estudios pequeños y en datos de clase, con efecto confundido por la presión arterial.

**Para avanzar se necesita:**
- Obtener el prospecto de ANMAT (indicación aprobada, advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una búsqueda dirigida de evidencia clínica sobre olmesartán (o ARA-II) en angina vasoespástica.
- Para migraña, evaluar la viabilidad de un ensayo controlado en pacientes normotensos que separe el efecto antimigrañoso del hipotensor.
- Evaluar la compatibilidad de vías de administración y la similitud con la indicación original, hoy pendientes.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «comercializado, siete vigentes» → productos en los datos de PAMI; cifras en el resumen rápido | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-01 | «7 vigentes; las otras dos» → OLMETEC D también en los datos; cifras en el resumen rápido y la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 7 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 6 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

