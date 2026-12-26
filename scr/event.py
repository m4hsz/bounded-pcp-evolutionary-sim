# Cria um novo evento com o tempo t e o tipo k
def CriarEvento(t: float, k: str) -> list:
    return [t, k]

# Retorna o tempo de um evento
def time(evento: list) -> float:
    return evento[0]

# Retorna o tipo de um evento
def kind(evento: list) -> str:
    return evento[1]