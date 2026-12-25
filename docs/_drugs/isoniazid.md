---
layout: default
title: Isoniazid
parent: Solo Predicción del Modelo (L5)
nav_order: 168
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Isoniazid: nueva indicación predicha, Conjuntivitis (nivel de evidencia L5). Indicación original: Tuberculosis pulmonar (según la base de conocimiento de TxGNN"
monitor_inn: "isoniazid"
predicted_indications: ["conjunctivitis"]
---

# Isoniazid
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

## Isoniazida: De Tuberculosis Pulmonar a Conjuntivitis
{: .text-alpha }

## Resumen en Una Frase

Isoniazida es un antibiótico antituberculoso, utilizado originalmente para el tratamiento de la tuberculosis pulmonar.
El modelo TxGNN predice que podría ser efectivo para **conjuntivitis**, pero no existen ensayos clínicos registrados y las **11 publicaciones** encontradas son en su mayoría reportes de casos, revisiones y estudios antiguos, sin evidencia terapéutica sólida.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Tuberculosis pulmonar (según la base de conocimiento de TxGNN; los textos de indicación de las autorizaciones locales están vacíos) |
| Nueva Indicación Predicha | Conjuntivitis |
| Puntaje de Predicción TxGNN | 0.9936 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen información detallada sobre el mecanismo de acción. Según la información conocida, la isoniazida inhibe la síntesis de ácidos micólicos en las micobacterias (vía InhA), y su eficacia en la tuberculosis pulmonar está comprobada.

No se establece un vínculo mecanístico directo con la conjuntivitis en general. La relación solo es plausible en conjuntivitis de origen micobacteriano, como la queratoconjuntivitis flictenular, que es una reacción de hipersensibilidad inmunomediada frente a antígenos tuberculosos. En esos casos, tratar la infección tuberculosa subyacente podría resolver el cuadro ocular.

El puntaje alto de TxGNN (0.9936) es una predicción del modelo y no está respaldado por datos de ensayos clínicos. Varios artículos recuperados describen efectos adversos oculares de fármacos sistémicos o artritis reactiva asociada a BCG, lo que no constituye evidencia terapéutica para la conjuntivitis.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [14253168](https://pubmed.ncbi.nlm.nih.gov/14253168/) | 1965 | Cohorte | Am Rev Respir Dis | Profilaxis con isoniazida en queratoconjuntivitis flictenular entre esquimales del suroeste de Alaska (sin resumen disponible) |
| [33607832](https://pubmed.ncbi.nlm.nih.gov/33607832/) | 2021 | Reporte de caso | Medicine | Queratoconjuntivitis flictenular asociada a tuberculosis sinonasal primaria en un paciente pediátrico, con revisión de la literatura |
| [14089390](https://pubmed.ncbi.nlm.nih.gov/14089390/) | 1964 | Reporte de caso | Arch Ophthalmol | Tuberculosis primaria de la conjuntiva |
| [10641112](https://pubmed.ncbi.nlm.nih.gov/10641112/) | 1999 | Serie de casos | Oftalmologia (Bucarest) | 28 casos de queratoconjuntivitis tuberculosa, 13 de ellos en niños con tuberculosis primaria y prueba cutánea de tuberculina positiva |
| [5103251](https://pubmed.ncbi.nlm.nih.gov/5103251/) | 1971 | No clasificado | Annales d'oculistique | Uso de isoniazida en el tratamiento local de la tuberculosis ocular (sin resumen disponible) |
| [1363080](https://pubmed.ncbi.nlm.nih.gov/1363080/) | 1992 | Revisión | Optom Clin | Efectos adversos oculares de fármacos sistémicos; la conjuntivitis aparece como efecto adverso, no como indicación |
| [10084173](https://pubmed.ncbi.nlm.nih.gov/10084173/) | 1999 | Reporte de caso/Revisión | Rev Rhum (Engl Ed) | Poliartritis tras inmunoterapia intravesical con BCG; revisión de 26 casos |
| [10084171](https://pubmed.ncbi.nlm.nih.gov/10084171/) | 1999 | Reporte de caso | Rev Rhum (Engl Ed) | Artropatía refractaria tras BCG intravesical; utilidad de la isoniazida para la artritis, no para la conjuntivitis |
| [12226788](https://pubmed.ncbi.nlm.nih.gov/12226788/) | 2002 | Reporte de caso | Dtsch Med Wochenschr | Artritis reactiva crónica asociada a BCG, con conjuntivitis como manifestación acompañante |
| [8136810](https://pubmed.ncbi.nlm.nih.gov/8136810/) | 1993 | Serie de casos | Rev Rhum (Ed Fr) | Poliartritis en 4 pacientes tratados con BCG intravesical por carcinoma de vejiga |

Nota: se omitieron dos publicaciones de relevancia muy baja (necrólisis epidérmica tóxica, 1964; síndrome de Munchausen por poder, 1993). Ninguna es un ensayo controlado aleatorizado.

<!-- review:begin ar-lt-20261225-isoniazid-1 -->

## Ensayos Clínicos Registrados en Argentina

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Isoniazid como intervención y que tienen al menos un centro de investigación en Argentina. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Argentina. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Argentina | Periodo |
|------|------|------|------|------|------|------|
| [NCT07595042](https://clinicaltrials.gov/study/NCT07595042) | A Trial of Stratified Patient-Centered Treatment Regimens for Active TB (SPECTRA-TB) | Phase 2 | Not Yet Recruiting | 900 | Fundacion Huesped CRS (Site # 31957) | 2027-06-30 – 2030-10-23 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Argentina AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end ar-lt-20261225-isoniazid-1 -->

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 5080 | NICOTIBINA | 300 mg comp.x 30 | Sanofi-Aventis | Vigente |
| 5099 | RIFINAH | caps.x 30 | Sanofi-Aventis | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-isoniazid-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Isoniazid los datos contienen 2 producto(s): 2 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Sanofi-Aventis | 2 |
| Marca comercial | NICOTIBINA | 1 |
| Marca comercial | RIFINAH | 1 |
| Principio activo o asociación | isoniacida | 1 |
| Principio activo o asociación | rifampicina+isoniacida | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 2 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-isoniazid-1 -->

## Consideraciones de Seguridad

- **Enfermedades asociadas a contraindicación según la base de conocimiento (no proviene del prospecto)**: insuficiencia hepática (incluida la aguda), hepatitis y enfermedad hepática, porfiria (incluidas la hereditaria y otros trastornos del metabolismo de porfirinas), enfermedad de la vesícula biliar, diabetes mellitus, cetoacidosis diabética, gota, enfermedad del sistema nervioso periférico y neuropatía periférica, abuso/dependencia de sustancias y acetilación lenta.
- **Interacciones Farmacológicas**: se identificaron 242 interacciones en total. Entre las listadas, la mayoría son de nivel moderado, por ejemplo con antidiabéticos (acarbosa, albiglutida, alogliptina, metformina, pioglitazona, canagliflozina, clorpropamida, dapagliflozina), metronidazol, budesonida, alosetrón, picosulfato y análogos de vitamina D (colecalciferol, calcifediol, calcitriol). Con corticoides (hidrocortisona, triamcinolona, dexametasona, betametasona) las interacciones son de nivel menor.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos y la literatura consiste en reportes de casos antiguos, sin evidencia terapéutica directa para conjuntivitis. El puntaje de TxGNN no se sustenta en un mecanismo plausible fuera de la conjuntivitis de origen tuberculoso.

**Para avanzar se necesita:**
- Delimitar la indicación a conjuntivitis/queratoconjuntivitis de etiología micobacteriana, en lugar de conjuntivitis en general
- Datos del mecanismo de acción y análisis de compatibilidad de vía de administración (las presentaciones locales son orales; no hay formulación oftálmica)
- Obtener y revisar el prospecto de ANMAT (advertencias y contraindicaciones oficiales)
- Evidencia clínica prospectiva (ensayos o estudios observacionales) que respalde el uso en esta indicación

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 2 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |
| 2026-12-25 | Ensayos registrados en Argentina: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuentes añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

