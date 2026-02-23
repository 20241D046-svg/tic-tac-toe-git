import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe - Práctica Git")
        self.turno = "X"
        self.tablero = [""] * 9
        self.botones = []
        self.crear_interfaz()

    def crear_interfaz(self):
        # Crear la cuadrícula de 3x3
        for i in range(9):
            boton = tk.Button(self.root, text="", font=('Arial', 20),
                              width=5, height=2,
                              command=lambda i=i: self.marcar_casilla(i))
            boton.grid(row=i//3, column=i%3)
            self.botones.append(boton)

    def verificar_ganador(self):
        # Combinaciones ganadoras
        combinaciones = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8), # Horizontales
            (0, 3, 6), (1, 4, 7), (2, 5, 8), # Verticales
            (0, 4, 8), (2, 4, 6)             # Diagonales
        ]
        
        for a, b, c in combinaciones:
            if self.tablero[a] == self.tablero[b] == self.tablero[c] != "":
                return self.tablero[a]
        
        if "" not in self.tablero:
            return "Empate"
            
        return None

    def marcar_casilla(self, i):
        # Lógica de marcado
        if self.tablero[i] == "":
            self.tablero[i] = self.turno
            self.botones[i].config(text=self.turno)
            
            ganador = self.verificar_ganador()
            if ganador:
                if ganador == "Empate":
                    messagebox.showinfo("Fin del juego", "¡Es un empate!")
                else:
                    messagebox.showinfo("Fin del juego", f"¡El jugador {ganador} ha ganado!")
                self.reiniciar_juego()
            else:
                # Cambio de turno
                self.turno = "O" if self.turno == "X" else "X"

    def reiniciar_juego(self):
        self.turno = "X"
        self.tablero = [""] * 9
        for boton in self.botones:
            boton.config(text="")

if __name__ == "__main__":
    root = tk.Tk() # Se corrigió tk.Window() por tk.Tk()
    juego = TicTacToe(root)
    root.mainloop()
    
    