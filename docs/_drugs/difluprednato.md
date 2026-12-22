---
layout: default
title: Difluprednato
parent: Solo Predicción del Modelo (L5)
nav_order: 142
evidence_level: L5
indication_count: 10
drugbank_id: DB06781
monitor_inn: "Difluprednate"
predicted_indications: ["familial adrenal hypoplasia with absent pituitary luteinizing hormone", "seborrheic keratosis", "PAGOD syndrome", "vulvar inverted follicular keratosis", "adrenocortical insufficiency", "seborrheic dermatitis", "46,XY disorder of sex development", "necrobiosis lipoidica", "nephrotic syndrome", "iris disease"]
last_modified_at: 2026-12-22
description: "Difluprednato: nueva indicación predicha, Hipoplasia suprarrenal familiar con ausencia de hormona luteinizante hipofisaria (familial adrenal hypoplasia with absent pituitary luteinizing hormone) (nivel de evidencia L5)."
---

# Difluprednato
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

## Difluprednato: Hipoplasia suprarrenal familiar con ausencia de hormona luteinizante hipofisaria (familial adrenal hypoplasia with absent pituitary luteinizing hormone)
{: .text-alpha }

## Resumen en Una Frase

Difluprednato es un corticosteroide tópico sintético potente, comercializado en Argentina como emulsión oftálmica.
El modelo TxGNN predice que podría ser efectivo para **hipoplasia suprarrenal familiar con ausencia de hormona luteinizante hipofisaria (familial adrenal hypoplasia with absent pituitary luteinizing hormone)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; es solo una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipoplasia suprarrenal familiar con ausencia de hormona luteinizante hipofisaria (familial adrenal hypoplasia with absent pituitary luteinizing hormone) |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Argentina | Incluido en el listado de medicamentos de PAMI (1 de 1) – el estado del registro en ANMAT no está incluido en estos datos |
| Número de Autorización | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Difluprednato (traducción no oficial): «Los corticosteroides inhiben la respuesta inflamatoria a diversos agentes desencadenantes y pueden retrasar o ralentizar la cicatrización. Inhiben el edema, el depósito de fibrina, la dilatación capilar, la migración de leucocitos, la proliferación capilar, la proliferación de fibroblastos, el depósito de colágeno y la formación de cicatrices asociados con la inflamación. […] El difluprednato es estructuralmente similar a otros corticosteroides.» Texto original en inglés: "Corticosteroids inhibit the inflammatory response to a variety of inciting agents and may delay or slow healing. They inhibit edema, fibrin deposition, capillary dilation, leukocyte migration, capillary proliferation, fibroblast proliferation, deposition of collagen, and scar formation associated with inflammation. […] Difluprednate is structurally similar to other corticosteroids." ([DailyMed: Durezol (difluprednate) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea520a27-f569-4b31-8bad-a25ad54b2caa), versión del 2026-08-18; consultado el 2026-12-21). Según la información conocida, el difluprednato es un glucocorticoide sintético tópico de alta potencia, por lo que su acción se vincula con la señalización del receptor de glucocorticoides y con el eje suprarrenal.

Sin embargo, esta predicción es poco plausible desde el punto de vista clínico. La hipoplasia suprarrenal familiar es un trastorno congénito cuyo tratamiento es la reposición hormonal, y un corticosteroide tópico de uso oftálmico o dermatológico no corregiría el defecto de fondo. Además, el uso sistémico podría suprimir el eje hipotálamo-hipófiso-suprarrenal.

No existen ensayos ni literatura que respalden esta relación; la señal parece reflejar únicamente la cercanía en la red del modelo con otros términos relacionados con glucocorticoides y el eje suprarrenal.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Argentina

<!-- licenses:begin -->

| Número de Autorización | Nombre del Producto | Presentación | Laboratorio | Estado |
|------|------|------|------|------|
| 50022 | TOLF | emuls.oft.x 5 ml | Poen | Vigente |

La tabla muestra el único producto de este medicamento en los datos (listado de medicamentos para entidades de PAMI); el estado del registro en ANMAT no está incluido en estos datos.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura, el mecanismo es poco plausible para un trastorno congénito que requiere reposición hormonal, y la vía de administración tópica oftálmica no es adecuada para este fin.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Información de seguridad del prospecto de ANMAT (advertencias y contraindicaciones)
- Evidencia directa (estudios preclínicos o clínicos) sobre esta enfermedad que justifique reconsiderar la predicción
- Evaluación de compatibilidad de vía de administración

<!-- review:begin log -->

## Registro de verificación

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de verificación | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Durezol (difluprednate) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea520a27-f569-4b31-8bad-a25ad54b2caa) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

