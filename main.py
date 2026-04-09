# Dado9 por github.com/sjsDouglas baseado no Knucklebones do Cult of the Lamb

from random import randint

class Jogo:
    def __init__(self) -> None:
        self.tabuleiro: dict[str, list[list[int]]] = {
            'jogador1': [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
            'jogador2': [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
        }
        
    def jogarDado(self) -> int:
        """Retorna um valor de 1 a 6."""; return randint(1, 6)
    
    def escolherColuna(self, jogador: str, iColuna: int, dado: int) -> int:
        """Escolhe a coluna (iColuna) do jogador no qual o primeiro índice que contenha zero será substituído pelo valor (dado) e retona o índice."""
        coluna: list[int] = self.tabuleiro[jogador][iColuna]
        indiceZero: int = coluna.index(0)
        coluna[indiceZero] = dado
        return indiceZero
    
    def somarValores(self, jogador: str) -> None:
        """Aplica a regra de multiplicão a toda a coluna 3 do jogador."""
        self.tabuleiro[jogador][3] = [self.regraMultiplicacao(self.tabuleiro[jogador][indice]) for indice in range(3)]

    def regraMultiplicacao(self, coluna: list[int]) -> int:
        """Multiplica os valores iguais de uma coluna e retorna a soma"""
        soma: int = 0
        # Valores unicos
        for num in set(coluna):
            # Quantidade de cada valor
            qnt: int = coluna.count(num)
            soma += sum([num * qnt for _ in range(qnt)])
        
        return soma
    
    def regraExclusao(self, jogador: str, iColuna: int, dado: int) -> None:
        """Exclui valores iguais do adversario aos valores colocados na coluna do jogador"""
        # Exclusão do igual adversário
        adversario: str = 'jogador1' if jogador == 'jogador2' else 'jogador2'
        valor: int = dado

        colunaAdversaria: list[int] = self.tabuleiro[adversario][iColuna]
        # Quantidade de numeros iguais na coluna adversaria
        qntd: int = colunaAdversaria.count(valor)
        # Se tiver um ou mais valores, exclui cada valor
        for _ in range(qntd):
            colunaAdversaria[colunaAdversaria.index(valor)] = 0
    
    def colunasLivres(self, jogador: str) -> list[str]:
        """Percorre a coluna do jogador e verifica se há zeros, retorna uma lista com as colunas livres ['coluna0', ...]"""
        subLista: list[list[int]] = self.tabuleiro[jogador]
        return [f'coluna{indice}' for indice in range(3) if subLista[indice].count(0) > 0]
    
    def checarVencedor(self) -> dict[str, int]:
        """Define o vencedor de acordo com a maior pontuação e retorna
        um dicionario com o vencedor e a pontuação de cada jogador."""
        dados: dict[str, int] = {
            'jogador1': sum(self.tabuleiro['jogador1'][3]),
            'jogador2': sum(self.tabuleiro['jogador2'][3])
        }

        match (dados['jogador1'], dados['jogador2']):
            case (j1, j2) if j1 == j2: dados['vencedor'] = 0
            case (j1, j2) if j1 > j2: dados['vencedor'] = 1
            case _: dados['vencedor'] = 2

        return dados
    
    def reiniciar(self) -> None:
        """Zera os valores do tabuleiro."""
        self.tabuleiro = {
            'jogador1': [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
            'jogador2': [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
        }
