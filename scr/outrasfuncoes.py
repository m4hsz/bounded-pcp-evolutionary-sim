from random import random
from math import log

# Gera um número aleatório com distribuição exponencial
def exprandom(m: float) -> float:
    return -m*log(random())