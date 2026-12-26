from pecas import getFirstPart, getLastPart  # Importa funções para acessar as propriedades de 'pecas'

# Cria uma nova trança vazia
def NewTranca() -> list:
    return []

# Junta duas tranças em uma
def juntatrancas(t1: list, t2: list) -> list:
    return t1 + t2

# Adiciona uma peça a uma trança t1 existente
def FillTranca(t1: list, peca) -> list:
    return t1 + [peca]

# Converte uma trança em sua representação em string
def TrancaParaString(t1: list) -> list[str]:
    return [''.join(getFirstPart(peca) for peca in t1), ''.join(getLastPart(peca) for peca in t1)]

# Avalia a similaridade entre as duas partes de uma trança
def avaliaSemelhancaTranca(T1: list[str]) -> float:
    maximo, minimo = max(len(T1[0]), len(T1[1])), min(len(T1[0]), len(T1[1]))
    k = sum(1 for i in range(minimo) if T1[0][i] == T1[1][i])  
    return k / maximo

# Remove uma peça específica de uma lista de peças
def tiraPeca(t: list, peca) -> list:
    return [pecas for pecas in t if pecas != peca]

# Retorna o tamanho da trança t1
def TamanhoTranca(t1: list) -> int:
    return len(t1)