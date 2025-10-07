def aplicar_desconto(valor, percentual):
    """Aplica desconto precentual ao valor fornecido."""

    if percentual < 0 or percentual > 100:
        raise ValueError("O percentual deve estar entre 0 e 100.")
    desconto = valor * (percentual / 100)
    return round((valor - desconto), 2)

def aplicar_acrescimo(valor, percentual):
    """Aplica um acréscimo percentual ao valor fornecido."""
    
    if percentual < 0:
        raise ValueError("O percentual deve ser maior ou igual a 0.")
    acrescimo = valor * (percentual / 100)
    return round((valor + acrescimo), 2) 