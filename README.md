# Solución Propuesta Prueba técnica DSMLAI_Exam_TCS_JRAG26 1

Por: Alejandro Morales

## Introducción

Importante resaltar que no se usó exactamente la misma estructura sugerida en el documento. Tenía un proyecto Poetry en el que venía trabajando recientemente y me pareció mas simple reusarlo. Este proyecto tiene un histórico en git, donde puede ver la evolución de la solución.

`git log`

## Estructura del proyecto

```
Alejandro_Morales_1096035447/
├── pyproject.toml
├── README.md                   # este documento
├── DB_Exam/                    # conjuntos de datos en formato excel
├── notebooks/                  
│   ├── eda.ipynb               # eda básico de los conjuntos de datos
│   ├── seccion_1.ipynb         # solución sección 1
│   └── seccion_2.ipynb         # solución sección 2
└── src/                        # aquí va la solución de la sección 3
    ├── llm_aux_prompts.py
    └── main.py
```

## Instalación

Versión de Poetry usada: `Poetry (version 2.3.2)`

`poetry env activate`
`poetry install`
