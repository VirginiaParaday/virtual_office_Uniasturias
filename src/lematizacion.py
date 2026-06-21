import spacy

# Cargar modelo de español
nlp = spacy.load("es_core_news_sm")


def lematizar_texto(tokens):
    """
    Recibe una lista de tokens y devuelve una lista de lemas.
    """

    texto = " ".join(tokens)

    doc = nlp(texto)

    lemas = [
        token.lemma_
        for token in doc
        if token.is_alpha
    ]

    return lemas