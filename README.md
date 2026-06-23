# Breast Ultrasound Image Analysis

Proyecto en desarrollo para el análisis de imágenes de ecografía mamaria utilizando técnicas de procesamiento de imágenes e inteligencia artificial.

El objetivo general es construir un pipeline completo que incluya:

- preprocesamiento de imágenes
- segmentación de lesiones
- extracción de características
- clasificación en imágenes normales, benignas y malignas

## Dataset

Se utiliza el dataset BUSI (Breast Ultrasound Images Dataset), compuesto por imágenes de ecografía mamaria organizadas en tres clases:

- benign
- malignant
- normal

El dataset incluye imágenes originales y máscaras de referencia para la segmentación.

Por cuestiones de tamaño y organización, el dataset original no se incluye en este repositorio. Debe descargarse por separado y ubicarse en la siguiente ruta:

```txt
data/raw/Dataset_BUSI_with_GT/
```

La estructura esperada es:

```txt
data/raw/Dataset_BUSI_with_GT/
├── benign/
├── malignant/
└── normal/
```

Dentro de cada carpeta, las imágenes siguen una estructura similar a:

```txt
benign (1).png
benign (1)_mask.png
benign (2).png
benign (2)_mask.png
```

## Estado actual del proyecto

Primera etapa completada: preprocesamiento de imágenes.

En esta etapa se implementó y validó un pipeline inicial para preparar las imágenes antes de avanzar hacia la segmentación y clasificación.

El preprocesamiento aplicado a las imágenes incluye:

- carga de imagen y máscara correspondiente
- redimensionamiento a 256x256 píxeles
- reducción de ruido mediante filtro de mediana 3x3
- mejora de contraste local con CLAHE suave
- normalización de intensidades entre 0 y 1

El preprocesamiento aplicado a las máscaras incluye:

- redimensionamiento a 256x256 píxeles
- interpolación por vecino más cercano
- binarización de la máscara

## Validación inicial

El pipeline fue probado sobre las tres clases del dataset:

```txt
benign: 437 imágenes
malignant: 210 imágenes
normal: 133 imágenes
total: 780 imágenes
```

La validación del preprocesamiento se completó sobre las 780 imágenes del dataset, sin errores de carga ni procesamiento.

## Estructura del proyecto

```txt
breast-ultrasound-analysis/
├── data/
│   └── raw/
│       └── Dataset_BUSI_with_GT/
│
├── notebooks/
│   └── 01_preprocessing.ipynb
│
├── src/
│   └── preprocessing.py
│
├── README.md
├── .gitignore
└── requirements.txt
```

## Archivos principales

### notebooks/01_preprocessing.ipynb

Notebook donde se desarrolla y documenta la primera etapa del proyecto.

Incluye:

- verificación de la estructura del dataset
- carga de imágenes y máscaras
- visualización de ejemplos
- análisis básico de intensidades
- aplicación paso a paso del preprocesamiento
- prueba del pipeline con distintas clases
- validación del procesamiento sobre todo el dataset

### src/preprocessing.py

Archivo con funciones reutilizables para:

- ordenar imágenes por número
- cargar imagen y máscara
- preprocesar imágenes
- preprocesar máscaras
- visualizar resultados del preprocesamiento

## Pipeline actual

```txt
Imagen original
↓
Redimensionamiento 256x256
↓
Filtro de mediana 3x3
↓
CLAHE suave
↓
Normalización 0-1
↓
Imagen preprocesada
```

Para las máscaras:

```txt
Máscara original
↓
Redimensionamiento 256x256 con vecino más cercano
↓
Binarización
↓
Máscara preprocesada
```

## Próximos pasos

Las próximas etapas del proyecto serán:

- implementar segmentación automática de lesiones
- generar máscaras predichas
- comparar las máscaras generadas con las máscaras reales del dataset
- calcular métricas de segmentación, como Dice e IoU
- extraer características de las regiones segmentadas
- entrenar modelos de clasificación
- evaluar el desempeño del sistema completo

## Tecnologías utilizadas

- Python
- OpenCV
- NumPy
- Matplotlib
- Jupyter Notebook

## Nota

Este proyecto tiene fines educativos y experimentales. No está destinado a uso clínico ni diagnóstico médico.