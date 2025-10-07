
def juros_simples(capital, taxa, tempo):
    """
        Calcula o montante em juros simples

        :param capital: valor inicial investimento ou emprestado
        :param taxa: taxa de juros (em decimal, por  exemplo, 0.05 para 5% )
        :param tempo: Tempo em anos
        :return: Montante total após o período
    """
    
    montante = capital * (1 + taxa * tempo)
    return montante


def juros_compostos(capital, taxa, tempo):
    """
        Calcula o montante em juros compostos

        :param capital: valor inicial investimento ou emprestado
        :param taxa: taxa de juros (em decimal, por  exemplo, 0.05 para 5% )
        :param tempo: Tempo em anos
        :return: Montante total após o período
    """
    montante = capital * (1 + taxa / 100) ** tempo
    juros =  montante - capital
    return round(montante, 2), round(juros, 2)

