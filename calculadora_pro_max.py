from tkinter import *

import tkinter as tk

# Cria a janela
janela = tk.Tk()

# Título da janela
janela.title("Calculadora Pro Max")

# Tamanho da janela
janela.geometry("350x400")

# Frame que ficará no centro da janela
frame = tk.Frame(janela)
frame.place(relx=0.5, rely=0.5, anchor="center")

expressao = ""

def clicar(valor):
    global expressao

    if valor == "=":
        try:
            conta = expressao.replace("x", "*")
            resultado = str(eval(conta))

            visor.delete(0, tk.END)
            visor.insert(tk.END, resultado)

            expressao = resultado

        except:
            visor.delete(0, tk.END)
            visor.insert(tk.END, "Erro")
            expressao = ""

    elif valor == "C":
        expressao = ""
        visor.delete(0, tk.END)
    
    else: 
        expressao += valor
        visor.delete(0, tk.END)
        visor.insert(tk.END, expressao)



# VISOR DA CALCULADORA
visor = tk.Entry(janela, font=("Arial", 20), justify="right")
visor.pack(fill="x", padx=10, pady=10)

# FRAME
frame = tk.Frame(janela)
frame.pack()


botoes = [
    ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
    ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("x", 1, 3),
    ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
    ("C", 3, 0), ("0", 3, 1), ("=", 3, 2), ("+", 3, 3)
]

for texto, linha, coluna in botoes:
    botao = tk.Button(
        frame,
        text=texto,
        width=8,
        height=3,
        font=("Arial", 12),
        command=lambda t=texto: clicar(t)
    )
    botao.grid(row=linha, column=coluna, padx=3, pady=3)

# Iniciar o loop principal da interface



           
            
# Mantém a janela aberta
janela.mainloop()
