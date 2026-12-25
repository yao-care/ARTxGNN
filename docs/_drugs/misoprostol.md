---
layout: default
title: Misoprostol
parent: Solo Predicción del Modelo (L5)
nav_order: 193
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Misoprostol: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: No disponible en los datos compilados"
monitor_inn: "MISOPROSTOL"
predicted_indications: ["amenorrhea (disease)", "atypical coarctation of aorta"]
---

# Misoprostol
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

## Misoprostol: De Indicación Original No Especificada a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Misoprostol es un análogo de la prostaglandina E1 comercializado en Argentina; los datos compilados no incluyen el texto de su indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero no hay **ensayos clínicos** registrados y las **7 publicaciones** recuperadas tratan sobre el manejo de embarazos (aborto médico, aborto retenido), no sobre el tratamiento de la amenorrea en sí.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (las licencias de ANMAT no incluyen texto de indicación) |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0.9964 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para diclofenac sodium and misoprostol (combinación que contiene Misoprostol) (traducción no oficial): «Misoprostol El misoprostol es un análogo sintético de la PGE1 con propiedades antisecretoras gástricas y protectoras de la mucosa. El misoprostol puede aumentar la producción de bicarbonato y de moco, pero se ha demostrado que esto ocurre con dosis de 200 mcg y superiores, que también son antisecretoras.» Texto original en inglés: "Misoprostol Misoprostol is a synthetic PGE1 analog with gastric antisecretory and mucosal protective properties. Misoprostol can increase bicarbonate and mucus production, but it has been shown at doses 200 mcg and above that are also antisecretory." ([DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3), versión del 2026-08-31; consultado el 2026-11-19). Según la información general conocida, misoprostol es un análogo de la prostaglandina E1 que induce contracciones uterinas y maduración cervical, y mecanísticamente podría relacionarse con causas de amenorrea vinculadas al embarazo (aborto retenido, embarazo anembrionario, restos ovulares).

Sin embargo, la relación es indirecta. Las publicaciones recuperadas describen el uso de misoprostol (con frecuencia combinado con mifepristona) para la interrupción médica del embarazo o el manejo del aborto retenido. En ellas la amenorrea aparece como criterio de inclusión (por ejemplo, embarazo de ≤35 días de amenorrea), no como la enfermedad tratada. Ningún estudio muestra que misoprostol restablezca la menstruación o trate la amenorrea primaria o secundaria.

Por lo tanto, el puntaje alto de TxGNN (0.9964) es solo una predicción computacional y no está respaldado por evidencia clínica directa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27678099](https://pubmed.ncbi.nlm.nih.gov/27678099/) | 2017 | ECA | Reproductive Sciences | 744 mujeres con embarazo ultratemprano (amenorrea ≤35 días); evalúa eficacia, seguridad y aceptabilidad de mifepristona en dosis baja con misoprostol autoadministrado para aborto médico |
| [25394644](https://pubmed.ncbi.nlm.nih.gov/25394644/) | 2015 | ECA (dosis-respuesta) | Reproductive Sciences | 2500 mujeres con embarazo ultratemprano; compara dosis decrecientes de mifepristona (150 a 50 mg) seguidas de 200 µg de misoprostol oral; criterio principal: aborto completo sin cirugía |
| [26405260](https://pubmed.ncbi.nlm.nih.gov/26405260/) | 2015 | Cohorte | Human Reproduction | Prevención de embarazo no deseado con mifepristona en dosis baja más misoprostol antes de la menstruación esperada |
| [29974571](https://pubmed.ncbi.nlm.nih.gov/29974571/) | 2018 | Cohorte | J Obstet Gynaecol Res | Seguridad y eficacia de mifepristona en dosis baja con misoprostol autoadministrado para terminación de embarazo temprano |
| [1486304](https://pubmed.ncbi.nlm.nih.gov/1486304/) | 1992 | Revisión | BMJ | Manejo médico del aborto retenido y del embarazo anembrionario |
| [26001691](https://pubmed.ncbi.nlm.nih.gov/26001691/) | 2015 | Revisión | J Obstet Gynaecol Can | Ablación endometrial en el manejo del sangrado uterino anormal; relación indirecta con misoprostol |
| [37113350](https://pubmed.ncbi.nlm.nih.gov/37113350/) | 2023 | Reporte de caso | Cureus | Hígado graso agudo del embarazo; la amenorrea figura como síntoma de presentación, sin relación terapéutica con misoprostol |

<!-- review:begin ar-lt-20261225-misoprostol-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Misoprostol como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT02342002](https://clinicaltrials.gov/study/NCT02342002) | Mifepristone and Misoprostol Versus Misoprostol Alone for Missed Abortion: A Randomized-controlled Trial | Phase 4 | Terminated | 416 | Hospital Nacional Profesor Alejandro Posadas | 2015-01 – 2018-12-31 |
| [NCT02163616](https://clinicaltrials.gov/study/NCT02163616) | Treatment of Postpartum Hemorrhage With Misoprostol: Fever Study | Phase 3 | Completed | 635 | Hospital Dr. A. Llano · Hospital J.R. Vidal | 2015-09 – 2016-06 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-misoprostol-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 18299 | OXAPROST 75 | comp.x 16 | Beta | Vigente |
| 10930 | OXAPROST | comp.x 16 | Beta | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-misoprostol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Misoprostol los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Beta | 2 |
| Marca comercial | OXAPROST 75 | 1 |
| Marca comercial | OXAPROST | 1 |
| Principio activo o asociación | diclofenac sódico+misoprostol | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-misoprostol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (TxGNN/PrimeKG, no texto de prospecto)**: hipertensión, enfermedad hepática o insuficiencia hepática (incluida lesión hepática inducida por fármacos), enfermedad de la vesícula biliar, insuficiencia cardíaca congestiva, enfermedad cardiovascular y cardíaca, infarto de miocardio, trombosis coronaria, accidente cerebrovascular y trastornos cerebrovasculares, infarto cerebral, trastornos de la coagulación, hemoglobinopatías, anemia (incluida la macrocítica), enfermedad inflamatoria intestinal, asma (intrínseco y alérgico), abuso o dependencia de sustancias, úlcera péptica activa y meningitis no infecciosa.
- **Interacciones Farmacológicas** (100 interacciones registradas; principales):
  - **Mayor**: dinoprostona (tópica).
  - **Moderada**: antiácidos con magnesio (óxido, carbonato e hidróxido de magnesio, magaldrato) y quinapril.
  - **Menor**: citrato de sodio, hidróxido de aluminio, carbonato de calcio, bicarbonato de sodio y naproxeno.
  - **Nivel no determinado**: goserelina, ciclosporina, cianocobalamina, calcitriol, ácido fólico, pravastatina, valsartán, ramipril y lorazepam.

No se dispone de advertencias ni contraindicaciones del prospecto de ANMAT; es necesario consultarlo.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos y la literatura recuperada trata sobre la interrupción del embarazo, no sobre el tratamiento de la amenorrea. El puntaje de TxGNN es solo una predicción computacional (nivel L4). Además, el perfil de contraindicaciones y la falta de datos del prospecto impiden avanzar a una evaluación de seguridad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias, contraindicaciones e indicación aprobada).
- Completar los datos del mecanismo de acción desde DrugBank.
- Buscar estudios que evalúen directamente misoprostol en amenorrea primaria o secundaria, y no solo en el contexto de embarazo.
- Definir si la indicación es clínicamente plausible, dado que el uso de un uterotónico en amenorrea requiere descartar embarazo y evaluar riesgos.

**Nota sobre la segunda predicción (coartación atípica de la aorta, puntaje 0.9930):** no hay ensayos ni literatura (nivel L5) y no se identificó un vínculo mecanístico claro. La prostaglandina E1 (alprostadil) se usa para mantener permeable el conducto arterioso, pero misoprostol no se utiliza con ese fin. La coartación es una anomalía estructural que requiere reparación quirúrgica o intervencionista. Se recomienda mantener **Hold**.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

