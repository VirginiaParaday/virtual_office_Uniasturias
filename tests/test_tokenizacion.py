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

# Leer corpus
df = pd.read_csv("data/corpus_juridico.csv")

# Tomar primer registro
texto_original = df.iloc[0]["texto"]

# Limpiar primero
texto_limpio = limpiar_texto(texto_original)

# Tokenizar
tokens = tokenizar_texto(texto_limpio)

print("Texto original:")
print(texto_original)

print("\nTexto limpio:")
print(texto_limpio)

print("\nTokens:")
print(tokens)