import nltk

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Descargar recursos necesarios
nltk.download('punkt')
nltk.download('stopwords')

stop_words = set(
    stopwords.words('spanish')
)

def tokenizar_texto(texto):

    tokens = word_tokenize(
        texto,
        language='spanish'
    )

    tokens_filtrados = [

        palabra

        for palabra in tokens

        if palabra.isalpha()
        and palabra not in stop_words

    ]

    return tokens_filtrados