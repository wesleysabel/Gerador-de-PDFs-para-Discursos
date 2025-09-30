import tkinter as tk
from tkinter import messagebox

def coletar_info(quantidade_discursantes, janela, resultado):

    def abrir_janela(indice):
        janela2 = tk.Toplevel()
        janela2.title(f"Discursante {indice+1}")
        janela2.geometry("400x300")


        label_nome = tk.Label(janela2, text="Nome:")
        label_nome.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        entry_nome = tk.Entry(janela2, width=30)
        entry_nome.grid(row=1, column=1, padx=20, pady=10)

        label_dia = tk.Label(janela2,text="Dia:")
        label_dia.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        entry_dia = tk.Entry(janela2, width=30)
        entry_dia.grid(row=2, column=1, padx=20, pady=5)

        label_ordem = tk.Label(janela2, text="Ordem:")
        label_ordem.grid(row=3, column=0, padx=10, pady=5, sticky="e")
        entry_ordem = tk.Entry(janela2, width=30)
        entry_ordem.grid(row=3, column=1, padx=20, pady=5)

        label_tema = tk.Label(janela2, text="Tema:")
        label_tema.grid(row=4, column=0, padx=10, pady=5, sticky="e")
        entry_tema = tk.Entry(janela2, width=30)
        entry_tema.grid(row=4, column=1, padx=20, pady=5)

        label_duracao = tk.Label(janela2, text="Duração:")
        label_duracao.grid(row=5, column=0, padx=10, pady=5, sticky="e")
        entry_duracao = tk.Entry(janela2, width=30)
        entry_duracao.grid(row=5, column=1, padx=20, pady=5)

        def salvar():
            resultado.append([entry_nome.get(), entry_dia.get(), entry_ordem.get(), entry_tema.get(), entry_duracao.get()])
            janela2.destroy()
            if indice + 1 < quantidade_discursantes:
                abrir_janela(indice+1)
            else:
                janela.quit()

        botao2 = tk.Button(janela2, text="Salvar", command=salvar)
        botao2.grid(row=7, column=1, padx=30, pady=10)

    abrir_janela(0)


def iniciar():
    # Criar Janela

    janela = tk.Tk()
    janela.title("Gerar Discursos")
    janela.geometry("270x100")


    # ---- Criar os Campos da Primeira Janela ----

    # Quantidade de discursos
    label_quant_discursantes = tk.Label(janela, text="Nº de Discursantes:")
    label_quant_discursantes.grid(row=1, column=0, padx=10, pady=5, sticky="e")
    entry_quant_discursantes = tk.Entry(janela, width=10)
    entry_quant_discursantes.grid(row=1, column=1, padx=20, pady=10)

    resultado = []

    def confirmar():
        quantidade = int(entry_quant_discursantes.get())
        janela.withdraw()
        coletar_info(quantidade, janela, resultado)



    # Botão de Enviar

    botao = tk.Button(janela, text="Confirmar", command=confirmar)
    botao.grid(row=7, column=1, padx=30, pady=10)


    # iniciar Loop da Janela
    janela.mainloop()
    return resultado










