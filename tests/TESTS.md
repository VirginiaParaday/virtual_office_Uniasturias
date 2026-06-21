# TESTS.md

## Pruebas realizadas

Durante el desarrollo de la actividad realicé pruebas independientes para verificar el funcionamiento de cada una de las etapas del flujo de procesamiento de lenguaje natural aplicado al corpus jurídico.

Las pruebas se encuentran almacenadas en la carpeta:

```text
tests/
```

---

## Prueba 1: Limpieza básica

Archivo:

```text
tests/test_limpieza.py
```

Ejecución:

```bash
python tests/test_limpieza.py
```

Objetivo:

* Convertir el texto a minúsculas.
* Eliminar tildes.
* Eliminar caracteres especiales.
* Normalizar el contenido antes de continuar con el procesamiento.

Ejemplo:

Texto original:

```text
El trabajador solicita el pago de salarios adeudados correspondientes a los últimos tres meses.
```

Resultado:

```text
el trabajador solicita el pago de salarios adeudados correspondientes a los ultimos tres meses
```

---

## Prueba 2: Tokenización y eliminación de stopwords

Archivo:

```text
tests/test_tokenizacion.py
```

Ejecución:

```bash
python tests/test_tokenizacion.py
```

Objetivo:

* Dividir el texto en palabras individuales (tokens).
* Eliminar palabras vacías del idioma español (stopwords).
* Obtener únicamente los términos más relevantes para el análisis.

Ejemplo:

Texto limpio:

```text
el trabajador solicita el pago de salarios adeudados correspondientes a los ultimos tres meses
```

Resultado:

```text
['trabajador', 'solicita', 'pago', 'salarios', 'adeudados', 'correspondientes', 'ultimos', 'tres', 'meses']
```

---

## Prueba 3: Lematización

Archivo:

```text
tests/test_lematizacion.py
```

Ejecución:

```bash
python tests/test_lematizacion.py
```

Objetivo:

* Transformar las palabras a su forma base o lema.
* Reducir la variabilidad del lenguaje.
* Facilitar procesos posteriores de clasificación automática.

Ejemplo:

Entrada:

```text
trabajadores solicitan pagos salarios
```

Resultado esperado:

```text
trabajador solicitar pago salario
```

---

## Observaciones

Las pruebas fueron realizadas utilizando registros del archivo:

```text
data/corpus_juridico.csv
```

De esta manera se verificó el funcionamiento de cada módulo utilizando información real del corpus jurídico construido para la actividad.

---

## Flujo validado

```text
Corpus Jurídico
        ↓
Limpieza
        ↓
Tokenización
        ↓
Eliminación de Stopwords
        ↓
Lematización
        ↓
Corpus Procesado
```

Estas pruebas permitieron validar cada etapa antes de integrar el proceso completo en el archivo principal del proyecto.
