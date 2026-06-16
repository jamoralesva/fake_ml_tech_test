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
├── docs/                       # Diagramas del proyecto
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


## Documentación Solución Sección 3

Aunque hay un requisito explicito de clasificación de claims en "un tiempo muy reducido", primero se validara funcionalmente con un modelo que pueda ejecutar local. He trabajado anteriormente con Ollama, por lo tanto es mi primera elección. 

En el siguiente diagrama se describe a alto nivel la estructura de los steps del workflow para la PoC local.

![Arquitectura Workflow](docs/arquitectura_workflow.png)

Se hizo una exploración previa en:
- `notebooks/eda.ipynb`
- `notebooks/seccion3.ipynb`


### Requisitos

- [Instalar Ollama](https://ollama.com/download)
- Descargar llama3.2:3b: `ollama pull llama3.2:3b`

Para la ejecución del wf:
`poetry run python src/main.py`

Es necesario agregar un framework para la ejecución del workflow de forma que permita una fácil depuración, reintentos o ejecución parcial del workflow en caso de fallo de steps.
