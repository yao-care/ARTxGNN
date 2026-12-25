---
layout: default
title: Procaína
parent: Solo Predicción del Modelo (L5)
nav_order: 333
evidence_level: L5
indication_count: 10
drugbank_id: DB00721
monitor_inn: "Procaine"
predicted_indications: ["methemoglobinemia", "methemoglobinemia, alpha type", "Tourette syndrome", "anaphylaxis", "methemoglobin reductase deficiency", "hyperthyroidism", "fibromyalgia", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis"]
last_modified_at: 2026-12-22
description: "Procaína: nueva indicación predicha, metahemoglobinemia (methemoglobinemia) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Procaína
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

## Procaína: metahemoglobinemia (methemoglobinemia)
{: .text-alpha }

## Resumen en Una Frase

Procaína es un anestésico local; en los datos locales de ANMAT solo figura en una autorización de un producto combinado, sin texto de indicación registrado.
El modelo TxGNN predice una asociación con **metahemoglobinemia (methemoglobinemia)**, pero la literatura disponible describe a la procaína como **causante** de esta condición, no como tratamiento.
Hay **0 ensayos clínicos** y **5 publicaciones** (reportes de caso, una revisión, una cohorte y un estudio sobre paso placentario), por lo que la señal debe interpretarse como un posible evento adverso y no como una oportunidad de reposicionamiento.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | metahemoglobinemia (methemoglobinemia) |
| Puntaje de Predicción TxGNN | 0.9950 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Procaína es (traducción no oficial): «Bloqueador de la subunidad alfa del canal de sodio». Texto original en inglés: "Sodium channel alpha subunit blocker" ([ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841), CC BY-SA 3.0; consultado el 2026-12-22). Por conocimiento general, la procaína es un anestésico local del grupo de los ésteres que bloquea canales de sodio dependientes de voltaje e interrumpe la conducción nociceptiva.

La literatura recuperada apunta en sentido contrario al de un uso terapéutico: los reportes describen metahemoglobinemia **posterior** a la administración de procaína (incluida la vía intravenosa) y de otros anestésicos locales como la lidocaína. La oxidación de la hemoglobina por metabolitos de aminas aromáticas, como los derivados del ácido para-aminobenzoico, explicaría ese efecto. El puntaje alto del modelo probablemente refleje una asociación fármaco-enfermedad y no una relación terapéutica.

Por lo tanto, no hay un vínculo mecanístico plausible que justifique evaluar la procaína como tratamiento de la metahemoglobinemia. La señal es de seguridad, no de reposicionamiento.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [5529388](https://pubmed.ncbi.nlm.nih.gov/5529388/) | 1970 | Reporte de caso | Acta physiologica latino americana | Metahemoglobinemia asociada a procaína intravenosa |
| [14246695](https://pubmed.ncbi.nlm.nih.gov/14246695/) | 1965 | Reporte de caso | Lancet | Metahemoglobinemia posterior a lignocaína (anestésico local relacionado) |
| [3691245](https://pubmed.ncbi.nlm.nih.gov/3691245/) | 1987 | Cohorte | Zhonghua wai ke za zhi | Efecto de la anestesia intravenosa con procaína sobre los niveles de metahemoglobina |
| [6705717](https://pubmed.ncbi.nlm.nih.gov/6705717/) | 1984 | Revisión | Drugs | Uso racional de anestésicos locales; revisión general, sin evidencia terapéutica para esta enfermedad |
| [5644303](https://pubmed.ncbi.nlm.nih.gov/5644303/) | 1968 | Otro | American Journal of Obstetrics and Gynecology | Paso placentario de procaína y ácido para-aminobenzoico |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 980 | LONGEVITAL | 5000 mcg comp.x 30 | Bagó | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Esta autorización corresponde a un producto combinado y no describe la situación regulatoria de la procaína como principio activo único.

<!-- review:begin ar-lf-20261225-procaína-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Procaína los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Bagó | 1 |
| Marca comercial | LONGEVITAL | 1 |
| Principio activo o asociación | prasterona+procaína+asoc. | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-procaína-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

La literatura recuperada sí señala riesgos relevantes para esta predicción: la procaína se asocia con la **inducción** de metahemoglobinemia, y las personas con deficiencia de metahemoglobina reductasa serían especialmente vulnerables a fármacos oxidantes. No se encontraron interacciones farmacológicas en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay estudios que evalúen la procaína como tratamiento de la metahemoglobinemia; la evidencia la presenta como causa de esta condición. Al no existir ningún estudio que aborde un beneficio terapéutico, el nivel de evidencia es L5 y no se justifica avanzar como reposicionamiento.

**Para avanzar se necesita:**
- Descartar formalmente la predicción como señal de seguridad (evento adverso) y no como indicación
- Obtener y revisar el prospecto de ANMAT (advertencias y contraindicaciones)
- Obtener datos del mecanismo de acción desde fuentes farmacológicas
- Si se desea explorar otras direcciones, evaluar por separado candidatos con mecanismo plausible, con diseño de ensayos controlados modernos

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

