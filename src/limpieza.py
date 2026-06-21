import re
import unicodedata

def limpiar_texto(texto):
    
    texto = texto.lower()

    texto = ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )

    texto = re.sub(r'[^a-zA-ZñÑ\s]', '', texto)

    return texto