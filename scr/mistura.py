import trancas
import random

# Cria uma mistura vazia
def createMistura() -> list[list]:
    return [[]]

# Adiciona uma tranca à mistura
def somaTrancaAMistura(M: list[list], T: list) -> list[list]:
    return M + [T]

# Avalia a semelhança entre as partes de uma mistura
def avaliasemelhanca(m: list[list]) -> float:
    str1, str2 = "", ""
    for t in m:
        part1, part2 = trancas.TrancaParaString(t)  # Obtém a representação em string de cada tranca
        str1 += part1
        str2 += part2

    min_len = min(len(str1), len(str2))  # Comprimento mínimo das duas strings
    k = sum(1 for i in range(min_len) if str1[i] == str2[i])  # Conta os caracteres correspondentes
    max_len = max(len(str1), len(str2))  # Comprimento máximo para normalização

    return k / max_len if max_len > 0 else 0  # Retorna a razão de semelhança, trata da divisão caso for zero

# Retorna uma trança aleatória da mistura
def GetRandomElement(m: list) -> list:
    return m[random.randint(0, len(m) - 1)]

# Remove a primeira ocorrência de uma tranca da mistura
def TiraTranca(m: list[list], t: list) -> list[list]:
    v = []
    removed = False
    for tranca in m:
        if tranca == t and not removed:
            removed = True
        else:
            v.append(tranca)
    return v

# Devolve o número de tranças que estão na mistura m
def NumeroTrancasNaMistura(m: list[list]) -> int:
    return len(m)

        