import unittest ### modulo do python para fazer testes
import simulador 
import matplotlib.pyplot as plt
import numpy as np
import random 

random.seed(8)
##random.seed(3)

def Plot():
    plt.figure(figsize=(10, 6))
    plt.plot(simulador.temposV, simulador.semelhancaV, marker='o')
    plt.title('Similaridade em função do Tempo')
    plt.xlabel('Tempo')
    plt.ylabel('Similaridade')
    plt.grid()
    plt.axhline(0, color='red', linestyle='--', label='Similaridade = 0')
    plt.legend()
    plt.show()
    simulador.temposV = []
    simulador.semelhancaV = []

 
 
####### CASO BASE      
class Caso_Base(unittest.TestCase):
    '''  Caso Base.'''
    def test_caso_base(self):
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 4, 100, 200)
        self.assertGreaterEqual(result[0], 0)  # Similaridade não deve ser negativa
        print(result)
        Plot()  



class Teste_Varia_lista_de_pecas(unittest.TestCase):
    '''  Variação do número de peças para casos que a simlaridade não é máxima(=1) e não é máxima(<1).'''
    def test_max_lista(self):
        """ Para um caso possível de lista_de_pecas. """
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 4, 100, 200)
        self.assertGreaterEqual(result[0], 0)  # Similaridade não deve ser negativa
        print(result)
        Plot()
    
    def test_Nmax_lista(self):
        """ Para um caso impossível de lista_de_pecas. """
        pecas = [["A","B"],["AB","A"],["B","BAB"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 4, 100, 200)
        self.assertGreaterEqual(result[0], 0)  
        print(result)
        Plot()



class Testa_Varia_TPROG(unittest.TestCase):
     '''  Variação dos valores de tprog.'''
     def test_G_TPROG(self):
        """Testa com um valor grande de tprog."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(50, 0.5, 0.5, 0.7, pecas, 4, 3000, 200)
        self.assertGreaterEqual(result[0], 0) 
        print(result)
        Plot()

     def test_M_TPROG(self):
        """Testa com um valor médio de tprog."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(10, 0.5, 0.5, 0.7, pecas, 4, 650, 200)
        self.assertGreaterEqual(result[0], 0) 
        print(result)
        Plot()

     def test_P_TPROG(self):
        """Testa com um valor pequeno de tprog."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(5, 0.5, 0.5, 0.7, pecas, 4, 320, 200)
        self.assertGreaterEqual(result[0], 0) 
        print(result)
        Plot()



class Testa_Varia_TCONT(unittest.TestCase):
    '''  Variação dos valores de tcont.'''
    def test_G_TPROG(self):
        """Testa com um valor grande de tcont."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 50, 0.5, 0.7, pecas, 4, 3100, 200)
        self.assertGreaterEqual(result[0], 0)  
        print(result)
        Plot()
    
    def test_M_TCONT(self):
        """Testa com um valor médio de tcont."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 5, 0.5, 0.7, pecas, 4, 350, 200)
        self.assertGreaterEqual(result[0], 0)  
        print(result)
        Plot()

    def test_P_TCONT(self):
        """Testa com um valor pequeno de tcont."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.1, 0.5, 0.7, pecas, 4, 40, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result)  
        Plot()



class Testa_Varia_Prob(unittest.TestCase):
    '''  Variação dos valores de prob.'''
    def test_funciona_PROB(self):
        """Testa com um valor médio de Prob."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 4, 60, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result)
        Plot()
    
    def test_demoraM_PROB(self):
        """Testa com um valor grande de prob."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.5, 1, 0.7, pecas, 4, 33300, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result)
        Plot()

    def test_nfunciona_PROB(self):
        """Testa com um valor pequeno de prob."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.5, 0.1, 0.7, pecas, 4, 333000, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result)
        Plot()

 

class Testa_Varia_Adm(unittest.TestCase):
    '''  Variação dos valores de adm.'''
    def test_maior_ADM(self):
        """ Nunca chega à simularidade máxima com um valor inferior. """
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.6, pecas, 4, 50000, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result)
        Plot()

    def test_maior_ADM(self):
        """ Nunca chega à simularidade máxima com um valor superior. """
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.8, pecas, 4, 20000, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result) 
        Plot()

    def test_maior_ADM(self):
        """ Chega à simularidade máxima, valor ideal para os restantes parámetros. """
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 4, 60, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result)  
        Plot()



class Testa_Varia_K(unittest.TestCase):
    '''  Variação dos valores de K.'''
    def test_P_K(self):
        """Testa com um valor pequeno de k."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 1, 8000, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result)
        Plot()

    def test_M_K(self):
        """Testa com um valor grande de k."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"]]
        result = simulador.sim(0.5, 1, 0.5, 0.7, pecas, 5, 90000, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result)
        Plot()

    def test_P_K_dif(self):
        """Testa com um valor pequeno de k mas com uma lista_de_pecas que não existe similaridade máxima."""
        pecas = [["A","BAA"], ["AB","AA"], ["BBA","BB"]]
        result = simulador.sim(0.5, 1, 0.5, 0.7, pecas, 1, 10000, 200)
        self.assertGreaterEqual(result[0], 0)  
        print(result)
        Plot()

    def test_G_K_dif(self):
        """Testa com um valor grande de k mas com uma lista_de_pecas que não existe similaridade máxima."""
        pecas = [["A","BAA"], ["AB","AA"], ["BBA","BB"]]
        result = simulador.sim(0.5, 1, 0.5, 0.7, pecas, 2, 850, 200)
        self.assertGreaterEqual(result[0], 0)  
        print(result)
        Plot()



class Testa_Varia_tempo_limite(unittest.TestCase):
    '''  Variação dos valores de tempo_limite.'''
    def test_maior_tempo_limite(self):
        """Testa com um valor grande de tempo_limite."""
        pecas = [["A","B"],["AB","A"],["B","BAB"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 4, 20, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result)
        Plot()

    def test_menor_tempo_limite(self):
        """Testa com um valor pequeno de tempo_limite."""
        pecas = [["A","B"],["AB","A"],["B","BAB"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 4, 5, 200)
        self.assertGreaterEqual(result[0], 0)
        print(result) 
        Plot()



class Testa_Varia_Comp(unittest.TestCase):
    '''  Variação dos valores de comp.'''
    def test_maior_comp_LG(self):
        """Testa com um valor grande de Comp."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"],["RS","RST"],["TUV", "UVWX"],["WXYZ","YZ"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 4, 600, 3)
        self.assertGreaterEqual(result[0], 0)
        print(result)
        Plot()

    def test_menor_comp_LG(self):
        """Testa com um valor pequeno de comp."""
        pecas = [["AB","ABC"], ["CDE","D"], ["FGH","EFG"], ["I","HIJ"], ["JKL","KLM"], ["MNOP","NOP"],["RS","RST"],["TUV", "UVWX"],["WXYZ","YZ"]]
        result = simulador.sim(0.5, 0.5, 0.5, 0.7, pecas, 4, 2900, 2)
        self.assertGreaterEqual(result[0], 0)
        print(result)  
        Plot()



if __name__ == '__main__':
    unittest.main()