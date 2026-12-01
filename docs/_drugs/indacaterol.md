---
layout: default
title: Indacaterol
parent: Solo Predicción del Modelo (L5)
nav_order: 165
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Indacaterol: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (NSIAD) (nivel de evidencia L5). Indicación original: No consignada en las autorizaciones de ANMAT (fármaco br…"
monitor_inn: "INDACATEROL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
---

# Indacaterol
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

## Indacaterol: De Agonista Beta2 de Acción Ultra-Prolongada a Síndrome Nefrogénico de Antidiuresis Inapropiada
{: .text-alpha }

## Resumen en Una Frase

Indacaterol es un agonista beta2-adrenérgico de acción ultra-prolongada, comercializado en Argentina como Onbrize Breezhaler en cápsulas para inhalación. Las autorizaciones locales no consignan el texto de la indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para el **síndrome nefrogénico de antidiuresis inapropiada (NSIAD)**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección. Se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consignada en las autorizaciones de ANMAT (fármaco broncodilatador inhalado) |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada (NSIAD) |
| Puntaje de Predicción TxGNN | 0.9954 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (2 de 2) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Indacaterol es un agonista beta2-adrenérgico de acción ultra-prolongada. Activa los receptores beta2 del músculo liso de las vías aéreas, aumenta el AMPc y produce broncodilatación sostenida. Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Indacaterol es (traducción no oficial): «Agonista de los receptores adrenérgicos beta-2». Texto original en inglés: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; consultado el 2026-12-01).

El NSIAD está causado por mutaciones activadoras del receptor V2 de vasopresina (AVPR2), que señaliza a través de la vía Gs/AMPc. Mecanísticamente, el agonismo beta2 no suprimiría esta vía y, de hecho, podría sumar señalización de AMPc. **Por lo tanto, no existe una justificación clara de beneficio.** El puntaje alto del modelo no está respaldado por un vínculo biológico identificable.

Hay que interpretar la predicción con cautela. La puntuación procede del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni un efecto terapéutico real.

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
| 45706 | ONBRIZE BREEZHALER | 300 mcg cáps.p/inh.x30 | Novartis | Vigente |
| 45705 | ONBRIZE BREEZHALER | 150 mcg cáps.p/inh.x30 | Novartis | Vigente |

La tabla muestra los 2 productos de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

Los productos de estos datos son de monofármaco y pertenecen a Novartis; el estado de cada uno está en la tabla de esta sección.

<!-- review:begin ar-lic-20261201s-indacaterol-1 -->

> **Corrección de verificación (2026-12-01)**: Texto original: «Ambas autorizaciones están vigentes, son de monofármaco y pertenecen a Novartis.» Se quitaron las cifras y los estados fijos de los productos (verificación 2026-12-01) porque cambian con la actualización semanal del listado de medicamentos de PAMI; las cifras actualizadas y el estado de cada producto están en el resumen rápido y en la tabla de la información de mercado. El estado del registro en ANMAT no está incluido en estos datos. Fuente: [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv).

<!-- review:end ar-lic-20261201s-indacaterol-1 -->

---

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (PrimeKG, no texto de prospecto)**: hipertensión, síndrome de QT largo (incluido el familiar), epilepsia, hiperglucemia, diabetes mellitus, cetoacidosis diabética, déficit de potasio, paro cardíaco súbito, enfermedad de la conducción cardíaca, tirotoxicosis/hipertiroidismo/enfermedad de Graves y enfermedad coronaria.
- **Interacciones farmacológicas** (100 registradas; se resumen las principales):
  - **Moderadas**: antidiabéticos (acarbosa, albiglutida, alogliptina, metformina, pioglitazona, canagliflozina, clorpropamida, dapagliflozina, saxagliptina), epinefrina, isometepteno, famotidina y claritromicina.
  - **Menores**: corticoides (hidrocortisona, triamcinolona, dexametasona, beclometasona, betametasona, budesonida) y aprepitant.
- Además, la cefalea es un efecto adverso conocido de los agonistas beta2.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para NSIAD carece de ensayos, literatura y mecanismo plausible (L5). Además, el agonismo beta2 podría reforzar la señalización de AMPc que impulsa la enfermedad.

**Para avanzar se necesita:**
- Una hipótesis mecanística sólida que explique cómo un agonista beta2 podría beneficiar el NSIAD, o la descartaría.
- Estudios preclínicos (por ejemplo, en modelos celulares con AVPR2 activado).
- El texto de la indicación aprobada y las advertencias y contraindicaciones del prospecto de ANMAT.
- Datos formales del mecanismo de acción.

**Nota complementaria:** entre las otras predicciones del modelo, la de **enfermedad bronquial** (puntaje 0.9918) tiene respaldo clínico amplio, con ensayos de Fase 3 y literatura sobre asma. Sin embargo, corresponde en gran parte a un uso ya conocido de indacaterol. En asma se respalda sobre todo mediante combinaciones con corticoide inhalado, no como monoterapia.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página: afirmaciones contrastadas con los datos oficiales (listado de medicamentos de PAMI). Las correcciones se limitan a datos básicos; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | «ambas vigentes» → monofármaco, Novartis; estado en la tabla | Corregido | [PAMI – Listado de precios de medicamentos para entidades (datos abiertos; CSV gavade_20261105_024225, PVP PAMI al 05/11/2026)](https://datos.pami.org.ar/dataset/b7a2600f-94e0-48ba-8042-0cd4b556423b/resource/59b035cf-09b3-4058-b06b-8e49b99fa698/download/gavade_20261105_024225.csv) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

