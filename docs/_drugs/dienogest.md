---
layout: default
title: Dienogest
parent: Solo Predicción del Modelo (L5)
nav_order: 125
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dienogest: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: No disponible en los datos compilados (los textos de indicación de la…"
monitor_inn: "DIENOGEST"
predicted_indications: ["amenorrhea (disease)", "primary ovarian failure", "breast fibrocystic disease", "isolated growth hormone deficiency", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "hypogonadotropic hypogonadism with or without anosmia", "partial trisomy/tetrasomy of the short arm of chromosome 5", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18"]
---

# Dienogest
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

## Dienogest: De Indicación Original No Especificada a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Dienogest es una progestina de cuarta generación comercializada en Argentina en presentaciones de comprimidos; los datos compilados no incluyen el texto de la indicación aprobada. El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero no hay ensayos clínicos y la literatura disponible (7 publicaciones) trata sobre endometriosis y seguridad del fármaco, no sobre el tratamiento de la amenorrea. La amenorrea es un efecto farmacológico esperado de dienogest, por lo que esta predicción debe leerse con cautela.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible en los datos compilados (los textos de indicación de las autorizaciones están vacíos) |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0.9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (3 de 3) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Dienogest es (traducción no oficial): «Desconocido». Texto original en inglés: "Unknown" ([ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, dienogest es una progestina derivada de la 19-nortestosterona, con fuerte actividad progestágena sobre el endometrio y un efecto antigonadotrófico leve. Suprime la ovulación y la proliferación endometrial.

Esa acción explica por qué la amenorrea aparece con frecuencia durante el tratamiento de la endometriosis: es un **efecto esperado del fármaco** (un patrón de sangrado), no una enfermedad que el fármaco trate. La literatura recuperada se centra en endometriosis y en la seguridad de dienogest; ningún estudio lo evalúa como tratamiento de la amenorrea.

Además, tratar una amenorrea hipoestrogénica o secundaria con una progestina que reduce los estrógenos sería mecanísticamente cuestionable. Por ello, el puntaje alto proviene del modelo TxGNN (aprendizaje profundo) y probablemente refleja similitudes que el modelo aprendió entre enfermedades relacionadas, como los trastornos menstruales, y no evidencia biológica ni una utilidad terapéutica real.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39090694](https://pubmed.ncbi.nlm.nih.gov/39090694/) | 2024 | Revisión sistemática / metaanálisis | BMC Pharmacology & Toxicology | Resume los eventos adversos de dienogest y su prevalencia en endometriosis y adenomiosis, donde es opción de primera línea para el dolor pélvico |
| [29161960](https://pubmed.ncbi.nlm.nih.gov/29161960/) | 2018 | Cohorte retrospectiva | Reproductive Sciences | Eficacia, seguridad y recurrencia con uso prolongado (más de 12 meses) de dienogest 2 mg/día en 514 mujeres con endometrioma ovárico |
| [34405378](https://pubmed.ncbi.nlm.nih.gov/34405378/) | 2022 | Revisión | Reviews in Endocrine & Metabolic Disorders | Base endocrina de los tratamientos hormonales de la endometriosis (dependencia de estrógenos y resistencia a la progesterona) |
| [41329046](https://pubmed.ncbi.nlm.nih.gov/41329046/) | 2026 | Estudio clínico/farmacológico | Eur J Contracept Reprod Health Care | Alto índice de inhibición y de transformación con dienogest 2 mg; respalda su uso en endometriosis, donde se busca inducir amenorrea |
| [42438810](https://pubmed.ncbi.nlm.nih.gov/42438810/) | 2026 | Reporte de caso | JCEM Case Reports | Hiperparatiroidismo primario que se manifestó tras iniciar dienogest por menorragia, con posible influencia sobre la homeostasis del calcio |
| [40543564](https://pubmed.ncbi.nlm.nih.gov/40543564/) | 2025 | Revisión | J Pediatr Adolesc Gynecol | Visualización avanzada 3D/RV de anomalías müllerianas para diagnóstico y planificación quirúrgica; relación solo indirecta |
| [34918698](https://pubmed.ncbi.nlm.nih.gov/34918698/) | 2021 | Reporte de caso | Medicine | Tumor de células de la granulosa en una paciente con síndrome de ovario poliquístico; relación solo indirecta |

---

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 43302 | DIENOPIL | comp.x 21 | PharmaDorf | Vigente |
| 47828 | AZUCENA | comp.rec.x 28 | Laboratorios Be | Vigente |
| 45493 | RUBI | comp.rec.x 28 | Gador | Vigente |

La tabla muestra los 3 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

---

<!-- review:begin ar-lf-20261225-dienogest-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Dienogest los datos contienen 3 producto(s): 3 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | PharmaDorf | 1 |
| Laboratorio | Laboratorios Be | 1 |
| Laboratorio | Gador | 1 |
| Marca comercial | DIENOPIL | 1 |
| Marca comercial | AZUCENA | 1 |
| Marca comercial | RUBI | 1 |
| Principio activo o asociación | dienogest+valerato de estradiol | 2 |
| Principio activo o asociación | dienogest+etinilestradiol | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 3 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-dienogest-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 37 interacciones. Entre las listadas, las de nivel **mayor** son con sugammadex, griseofulvina, bexaroteno, brigatinib, dabrafenib y encorafenib. Las de nivel **moderado** incluyen linaclotida, metreleptina, prucaloprida, miltefosina, adalimumab, alefacept, anakinra, asparaginasa, canakinumab, certolizumab pegol, cladribina, emapalumab y enasidenib. El etanol figura con nivel menor.
- **Condiciones asociadas a contraindicación (grafo de conocimiento, no texto del prospecto)**: hipertensión, epilepsia, trastornos de ansiedad y neuróticos, distimia, porfirias, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, hipotiroidismo, lupus eritematoso sistémico, asma, diabetes mellitus y cetoacidosis diabética, hipertrigliceridemia, hipercalcemia y nefrocalcinosis, carcinoma de mama femenino y tromboflebitis.
- Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La amenorrea es un efecto esperado de dienogest y no una enfermedad que trate. No hay ensayos clínicos ni estudios que lo evalúen para esta indicación, y el mecanismo es cuestionable en la amenorrea hipoestrogénica. El puntaje del modelo no equivale a respaldo clínico.

**Para avanzar se necesita:**
- Obtener el prospecto de ANMAT para conocer la indicación aprobada y las advertencias y contraindicaciones oficiales
- Completar los datos del mecanismo de acción
- Definir si la amenorrea es un objetivo terapéutico o solo un efecto buscado dentro de la indicación en endometriosis
- Evaluar otras predicciones del modelo con mejor respaldo: fibroquística de mama (un estudio piloto indirecto sobre efectos de dienogest en la mama) podría plantearse como pregunta de investigación; las demás predicciones (L5) carecen de evidencia y de mecanismo plausible

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; versión anterior conservada en el registro) | [ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 3 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

