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

# Leer el corpus
df = pd.read_csv("data/corpus_juridico.csv")

# Tomar el primer registro
texto = df.iloc[0]["texto"]

# Aplicar limpieza
resultado = limpiar_texto(texto)

print("Texto original:")
print(texto)

print("\nTexto limpio:")
print(resultado)