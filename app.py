import tkinter as tk #biblioteca para botoes
from tkinter import ttk, messagebox, scrolledtext #alertas e scrollbar
from database import criar_tabela, salvar_partida, listar_partidas #funcoes do arquivo

#atualizar o campo de histórico
def atualizar_historico():
    historico_text.config(state='normal') #libera o historico
    historico_text.delete(1.0, tk.END)
    partidas = listar_partidas()
    if not partidas:
        historico_text.insert(tk.END, "Nenhuma partida salva ainda.\n", "label")
    else:
        for partida in partidas:
            #designando as cores para cada palavra
            historico_text.insert(tk.END, "Herói: ", "label") 
            historico_text.insert(tk.END, partida[1], "heroi")
            historico_text.insert(tk.END, " | ", "sep")
            historico_text.insert(tk.END, "Resultado: ", "label")
            historico_text.insert(tk.END, partida[2], "resultado")
            historico_text.insert(tk.END, " | ", "sep")
            historico_text.insert(tk.END, "Data: ", "label")
            historico_text.insert(tk.END, partida[3], "data")
            historico_text.insert(tk.END, "\n")
            historico_text.insert(tk.END, "-" * 50 + "\n", "sep")
    historico_text.config(state='disabled') #tranca o historico novamente

def on_salvar():
    heroi = entry_agente.get().strip()
    resultado = entry_resultado.get().strip()
    if not heroi or not resultado:
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return
    try:
        salvar_partida(heroi, resultado)
        entry_agente.delete(0, tk.END)
        entry_resultado.delete(0, tk.END)
        atualizar_historico()
        messagebox.showinfo("Sucesso", "Partida salva com sucesso!")
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao salvar partida: {e}")

#janela
root = tk.Tk()
root.title("Gerenciador de Partidas")
root.configure(bg="#000000")

criar_tabela()

#fontes
fonte_labels = ("Segoe UI", 10, "bold")
fonte_inputs = ("Segoe UI", 10)


style = ttk.Style()
style.theme_use("default")
style.configure("TLabel", background="#000000", foreground="#ffffff", font=("Segoe UI", 10, "bold"))
style.configure(
    "TButton",
    background="#0e639c",
    foreground="#ffffff",
    font=("Segoe UI", 10, "bold"),
    borderwidth=0,
    focuscolor="none")
style.map(
    "TButton",
    background=[("active", "#1177bb")],
    foreground=[("active", "#ffffff")],
)
style.configure(
    "TEntry",
    fieldbackground="#000000",
    foreground="#ffffff",
    insertcolor="#ffffff",
    borderwidth=1,
    relief="solid",
)

# inicio 
label_agente = ttk.Label(root, text="Agente (Herói):")
label_agente.grid(row=0, column=0, padx=15, pady=(20, 5), sticky='w')

entry_agente = ttk.Entry(root, width=35)
entry_agente.grid(row=1, column=0, padx=15, pady=5, sticky='we')

label_resultado = ttk.Label(root, text="Resultado:")
label_resultado.grid(row=2, column=0, padx=15, pady=(15, 5), sticky='w')

entry_resultado = ttk.Entry(root, width=35)
entry_resultado.grid(row=3, column=0, padx=15, pady=5, sticky='we')

btn_salvar = ttk.Button(root, text="Salvar Partida", command=on_salvar)
btn_salvar.grid(row=4, column=0, padx=15, pady=25)

#historico
label_historico = ttk.Label(root, text="Histórico de Partidas:")
label_historico.grid(row=5, column=0, padx=15, pady=(10, 5), sticky='w')

historico_text = tk.Text(
    root,
    wrap=tk.WORD,
    bg="#000000",
    fg="#ffffff",
    insertbackground="#ffffff",
    font=("Consolas", 10),
    bd=0,
    relief="flat",
    height=12,
    highlightthickness=1,
    highlightbackground="#6fc3df",
    highlightcolor="#f38518",
    selectbackground="#008000",
    selectforeground="#ffffff",
)
historico_text.tag_configure("label", foreground="#1aebff")
historico_text.tag_configure("heroi", foreground="#fc6a67")
historico_text.tag_configure("resultado", foreground="#dcdcaa")
historico_text.tag_configure("data", foreground="#3dc9b0")
historico_text.tag_configure("sep", foreground="#638f0e")
historico_text.grid(row=6, column=0, padx=15, pady=(0, 20), sticky='nsew')

# Permitir que o campo de texto expanda com a janela
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

# Preencher o histórico inicial
atualizar_historico()

root.mainloop()
