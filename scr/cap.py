import event
import bisect
import sys

def CAPCreate() -> list:
    return []

# Adiciona event ao tempo certo
def AddEvent(CAP: list, e: list) -> list:
    index = bisect.bisect_right([event.time(evento) for evento in CAP], event.time(e))
    return CAP[:index] + [e] + CAP[index:]

# Retorna a lista excluindo o primeiro evento
def delE(CAP: list) -> list:
    if len(CAP) > 0:
        return CAP[1:]
    else:
        print("Nao existem eventos a apagar", file=sys.stderr)

# Retorna o primeiro evento da lista
def nextEvent(CAP: list) -> list:
    if len(CAP) > 0:
        return CAP[0]
    else:
        print("Erro de nextE! A cap está vazia", file=sys.stderr)