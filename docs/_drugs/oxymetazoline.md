---
layout: default
title: Oxymetazoline
parent: Solo Predicción del Modelo (L5)
nav_order: 208
evidence_level: L5
indication_count: 2
monitor_inn: "oxymetazoline"
predicted_indications: ["nasal cavity disease", "headache disorder"]
last_modified_at: 2026-11-24
description: "Oxymetazoline: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: 1 (en el listado vigente: 1)"
---

# Oxymetazoline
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

## Oximetazolina: agonista adrenérgico alfa tópico → Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

Oximetazolina es un descongestivo tópico que actúa sobre receptores adrenérgicos; en los datos del listado de medicamentos de PAMI su producto es OXILER D.
El modelo TxGNN predice que podría ser útil para **Enfermedad de la cavidad nasal (nasal cavity disease)**,
pero hasta ahora no hay ensayos clínicos registrados y la literatura disponible no estudia directamente esta enfermedad con oximetazolina, por lo que la evidencia es solo de predicción del modelo.

<!-- review:begin ar-lic-20261201s-oxymetazoline-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Oximetazolina es un descongestivo tópico que actúa sobre receptores adrenérgicos y se comercializa en Argentina en forma de spray nasal.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-oxymetazoline-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0,9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Oxymetazoline (traducción no oficial): «La oximetazolina es un agonista de los adrenorreceptores alfa 1A. La oximetazolina actúa como vasoconstrictor.» Texto original en inglés: "Oxymetazoline is an alpha 1A adrenoceptor agonist. Oxymetazoline acts as a vasoconstrictor." ([DailyMed: Rhofade (oxymetazoline hydrochloride) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34298db6-647d-480d-88a8-dc53258a5164), versión del 2026-07-13; consultado el 2026-11-19). Según la farmacología general, la oximetazolina es un agonista adrenérgico tópico (alfa-1 y alfa-2 parcial) que provoca vasoconstricción de los vasos de la mucosa nasal. Esto reduce la hinchazón y la congestión y mejora la permeabilidad nasal. Los datos de farmacología compilados muestran además afinidad por receptores adrenérgicos alfa-1 (A, B, D) y alfa-2 (A, B, C), y por receptores serotoninérgicos 5-HT1B, 5-HT1D y 5-HT2C.

Este mecanismo es plausible para afecciones de la cavidad nasal con congestión vascular o edema, como la rinitis aguda o la sinusitis. Sin embargo, el puntaje muy alto (0,9996) probablemente refleja la cercanía con usos ya conocidos del fármaco más que una señal novedosa.

Los artículos encontrados son indirectos: describen función olfatoria en rinitis aguda, un modelo de sinusitis en conejo, un caso de rinoscleroma y otros contextos nasales donde la oximetazolina es incidental o una herramienta de medición. Ninguno evalúa directamente la oximetazolina como tratamiento de una enfermedad de la cavidad nasal, por lo que el nivel de evidencia es L5.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9929658](https://pubmed.ncbi.nlm.nih.gov/9929658/) | 1998 | Estudio clínico | Annals of the New York Academy of Sciences | Efecto del resfriado común sobre la función olfatoria en 36 sujetos, con potenciales evocados y rinometría acústica |
| [8615587](https://pubmed.ncbi.nlm.nih.gov/8615587/) | 1996 | Preclínico (animal) | Annals of Otology, Rhinology, and Laryngology | Gotas nasales de oximetazolina y su efecto sobre la defensa tisular local en sinusitis aguda en conejos |
| [25496205](https://pubmed.ncbi.nlm.nih.gov/25496205/) | 2015 | Observacional | Journal of Plastic Surgery and Hand Surgery | Permeabilidad nasal por rinometría acústica tras reparación de labio y paladar hendidos; la oximetazolina probablemente se usó como herramienta de medición |
| [28490409](https://pubmed.ncbi.nlm.nih.gov/28490409/) | 2017 | Serie de casos / procedimiento | American Journal of Rhinology & Allergy | Tratamiento con coblación de telangiectasias nasales en telangiectasia hemorrágica hereditaria; papel de la oximetazolina probablemente periprocedimiento |
| [38024464](https://pubmed.ncbi.nlm.nih.gov/38024464/) | 2023 | Reporte de caso | Global Pediatric Health | Rinoscleroma en un niño de 9 años; papel de la oximetazolina poco claro |

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 43788 | OXILER D | spray x 10 ml | Cassará | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

<!-- review:begin ar-lf-20261225-oxymetazoline-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Oxymetazoline los datos contienen 1 producto(s): 1 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Cassará | 1 |
| Marca comercial | OXILER D | 1 |
| Principio activo o asociación | oximetazolina | 1 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 1 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-oxymetazoline-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: los datos compilados no muestran interacciones con otros fármacos con nivel de gravedad asignado; solo describen la unión a receptores adrenérgicos alfa-1/alfa-2 y serotoninérgicos (5-HT1B, 5-HT1D, 5-HT2C). Además, la literatura revisada señala que los vasoconstrictores simpaticomiméticos pueden interactuar con los inhibidores de la monoaminooxidasa (IMAO), con riesgo de hipertensión.
- **Condiciones que requieren precaución** (relaciones de contraindicación recogidas en los datos compilados, no texto de prospecto): hipertensión, diabetes mellitus y cetoacidosis diabética, hiperplasia prostática benigna, enfermedad cardíaca y cardiovascular, enfermedad coronaria, aterosclerosis, glaucoma de ángulo cerrado, hipertiroidismo (enfermedad de Graves, tirotoxicosis), infecciones oculares y conjuntivitis, y trastornos de la visión.

Consultar el prospecto para la información de seguridad oficial.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo: no hay ensayos clínicos y ningún estudio citado evalúa directamente la oximetazolina en enfermedad de la cavidad nasal. El puntaje alto probablemente refleja la cercanía con usos ya conocidos del fármaco.

**Para avanzar se necesita:**
- Definir qué condición nasal concreta (por ejemplo, rinitis aguda o sinusitis) se quiere evaluar, ya que "enfermedad de la cavidad nasal" es una categoría amplia
- Estudios clínicos o revisiones que evalúen directamente la oximetazolina en esa condición
- Datos oficiales del mecanismo de acción
- Advertencias y contraindicaciones del prospecto de ANMAT
- Límites de seguridad respecto a IMAO, enfermedad cardiovascular y glaucoma de ángulo cerrado, y sobre la duración del uso

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Rhofade (oxymetazoline hydrochloride) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34298db6-647d-480d-88a8-dc53258a5164) |
| 2026-12-01 | «se comercializa como spray nasal» → OXILER D en los datos de PAMI | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 1 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

