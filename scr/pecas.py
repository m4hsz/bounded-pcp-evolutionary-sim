# Cria uma nova peça vazia
def createpeca() -> list:
    return []

# Preenche a peça com duas strings
def fillpeca(peca: list, str1: str, str2: str) -> list:
    peca = [str1, str2]
    return peca

# Retorna a primeira parte da peça
def getFirstPart(peca: list) -> str:
    return peca[0]

# Retorna a última parte da peça
def getLastPart(peca: list) -> str:
    return peca[1]