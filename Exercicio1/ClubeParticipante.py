
from abc import ABC, abstractmethod

# Classe abstrata ClubeParticipante
class ClubeParticipante(ABC):
    """
    Classe abstrata para gerenciar informações de clubes da Copa do Mundo de Clubes da FIFA.
    """
    def __init__(self, nome, pais, confederacao, ranking_fifa, gols_marcados, vitorias):
        self.nome = nome
        self.pais = pais
        self.confederacao = confederacao
        self.ranking_fifa = ranking_fifa
        self.gols_marcados = gols_marcados
        self.vitorias = vitorias
    
    def exibir_dados(self):
        """
        Método concreto para exibir os dados básicos do clube.
        """
        print("--- Dados do Clube ---")
        print(f"Nome: {self.nome}")
        print(f"País: {self.pais}")
        print(f"Confederação: {self.confederacao}")
        print(f"Ranking FIFA: {self.ranking_fifa}°")
        print(f"Gols Marcados: {self.gols_marcados}")
        print(f"Vitórias: {self.vitorias}")
        print("----------------------")

    @abstractmethod
    def calcular_desempenho(self):
        """
        Método abstrato para calcular o desempenho do clube.
        """
        pass

    @abstractmethod
    def gerar_relatorio_tecnico(self):
        """
        Método abstrato para gerar um relatório técnico do clube.
        """
        pass

# ---
# Subclasse concreta ClubeUEFA
class ClubeUEFA(ClubeParticipante):
    """
    Classe concreta para clubes da UEFA, implementando os métodos abstratos.
    """
    def __init__(self, nome, pais, ranking_fifa, gols_marcados, vitorias):
        super().__init__(nome, pais, "UEFA", ranking_fifa, gols_marcados, vitorias)
    
    def calcular_desempenho(self):
        """
        Calcula o desempenho de acordo com a regra da UEFA.
        desempenho = vitórias * 3 + gols marcados * 0.5
        """
        return (self.vitorias * 3) + (self.gols_marcados * 0.5)

    def gerar_relatorio_tecnico(self):
        """
        Gera o relatório técnico com as informações e o desempenho do clube.
        """
        desempenho = self.calcular_desempenho()
        print(f"--- Relatório Técnico: {self.nome} ({self.confederacao}) ---")
        print(f"País: {self.pais}")
        print(f"Ranking FIFA: {self.ranking_fifa}°")
        print(f"Gols Marcados: {self.gols_marcados}")
        print(f"Vitórias: {self.vitorias}")
        print(f"Índice de Desempenho: {desempenho}")
        print("-------------------------------------------------")

# ---
# Subclasse concreta ClubeCONMEBOL
class ClubeCONMEBOL(ClubeParticipante):
    """
    Classe concreta para clubes da CONMEBOL, implementando os métodos abstratos.
    """
    def __init__(self, nome, pais, ranking_fifa, gols_marcados, vitorias):
        super().__init__(nome, pais, "CONMEBOL", ranking_fifa, gols_marcados, vitorias)

    def calcular_desempenho(self):
        """
        Calcula o desempenho de acordo com a regra da CONMEBOL.
        desempenho = vitórias * 3 + gols marcados * 0.7
        """
        return (self.vitorias * 3) + (self.gols_marcados * 0.7)

    def gerar_relatorio_tecnico(self):
        """
        Gera o relatório técnico com as informações e o desempenho do clube.
        """
        desempenho = self.calcular_desempenho()
        print(f"--- Relatório Técnico: {self.nome} ({self.confederacao}) ---")
        print(f"País: {self.pais}")
        print(f"Ranking FIFA: {self.ranking_fifa}°")
        print(f"Gols Marcados: {self.gols_marcados}")
        print(f"Vitórias: {self.vitorias}")
        print(f"Índice de Desempenho: {desempenho}")
        print("--------------------------------------------------")

# ---
# Demonstração e Teste
def testar_sistema_clubes():
    """
    Cria instâncias de ClubeUEFA e ClubeCONMEBOL e demonstra o uso do sistema.
    """
    print("--- Testando o Sistema de Clubes da Copa do Mundo ---")
    
    # Criando instâncias de clubes
    clubes = [
        ClubeUEFA("Manchester City", "Inglaterra", 2, 8, 3),
        ClubeCONMEBOL("Flamengo", "Brasil", 15, 6, 2)
    ]
    
    # Demonstração de Polimorfismo
    print("\nDemonstração de Polimorfismo:")
    for clube in clubes:
        clube.exibir_dados()
        clube.gerar_relatorio_tecnico()
        print("\n")

# Executar a demonstração
testar_sistema_clubes()