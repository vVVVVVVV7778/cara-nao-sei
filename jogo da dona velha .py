import tkinter as tk
from tkinter import messagebox

class JogoDaVelha:
    def __init__(self, root):
        self.root = root
        self.root.title("Jogo da Velha")

        self.jogador = "X"
        self.tabuleiro = [""] * 9

        self.botoes = []

        for i in range(9):
            botao = tk.Button(
                root,
                text="",
                font=("Arial", 24),
                width=5,
                height=2,
                command=lambda i=i: self.jogar(i)
            )

            botao.grid(row=i // 3, column=i % 3)
            self.botoes.append(botao)

        reiniciar = tk.Button(
            root,
            text="Reiniciar",
            font=("Arial", 14),
            command=self.reiniciar
        )

        reiniciar.grid(row=3, column=0, columnspan=3, sticky="nsew")

    def jogar(self, posicao):
        if self.tabuleiro[posicao] == "":
            self.tabuleiro[posicao] = self.jogador
            self.botoes[posicao]["text"] = self.jogador

            if self.verificar_vencedor():
                messagebox.showinfo(
                    "Fim de jogo",
                    f"Jogador {self.jogador} venceu!"
                )
                self.reiniciar()
                return

            if "" not in self.tabuleiro:
                messagebox.showinfo(
                    "Fim de jogo",
                    "Empate!"
                )
                self.reiniciar()
                return

            self.jogador = "O" if self.jogador == "X" else "X"

    def verificar_vencedor(self):
        combinacoes = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]

        for a, b, c in combinacoes:
            if (
                self.tabuleiro[a] != "" and
                self.tabuleiro[a] == self.tabuleiro[b] == self.tabuleiro[c]
            ):
                return True

        return False

    def reiniciar(self):
        self.jogador = "X"
        self.tabuleiro = [""] * 9

        for botao in self.botoes:
            botao.config(text="")

root = tk.Tk()
JogoDaVelha(root)
root.mainloop()