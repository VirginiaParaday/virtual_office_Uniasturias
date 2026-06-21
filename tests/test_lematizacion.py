import sys
import os
import pandas as pd

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            '..',
            'src'
        )
    )
)

from limpieza import limpiar_texto
from tokenizacion import tokenizar_texto
from lematizacion import lematizar_texto

# Leer corpus
df = pd.read_csv("data/corpus_juridico.csv")

# Tomar primer registro
texto_original = df.iloc[0]["texto"]

# Paso 1: limpieza
texto_limpio = limpiar_texto(texto_original)

# Paso 2: tokenización
tokens = tokenizar_texto(texto_limpio)

# Paso 3: lematización
lemas = lematizar_texto(tokens)

print("Texto original:")
print(texto_original)

print("\nTexto limpio:")
print(texto_limpio)

print("\nTokens:")
print(tokens)

print("\nLemas:")
print(lemas)