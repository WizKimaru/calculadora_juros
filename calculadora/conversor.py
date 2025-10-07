def converter(valor, taxa_cambio):
    """
        Converte um valor de uma moeda para outra usando a taxa de câmbio
        fornecida.
        :param valor: Valor na moeda original.
        :param taxa_cambio: Taxa de câmbio (por exemplo, 5.25 para converter
        de USD para BRL).
        :return: Valor convertido na nova moeda.
    """
    valor_convertido = valor * taxa_cambio
    return round(valor_convertido, 2)
