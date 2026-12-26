import copy
import outrasfuncoes
import pecas
import trancas
import mistura
import event
import cap
import random
import math

semelhancaV:list[float] = []
temposV:list[float] = []

def inicializar_agenda():
    """Inicializa a agenda de eventos."""
    agenda = cap.CAPCreate()
    incremento_tempo = 0

    # Cria os eventos iniciais para "Progresso" e "Controlo"
    e1 = event.CriarEvento(incremento_tempo, "Progresso")
    agenda = cap.AddEvent(agenda, e1)
    incremento_tempo += 1
    e2 = event.CriarEvento(incremento_tempo, "Controlo")
    agenda = cap.AddEvent(agenda, e2)

    return agenda, incremento_tempo

def criar_mistura_inicial(lista_de_pecas, k):
    """Cria a mistura inicial de peças."""
    m1 = mistura.createMistura()
    for i in range(k):
        for peca in lista_de_pecas:
            p1 = pecas.createpeca() # Cria uma nova peça
            p1 = pecas.fillpeca(p1, peca[0], peca[1])  # Preenche a peça com as partes
            t1 = trancas.NewTranca() # Cria uma nova tranca t1
            t1 = trancas.FillTranca(t1, p1)  # Cria essa nova tranca a partir da peça
            m1 = mistura.somaTrancaAMistura(m1, t1)  # Adiciona a tranca à mistura

    m1 = mistura.TiraTranca(m1, [])  # Remove trancas vazias
    return m1

def manipular_evento_progresso(incremento_tempo, m1, prob, tprog, agenda):
    """Manipula o evento 'Progresso'."""
    incremento_tempo += outrasfuncoes.exprandom(tprog)  # Atualiza o tempo
    agenda = cap.delE(agenda)  # Remove o evento atual da agenda
    mAux = copy.deepcopy(m1)  # Permite a iteração segura sobre a mistura m1 
    
    if(mistura.NumeroTrancasNaMistura(m1) == 1):  # Entra no ciclo se o número de tranças for 1 na mistura m1
        tAux = mistura.GetRandomElement(m1) # Escolhe-se uma trança aleatória da mistura m1
        tAux2 = copy.deepcopy(tAux) # Permite a iteração segura sobre trança auxiliar tAux 
        for peca in tAux:
            t8 = trancas.NewTranca()
            t8 = trancas.FillTranca(t8,peca) # Coloca as peças da tAux em t8
            tAux2 = trancas.tiraPeca(tAux2,peca) # Tira as peças que são iguais de tAux e tAux2 
            mAux = mistura.somaTrancaAMistura(mAux,t8) # Coloca t8 na mistura m1
        mAux = mistura.TiraTranca(mAux,tAux) # Tira a tAux da mAux
        m1 = mAux # m1 passa a ser mAux

    # Selecionam-se duas tranças aleatórias da mistura m1
    t3 = mistura.GetRandomElement(m1)
    t4 = mistura.GetRandomElement(m1)
    duplicate = 0

    if(t3 == t4): # Caso essas tranças escolhidas aletóriamente sejam iguais
        for tranca in m1:
            if(tranca == t3):
                duplicate+=1 # Iteramos a variável

    while(t3 == t4 and duplicate == 1):  # Enquanto foram iguais
        t4 = mistura.GetRandomElement(m1) # Vai se buscar outra trança aleatória da mistura m1

    # Avalia a similaridade e decide se deve juntar as duas tranças ou não
    if ((trancas.avaliaSemelhancaTranca(trancas.TrancaParaString(t3)) + 
         trancas.avaliaSemelhancaTranca(trancas.TrancaParaString(t4))) / 2 < 
         trancas.avaliaSemelhancaTranca(trancas.TrancaParaString(trancas.juntatrancas(t3, t4))) or 
         random.random() > prob):
        
        m1 = mistura.TiraTranca(m1, t3)  # Remove a tranca t3 da mistura m1
        m1 = mistura.TiraTranca(m1, t4)  # Remove a tranca t3 da mistura m1
        t5 = trancas.juntatrancas(t3, t4)  # Junta as trancas t3 e t4 e nomea de t5
        m1 = mistura.somaTrancaAMistura(m1, t5)  # Adiciona a nova tranca t5 à mistura m1

    agenda = cap.AddEvent(agenda, event.CriarEvento(incremento_tempo, "Progresso"))  # Adiciona novo evento à agenda

    return incremento_tempo, m1, agenda

def manipular_evento_controle(incremento_tempo, m1, adm, comp, melhor_semelhanca, melhor_sequencia_pecas, prob, tcont, agenda):
    """Manipula o evento 'Controlo'."""
    incremento_tempo += outrasfuncoes.exprandom(tcont)  # Atualiza o tempo
    agenda = cap.delE(agenda)  # Remove o evento atual da agenda
    m2 = copy.deepcopy(m1)  # Faz uma cópia da mistura atual

    # Avalia a mistura de peças para controle
    for tranca in m2:
        # Verifica se a tranca tem similaridade perfeita e se é melhor que o melhor anterior
        # Chegou ou já é a sequência de similaridade máxima:
        if (math.isclose(trancas.avaliaSemelhancaTranca(trancas.TrancaParaString(tranca)), 1) and 
            not math.isclose(melhor_semelhanca, 1)) and trancas.TamanhoTranca(tranca) <= comp:
            melhor_semelhanca = 1
            melhor_sequencia_pecas = trancas.TrancaParaString(tranca)

        # Verificar se as tranças juntas verificam os requesitos
        elif (trancas.avaliaSemelhancaTranca(trancas.TrancaParaString(tranca)) > adm or 
              random.random() > prob) and trancas.TamanhoTranca(tranca) <= comp:
            if trancas.avaliaSemelhancaTranca(trancas.TrancaParaString(tranca)) > melhor_semelhanca:
                melhor_semelhanca = trancas.avaliaSemelhancaTranca(trancas.TrancaParaString(tranca))
                melhor_sequencia_pecas = trancas.TrancaParaString(tranca)
        else:
            # Se não for, reconstrói peças a partir da tranca atual e atualiza a mistura
            for peca in tranca:
                p2 = pecas.createpeca()
                p2 = pecas.fillpeca(p2, pecas.getFirstPart(peca), pecas.getLastPart(peca))  # Preenche a nova peça
                t2 = trancas.NewTranca()
                t2 = trancas.FillTranca(t2, p2)  # Cria uma nova tranca a partir da nova peça
                m1 = mistura.somaTrancaAMistura(m1, t2)  # Adiciona a nova tranca à mistura

            m1 = mistura.TiraTranca(m1, tranca)  # Remove a tranca atual da mistura

    agenda = cap.AddEvent(agenda, event.CriarEvento(incremento_tempo, "Controlo"))  # Adiciona novo evento à agenda
    return incremento_tempo, m1, melhor_semelhanca, melhor_sequencia_pecas, agenda



def sim(tprog, tcont, prob, adm, lista_de_pecas, k, tempo_limite, comp):
    """
    Executa a simulação de mesclagem de peças com base nos eventos de "Progresso" e "Controlo".

    Args:
        tprog (float): Tempo médio entre eventos de progresso.
        tcont (float): Tempo médio entre eventos de controle.
        prob (float): Probabilidade de mesclar duas peças.
        adm (float): Limite de similaridade aceitável para considerar uma tranca como aceitável.
        lista_de_pecas (list): Lista de peças a serem usadas na simulação, onde cada peça é uma lista com duas partes.
        k (int): Número de iterações para criar a mistura inicial de peças.
        tempo_limite (int): Tempo máximo permitido para a simulação.
        comp (int): Comprimento máximo permitido para uma tranca.

    Returns:
        list: Uma lista contendo dois elementos:
            - A melhor similaridade encontrada (float).
            - A sequência de peças que obteve a melhor similaridade (list).
    """
    # Verifica os argumentos
    if not lista_de_pecas:  # Por convenção se for uma lista_de_pecas vazia, a similaridade é zero
        return [0, []]  # Retorna similaridade de 0 e uma sequência vazia

    # Inicializa a agenda e o incremento de tempo
    agenda, incremento_tempo = inicializar_agenda()

    melhor_semelhanca = 0
    melhor_sequencia_pecas = []

    # Cria a mistura inicial de peças
    m1 = criar_mistura_inicial(lista_de_pecas, k)

    # Ciclo principal da simulação

    while event.time(cap.nextEvent(agenda)) <= tempo_limite:
        
        print(incremento_tempo)  # Imprime o tempo atual

        if event.kind(cap.nextEvent(agenda)) == "Progresso":
            # Manipula o evento "Progresso"
            incremento_tempo, m1, agenda = manipular_evento_progresso(incremento_tempo, m1, prob, tprog, agenda)
        elif event.kind(cap.nextEvent(agenda)) == "Controlo":
            # Manipula o evento "Controlo"
            incremento_tempo, m1, melhor_semelhanca, melhor_sequencia_pecas, agenda = manipular_evento_controle(
                incremento_tempo, m1, adm, comp, melhor_semelhanca, melhor_sequencia_pecas, prob, tcont, agenda
            )

        semelhancaV.append(melhor_semelhanca) # Valores de y para os gráficos na testagem
        print(f'melhor_semelhanca: {melhor_semelhanca}')
        temposV.append(incremento_tempo) # Valores de x para os gráficos na testagem

    return [melhor_semelhanca, melhor_sequencia_pecas]  # Retorna a melhor similaridade e a sequência de peças

