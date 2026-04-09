# Dado9 por github.com/sjsDouglas baseado no Knucklebones do Cult of the Lamb

from dataclasses import dataclass
import tkinter as tk
from main import Jogo
from random import choice

@dataclass
class fDictNumeros:
    range: tuple[int, int, int]
    xy: list[int]
    tag: str

class App(tk.Tk):
    def __init__(self) -> None:
        self.debug: bool = False
        self.jogo = Jogo()
        self.tabuleiro: dict[str, list[list[int]]] = self.jogo.tabuleiro
        self.podeJogarDado: bool = True
        self.podeEscolherColuna: bool = False
        self.valorDado: int = 0
        self.vez: str = choice(['jogador1', 'jogador2'])
        
        # Style
        # Cor de fundo
        self.J2_bg = '#FF7F7F'
        self.J1_bg = '#ADD8E6'

        super().__init__()
        self.title('dado9')
        self.iconbitmap(default='./icone.ico') # type: ignore
        self.resizable(False, False)

        # Quadro
        quadro = tk.Frame(self)
        quadro.grid()
        
        # Canvas
        self.canvasJogador2 = tk.Canvas(quadro, height=200,  width=450, bg=self.J2_bg)
        self.canvasJogador1 = tk.Canvas(quadro, height=200,  width=450, bg=self.J1_bg)
        self.canvas: dict[str, tk.Canvas] = {
            'jogador1': self.canvasJogador1,
            'jogador2': self.canvasJogador2
        }

        self.canvasJogador2.grid(row=0, column=0)
        self.canvasJogador1.grid(row=1, column=0)

        self.desenharTabelas()
        self.desenharNumeros()

        self.botaoNovoJogo = tk.Button(self, text='Novo jogo', width=10)#, font='Lucida_Console')
        self.botaoNovoJogo.place(x=337.5, y=362.5)
        self.botaoNovoJogo.place_forget()

        self.jogadorOcioso(self.vez, 'white')

        self.canvasJogador1.bind('<Button-1>', self.jogador1)

        if self.debug: self.fDebug()
        
        self.jogar()

    def texto(self, canvas:tk.Canvas, coordenada:list[int]|list[float]|tuple[float, float], texto:str|int, tag:str, fonte:tuple[str, int]=('Lucida Console', 22), cor:str='black') -> int:
        """Cria um texto"""; return canvas.create_text(coordenada, text=texto, tags=tag, font=fonte, fill=cor)
    
    def retangulo(self, canvas:tk.Canvas, coordenada:list[int]|list[float], tag:str = '', cor:str='white') -> int:
        """Cria um retângulo"""; return canvas.create_rectangle(coordenada, tags=tag, fill=cor)

    def fDebug(self) -> None:
        coords= { 
            'jogador2': fDictNumeros(range=(2, -1, -1), xy=[163, 43], tag='193'),
            'jogador1': fDictNumeros(range=(0, 3, 1), xy=[163, 93], tag='43')
        }

        for jogador in coords.keys():
            inicio, fim, passo = coords[jogador].range
            x, y = coords[jogador].xy
            _y = int(coords[jogador].tag)

            for i in range(inicio, fim, passo):
                for j in range(3):
                    self.texto(self.canvas[jogador], [x, y], f'{j},{i}', f'{j},{i}', ('consolas', 8))
                    if i == 0:
                        self.texto(self.canvas[jogador], [x, _y], f'3,{j}', f'3,{j}', ('consolas', 8))
                    x += 50
                x = 163; y += 50

    def desenharTabelas(self) -> None:
        coords: dict[str, list[list[int]]] = {
            # jogador : [[tabela], [retangulo do dado]]
            'jogador2': [[152, 2, 202, 52], [52, 52, 102, 102]],
            'jogador1': [[152, 51, 202, 101], [352, 102, 402, 152]]
        }
        for jogador in coords.keys():
            self.retangulo(self.canvas[jogador], coords[jogador][1], f'{jogador}_retanguloDado', 'lightgray') # Retangulo do dado
            for _ in range(3):
                for _ in range(3):
                    self.retangulo(self.canvas[jogador], coords[jogador][0])
                    coords[jogador][0][0] += 50; coords[jogador][0][2] += 50 # X 50px a frente
                coords[jogador][0][0] = 152; coords[jogador][0][2] = 202 # X resetada
                coords[jogador][0][1] += 50; coords[jogador][0][3] += 50 # Y 50px a baixo

    def desenharNumeros(self) -> None:
        dictNumeros: dict[str, fDictNumeros] = {
            'jogador2': fDictNumeros(range=(2, -1, -1), xy=[177, 27], tag='jogador2'),
            'jogador1': fDictNumeros(range=(0, 3, 1), xy=[177, 77], tag='jogador1')
        }
        for jogador in dictNumeros.keys():
            inicio, fim, passo = dictNumeros[jogador].range
            x, y = dictNumeros[jogador].xy
            tag = dictNumeros[jogador].tag

            for i in range(inicio, fim, passo): # linha / valor
                for j in range(3): # coluna / lista
                    cor = 'white' if self.tabuleiro[jogador][j][i] == 0 else 'black'
                    self.texto(self.canvas[jogador], [x, y], texto=self.tabuleiro[jogador][j][i], tag=f'{tag}_{j}{i}', cor=cor)
                    x += 50 # X 50px a frente
                x = 177; y += 50 # X resetado; Y 50px a frente

    def acoes(self, jogador: str, acao: str) -> None:
        match acao:
            case 'dado':
                self.jogarDado(jogador)
            case coluna if coluna.startswith('coluna'): # Trata a coluna0, coluna1 e coluna2
                indiceColuna = int(coluna[6:]) # coluna0 = 0...
                self.escolherColuna(jogador, indiceColuna)
            case _:
                print(f'acoes({jogador=}, {acao=}) > Ação inexistente.')

    def jogarDado(self, jogador: str) -> None:
        if self.podeJogarDado:
            coords: dict[str, list[int]] = {
                'jogador1': [377, 127],
                'jogador2': [77, 77]
            }
            # Joga o dado
            self.valorDado = self.jogo.jogarDado()
            
            # Apaga o desenho anterior
            self.canvas[jogador].delete('valorDado')
            # Desenha o valor do dado
            self.texto(self.canvas[jogador], coords[jogador], self.valorDado, 'valorDado')
            
            # Impede de jogar o dado e permite escolher a coluna
            self.podeJogarDado = False
            self.podeEscolherColuna = True
        
    def escolherColuna(self, jogador: str, iColuna: int) -> None:
        if self.podeEscolherColuna:
            indiceZero: int = self.jogo.escolherColuna(jogador, iColuna, self.valorDado)
            
            # Apaga o desenho do valor do dado
            self.canvas[jogador].delete('valorDado')
            
            tag: str = f'{jogador}_{iColuna}{indiceZero}'
            xy: list[float] = self.canvas[jogador].coords(tag)
            self.canvas[jogador].delete(tag)
            self.texto(self.canvas[jogador], xy, self.valorDado, tag=tag)

            self.mostrarSoma(jogador, iColuna)
            self.excluirValorAdversário(jogador, iColuna, self.valorDado)

            # Permite de jogar o dado, impede escolher a coluna e zera o valor do dado
            self.podeJogarDado = True
            self.podeEscolherColuna = False
            self.valorDado = 0
            # Se não tiver vencedor, vai pro próximo jogador
            if not self.verificarVencedor(): self.proximoJogador()
    
    def mostrarSoma(self, jogador: str, indice: int) -> None:
        # Soma todos os valores
        self.jogo.somarValores(jogador)

        # Indice em que foi adicionado valor
        valor = self.tabuleiro[jogador][3][indice]
        # Coordenadas da soma
        coords: dict[str, list[tuple[float, float]]] = {
            'jogador1': [(177, 27), (227, 27), (277, 27)],
            'jogador2': [(177, 177), (227, 177), (277, 177)]
        }

        tag: str = f'{jogador}_3{indice}'
        if self.canvas[jogador].coords(tag): self.canvas[jogador].delete(tag)

        valor: int | str = '' if valor == 0 else valor
        self.texto(self.canvas[jogador], coords[jogador][indice], texto=valor, tag=tag)
    
    def excluirValorAdversário(self, jogador: str, iColuna: int, dado: int) -> None:
        jogadores: list[str] = list(self.canvas.keys())
        adversario: str = jogadores[1] if jogador == jogadores[0] else jogadores[0]
        canvasAdversario: tk.Canvas = self.canvas[adversario]
        colunaAdversaria: list[int] = self.tabuleiro[adversario][iColuna]
        indiceIguais: list[int] = [i for i in range(3) if colunaAdversaria[i] == dado] 

        for indice in indiceIguais:
            tag: str = f'{adversario}_{iColuna}{indice}'
            coord: list[float] = canvasAdversario.coords(tag)
            canvasAdversario.delete(tag)
            self.texto(canvasAdversario, coord, texto=0, tag=tag, cor='white')

        self.jogo.regraExclusao(jogador, iColuna, dado)
        self.mostrarSoma(adversario, iColuna)

    def proximoJogador(self) -> None:
        self.jogadorOcioso(self.vez, 'lightgray')
        self.vez = 'jogador1' if self.vez == 'jogador2' else 'jogador2'
        self.jogadorOcioso(self.vez, 'white')
        self.jogar()
    
    def jogadorOcioso(self, jogador: str, cor: str) -> None:
        self.canvas[jogador].itemconfigure(f'{jogador}_retanguloDado', {'fill': cor})

    def jogador1(self, evento: tk.Event) -> None:
        if self.vez == 'jogador1':
            # Coordenadas de onde o jogador1 clicou
            x, y = float(evento.x), float(evento.y)
            acao: str = ''

            match (x, y):
                case (x, y) if (350 < x < 400) and (100 < y < 150):
                    acao = 'dado'
                case (x, _) if (150 < x < 200):
                    acao = 'coluna0'
                case (x, _) if (200 < x < 250):
                    acao = 'coluna1'
                case (x, _) if (250 < x < 300):
                    acao = 'coluna2'
                case _: ...

            if acao != '': self.acoes('jogador1', acao)
    
    def jogador2(self) -> None:
        # Ações baseadas em aleatoriedade
        # A fazer: Implementar jogadas estratégicas
        colunasLivres: list[str] = self.jogo.colunasLivres('jogador2')
        
        self.acoes('jogador2', 'dado')
        
        if len(colunasLivres) > 0:
            escolha: str = choice(colunasLivres)
            self.after(500, lambda: self.acoes('jogador2', escolha))
    
    def verificarVencedor(self) -> bool:
        jogadores: list[str] = ['jogador1', 'jogador2']
        haVencedor: bool = False

        for jogador in jogadores:
            colunasLivres: list[str] = self.jogo.colunasLivres(jogador)

            # Se algum tabuleiro estiver cheio
            if len(colunasLivres) == 0:
                haVencedor = True
                self.podeJogarDado = False
                self.podeEscolherColuna = False
                self.fimDeJogo()
                break
        
        return haVencedor

    def fimDeJogo(self) -> None:
        dados: dict[str, int] = self.jogo.checarVencedor()
        # Coordenadas do texto vencedor|empate e do total
        coords: dict[str, list[tuple[int, int]]] = {
            'jogador1': [(75, 25), (375, 25)],
            'jogador2': [(75, 175), (375, 175)]
        }
        # 1. label VENCEU! | EMPATE! no canvas do vencedor (esquerda)
        if dados['vencedor'] != 0: # Não for empate
            self.texto(self.canvas[f'jogador{dados['vencedor']}'], 
                    coords[f'jogador{dados['vencedor']}'][0], 
                    'VENCEU!', 
                    f'jogador{dados['vencedor']}_vencedor')    
        else: # Empate
            for jogador in coords.keys():
                self.texto(self.canvas[jogador], 
                        coords[jogador][0], 
                        'EMPATE!', 
                        f'{jogador}_empate')

        # 2. label TOTAL DE PONTOS em ambos os canvas (direita)
        for jogador in coords.keys():
            self.texto(self.canvas[jogador], 
                    coords[jogador][1], 
                    dados[jogador], 
                    'total')
        # 3. button NOVO JOGO em baixo do dado do jogador1
        self.botaoNovoJogo.configure(command=lambda: self.novoJogo(dados['vencedor']))
        self.botaoNovoJogo.place(x=337.5, y=362.5)
    
    def novoJogo(self, venceu: int) -> None:
        jogadores: list[str] = ['jogador1', 'jogador2']
        
        # Apaga os textos
        for i in range(2):
            self.canvas[jogadores[i]].delete('total')

        if venceu != 0:
            self.canvas[jogadores[venceu-1]].delete(f'jogador{str(venceu)}_vencedor')
        else:
            for jogador in jogadores:
                self.canvas[jogador].delete(f'{jogador}_empate')
        
        self.botaoNovoJogo.place_forget() # NOVO JOGO
        
        # Numeros
        for jogador in jogadores:
            for i in range(3):
                for j in range(4): # 0, 1 e 2 para os numeros na tabela e 3 para os numeros na soma
                    self.canvas[jogador].delete(f'{jogador}_{j}{i}')

        
        self.jogo.reiniciar() # Zera o tabuleiro
        self.tabuleiro = self.jogo.tabuleiro # Re-declara
        self.jogadorOcioso(self.vez, 'lightgray')
        self.vez = choice(jogadores) # Escolhe um jogador 
        self.jogadorOcioso(self.vez, 'white')
        self.desenharNumeros() # Desenha os números
        self.podeJogarDado = True # Pertmite jogar o dado
        self.after(500, self.jogar) # Depois de meio segundo permite jogar

    def jogar(self) -> None:
        match self.vez:
            case 'jogador1': ...
            case 'jogador2': self.after(1000, self.jogador2)
            case _: ...

app = App()
app.mainloop()
