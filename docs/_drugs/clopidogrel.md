---
layout: default
title: Clopidogrel
parent: Solo Predicción del Modelo (L5)
nav_order: 117
evidence_level: L5
indication_count: 7
monitor_inn: "CLOPIDOGREL"
predicted_indications: ["migraine with brainstem aura", "migraine disorder", "osteoarthritis", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis", "rheumatoid arthritis"]
last_modified_at: 2026-11-24
description: "Clopidogrel: nueva indicación predicha, migraña con aura de tronco encefálico (migraine with brainstem aura) (nivel de evidencia L5). En Argentina, productos en el listado de PAMI: al menos 20"
---

# Clopidogrel
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Clopidogrel: antiagregante plaquetario inhibidor del receptor P2Y12 → migraña con aura de tronco encefálico (migraine with brainstem aura)
{: .text-alpha }

## Resumen en Una Frase

Clopidogrel es un antiagregante plaquetario que actúa bloqueando el receptor P2Y12 de las plaquetas.
El modelo TxGNN predice que podría ser efectivo para **migraña con aura de tronco encefálico (migraine with brainstem aura)**, pero ningún estudio aborda esta enfermedad de forma específica: solo hay **15 publicaciones** sobre migraña con aura en general (principalmente en pacientes con foramen oval permeable) y **ningún ensayo clínico** registrado para esta predicción.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | migraña con aura de tronco encefálico (migraine with brainstem aura) |
| Puntaje de Predicción TxGNN | 0.9944 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (al menos 20) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de productos en el listado PAMI | al menos 20 |
| Decisión Recomendada | Hold |

## Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Clopidogrel (traducción no oficial): «El clopidogrel es un inhibidor de la activación y la agregación plaquetarias mediante la unión irreversible de su metabolito activo a la clase P2Y 12 de receptores de ADP de las plaquetas.» Texto original en inglés: "Clopidogrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227), versión del 2025-05-30; consultado el 2026-11-19). Según la información conocida, clopidogrel inhibe el receptor plaquetario P2Y12, reduciendo la activación y la agregación de las plaquetas.

La hipótesis para la migraña con aura es que, en personas con un cortocircuito derecha-izquierda (por ejemplo, foramen oval permeable), la activación plaquetaria y la microembolia paradójica podrían desencadenar el aura. Bloquear la activación plaquetaria podría, en teoría, reducir esos episodios.

Esta lógica proviene de estudios sobre migraña con aura en general. No se encontraron estudios específicos sobre el aura de tronco encefálico, por lo que la evidencia es una extrapolación desde una población más amplia. Por esa razón, el nivel de evidencia se limita a L5, aunque existan estudios de la migraña con aura en general.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta predicción.

## Evidencia de Literatura

Las publicaciones siguientes estudian la migraña con aura en general, no el aura de tronco encefálico específicamente.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24836213](https://pubmed.ncbi.nlm.nih.gov/24836213/) | 2014 | ECA piloto | Cephalalgia | Ensayo piloto aleatorizado de clopidogrel como profilaxis de la migraña |
| [39989443](https://pubmed.ncbi.nlm.nih.gov/39989443/) | 2025 | Revisión sistemática | Headache | Evalúa el papel de los antitrombóticos en la prevención de la migraña |
| [26908949](https://pubmed.ncbi.nlm.nih.gov/26908949/) | 2016 | ECA (cierre de FOP, no fármaco) | European Heart Journal | Ensayo PRIMA: cierre percutáneo del foramen oval en migraña con aura refractaria |
| [32848048](https://pubmed.ncbi.nlm.nih.gov/32848048/) | 2020 | Cohorte | J Investig Med | Clopidogrel 75 mg/día añadido a la profilaxis en migraña refractaria con foramen oval permeable |
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | Revisión retrospectiva | Neurology | Uso fuera de indicación de tienopiridinas en migraña con foramen oval permeable |
| [30478067](https://pubmed.ncbi.nlm.nih.gov/30478067/) | 2018 | Estudio piloto abierto (ticagrelor) | Neurology | Ticagrelor, otro inhibidor de P2Y12, en migraña refractaria con foramen oval permeable |
| [16103551](https://pubmed.ncbi.nlm.nih.gov/16103551/) | 2005 | Cohorte | Heart | Clopidogrel reduce la migraña con aura tras el cierre de foramen oval y comunicación interauricular |
| [24770421](https://pubmed.ncbi.nlm.nih.gov/24770421/) | 2014 | Revisión retrospectiva | Cephalalgia | Clopidogrel como tratamiento primario en migrañosos con cortocircuito derecha-izquierda |
| [15966922](https://pubmed.ncbi.nlm.nih.gov/15966922/) | 2005 | Serie de casos | J Interv Cardiol | Migraña intensa tras cierre de comunicación interauricular, con alivio rápido tras 300 mg de clopidogrel |
| [22992406](https://pubmed.ncbi.nlm.nih.gov/22992406/) | 2012 | Reporte de caso | Cephalalgia | Migraña de novo tras cierre de comunicación interauricular; eficacia de ticlopidina |

## Información de Mercado en Argentina

Clopidogrel figura como comercializado en Argentina, con al menos 20 autorizaciones vigentes (la lista puede ser parcial). Los registros locales no incluyen texto de indicación aprobada.

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 47456 | CLOPILEP | 75 mg comp.rec.x 30 | Lepetit | Vigente |
| 22962 | PLAVIX | 75 mg comp.rec.x 28 | Sanofi-Aventis | Vigente |
| 47399 | NADENEL | 75 mg comp.rec.x 30 | Géminis Farmac. | Vigente |
| 49142 | TROKEN 75 | 75 mg comp.x 15 | Bagó | Vigente |
| 46131 | CLODREL | 75 mg comp.rec.x 30 | Baliarda | Vigente |

La tabla muestra 5 de los 20 productos recopilados de este medicamento en los datos (listado de medicamentos para entidades de PAMI); los datos solo incluyen una parte de los productos y la lista puede estar incompleta; el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (100 interacciones registradas; se listan las principales de gravedad mayor): omeprazol, esomeprazol, rabeprazol, pioglitazona, loperamida y repaglinida. También se registran interacciones moderadas, por ejemplo con ácido acetilsalicílico, morfina, bupropión, cimetidina y claritromicina.
- Los datos compilados no incluyen advertencias ni contraindicaciones del prospecto local; consultar el prospecto para esa información. Por ser un antiagregante, el riesgo de sangrado debe valorarse frente al posible beneficio, en especial en pacientes con antecedentes de hemorragia, úlcera péptica activa o alteraciones de la coagulación.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún estudio aborda directamente la migraña con aura de tronco encefálico; la evidencia disponible proviene de migraña con aura en general y de poblaciones con foramen oval permeable, con diseños heterogéneos. Con ese alcance, la predicción permanece como pregunta de investigación.

**Para avanzar se necesita:**
- Estudios que evalúen específicamente el aura de tronco encefálico, o análisis de subgrupos de los ensayos de migraña con aura.
- Resultados definitivos de los ensayos grandes en curso o recientes en migraña con foramen oval permeable.
- Datos de advertencias y contraindicaciones del prospecto local.
- Valoración del balance entre beneficio y riesgo de sangrado.
- Datos detallados del mecanismo de acción.

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

