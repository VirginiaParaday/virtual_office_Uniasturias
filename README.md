# Python_AI

## Descripción

Este proyecto fue desarrollado como parte del Caso Práctico No. 1 de la asignatura de Inteligencia Artificial de la Especialización en Desarrollo de Software.

El objetivo fue trabajar con un corpus jurídico y aplicar algunas técnicas básicas de Procesamiento de Lenguaje Natural (NLP), como la limpieza de texto, la tokenización, la eliminación de palabras vacías (stopwords) y la lematización. La idea es preparar los textos para que puedan ser utilizados posteriormente en procesos de clasificación y análisis de información jurídica.

---

## ¿Qué hice en esta actividad?

Para desarrollar la actividad, primero construí un corpus jurídico simulado compuesto por 50 fragmentos de texto relacionados con diferentes áreas del derecho, como laboral, familia, penal, civil y constitucional.

Posteriormente implementé un flujo de procesamiento en Python para:

* Limpiar los textos y normalizar la información.
* Convertir el contenido a minúsculas.
* Eliminar tildes y caracteres especiales.
* Dividir los textos en palabras mediante tokenización.
* Eliminar palabras comunes que no aportan valor al análisis.
* Obtener la forma base de las palabras mediante lematización.
* Generar una versión limpia del corpus para su posterior utilización.

---

## Estructura del proyecto

```text
PYTHON_AI/
│
├── data/
│   ├── corpus_juridico.csv
│   └── corpus_juridico_limpio.csv
│
├── docs/
│   └── Justificacion_Actividad1.docx
│
├── src/
│   ├── limpieza.py
│   ├── tokenizacion.py
│   ├── lematizacion.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

---

## Librerías utilizadas

Durante el desarrollo utilicé las siguientes librerías:

* Pandas
* NLTK
* spaCy
* Unidecode

---

## Instalación

Para instalar las dependencias del proyecto ejecuté el siguiente comando:

```bash
pip install -r requirements.txt
```

Posteriormente instalé el modelo de español de spaCy:

```bash
python -m spacy download es_core_news_sm
```

---

## Fuente del corpus

Los textos utilizados en el corpus fueron elaborados con fines académicos y están inspirados en terminología jurídica utilizada en la Constitución Política de Colombia, el Código Sustantivo del Trabajo, el Código Civil Colombiano, el Código Penal Colombiano y diferentes decisiones judiciales de las altas cortes.

---

## Autor

Carlos Mauricio Martinez Sarmiento

Especialización en Desarrollo de Software

Corporación Universitaria de Asturias
