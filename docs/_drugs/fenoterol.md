---
layout: default
title: Fenoterol
parent: Solo Predicción del Modelo (L5)
nav_order: 142
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Fenoterol: nueva indicación predicha, Atrofia multisistémica (nivel de evidencia L5). Indicación original: No consta en los datos compilados (las autorizaciones de ANMAT no inc…"
monitor_inn: "FENOTEROL"
predicted_indications: ["multiple system atrophy", "postural orthostatic tachycardia syndrome", "variably protease-sensitive prionopathy", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "sinoatrial block", "sinoatrial node disease"]
---

# Fenoterol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Fenoterol: De Broncodilatador a Atrofia Multisistémica
{: .text-alpha }

## Resumen en Una Frase

Fenoterol es un agonista selectivo de los receptores beta-2 adrenérgicos, conocido como broncodilatador y también mencionado para frenar el trabajo de parto prematuro, y comercializado en Argentina como Berotec y Berodual.
El modelo TxGNN predice que podría ser efectivo para **atrofia multisistémica**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos compilados (las autorizaciones de ANMAT no incluyen texto de indicación aprobada) |
| Nueva Indicación Predicha | Atrofia multisistémica |
| Puntaje de Predicción TxGNN | 0.9970 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (4 de 4) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Fenoterol es (traducción no oficial): «Agonista de los receptores adrenérgicos beta-2». Texto original en inglés: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL32800 (fenoterol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL32800), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, fenoterol es un agonista de receptores beta-adrenérgicos (con actividad sobre ADRB1, ADRB2 y ADRB3, siendo su efecto principal sobre beta-2), utilizado como broncodilatador y para suprimir el trabajo de parto prematuro.

La relación con la atrofia multisistémica (AMS) es **especulativa**. La AMS cursa con falla autonómica e hipotensión ortostática neurogénica. La vasodilatación mediada por beta-2 y la taquicardia podrían alterar la hemodinamia, pero cabría esperar que la vasodilatación empeore la hipotensión ortostática. No se identifica un mecanismo modificador de la enfermedad.

El puntaje alto de TxGNN es solo una predicción computacional, sin ensayos ni literatura de respaldo.

### Otras indicaciones predichas (todas L5, sin ensayos ni literatura)

| Posición | Enfermedad | Puntaje TxGNN | Plausibilidad mecanística |
|------|------|------|------|
| 2 | Síndrome de taquicardia postural ortostática | 0.9961 | Cuestionable: la vasodilatación y la taquicardia refleja podrían agravar los síntomas |
| 3 | Prionopatía variablemente sensible a proteasa | 0.9954 | Sin vínculo plausible; probable artefacto del modelo TxGNN (aprendizaje profundo) |
| 4 | Glaucoma de ángulo abierto | 0.9943 | Indirecta pero plausible (modulación adrenérgica de la presión intraocular); la más plausible, con riesgo cardiovascular sistémico |
| 5 | Enfermedad de Raynaud | 0.9941 | Plausible de forma indirecta (vasodilatación); ya existen alternativas establecidas (bloqueadores de canales de calcio) |
| 6 | Glaucoma hereditario primario | 0.9937 | Menos relevante, por su origen frecuentemente del desarrollo |
| 7 | Bloqueo sinoauricular | 0.9935 | Coherente con el efecto cronotrópico positivo, pero con riesgo proarrítmico y sin uso estándar |
| 8 | Enfermedad del nódulo sinusal | 0.9925 | Teórica; preocupan las arritmias y la taquifilaxia |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 1639 | BEROTEC | 0.5% sol.x 20 ml | Boehringer Inge | Vigente |
| 44183 | BEROTEC HFA | aerosol hfa x 10 ml | Boehringer Inge | Vigente |
| 1407 | BERODUAL | sol.x 20 ml | Boehringer Inge | Vigente |
| 44184 | BERODUAL HFA | aerosol hfa x 10 ml | Boehringer Inge | Vigente |

La tabla muestra los 4 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos pertenecen a Boehringer Ingelheim; el estado de cada uno está en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-fenoterol-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Todas las autorizaciones están vigentes y pertenecen a Boehringer Ingelheim.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-fenoterol-1 -->

---

<!-- review:begin ar-lf-20261225-fenoterol-1 -->

## Resumen de Hechos del Listado de PAMI en Argentina

Esta tabla la genera un programa a partir del listado de medicamentos de PAMI que se usa en este informe. Para Fenoterol los datos contienen 4 producto(s): 4 en el listado vigente y 0 que ya no figuran en él. Las cifras de la tabla cuentan solo los productos del listado vigente y los valores de la columna «Valor» se copian del texto original de PAMI, sin traducir. Estos datos son del listado de cobertura de PAMI, no del registro de ANMAT; el estado del registro en ANMAT no está incluido.

| Categoría | Valor (texto original de PAMI) | Productos en el listado vigente |
|------|------|------|
| Laboratorio | Boehringer Inge | 4 |
| Marca comercial | BEROTEC | 1 |
| Marca comercial | BEROTEC HFA | 1 |
| Marca comercial | BERODUAL | 1 |
| Marca comercial | BERODUAL HFA | 1 |
| Principio activo o asociación | fenoterol | 2 |
| Principio activo o asociación | ipratropio,bromuro+fenoterol | 2 |

Fuente: listado de medicamentos para entidades de PAMI según los datos usados en este informe; recuento sobre 4 producto(s) del listado vigente en Argentina. El programa recalcula la tabla cada vez que cambia el listado. Consultado el 2026-12-25

<!-- review:end ar-lf-20261225-fenoterol-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas / farmacología de receptores**: los datos compilados muestran actividad sobre los receptores β1 (ADRB1), β2 (ADRB2) y β3 (ADRB3) adrenérgicos. No se registran interacciones con otros fármacos con nivel de gravedad definido.
- **Riesgos plausibles según el mecanismo** (no provienen del prospecto): taquicardia, hipotensión y riesgo proarrítmico por la exposición sistémica a agonistas beta, aspectos relevantes en las indicaciones cardiovasculares y autonómicas predichas.

Para advertencias y contraindicaciones formales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para atrofia multisistémica se basa solo en el modelo (nivel L5), sin ensayos ni literatura, y el mecanismo conocido (vasodilatación beta-2) podría empeorar la hipotensión ortostática característica de la enfermedad.

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de ANMAT (advertencias, contraindicaciones e indicaciones aprobadas), requisito previo para el análisis de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisión de literatura y ensayos preclínicos que respalden algún vínculo con atrofia multisistémica.
- Evaluar si otras candidatas (por ejemplo, glaucoma de ángulo abierto) tienen un fundamento más sólido antes de priorizar recursos.
- Analizar la compatibilidad de vía de administración (actualmente las formas disponibles son solución y aerosol inhalatorio/nebulizable).

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; versión anterior conservada en el registro) | [ChEMBL CHEMBL32800 (fenoterol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL32800) |
| 2026-12-01 | «todas vigentes» → titular Boehringer Ingelheim; estado en la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-25 | Resumen de hechos del listado de PAMI en Argentina (recuento sobre 4 producto(s) vigente(s)) | Sección con fuentes añadida | [PAMI — Vademécum / medicamentos para entidades](https://www.pami.org.ar/vademecum) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

