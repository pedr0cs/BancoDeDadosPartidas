import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from database import criar_tabela, salvar_partida, listar_partidas

#função para atualizar o campo de histórico
def atualizar_historico():
    historico_text.config(state='normal')
    historico_text.delete(1.0, tk.END)
    partidas = obter_partidas()
    if not partidas:
        historico_text.insert(tk.END, "Nenhuma partida salva ainda.\n", "label")
    else:
        for partida in partidas:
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
    historico_text.config(state='disabled')

#função para obter partidas
def obter_partidas():
    #imprime a lista de partidas
    #conecta ao banco de dados
    import sqlite3
    conexao = sqlite3.connect("partidas.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM historico ORDER BY data DESC")
    partidas = cursor.fetchall()
    conexao.close()
    return partidas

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
root.configure(bg="#1e1e1e") # Fundo escuro igual VS Code

criar_tabela()

#fontes
fonte_labels = ("Segoe UI", 10, "bold")
fonte_inputs = ("Segoe UI", 10)


style = ttk.Style()
style.theme_use("default")
style.configure("TLabel", background="#1e1e1e", foreground="#d4d4d4", font=("Segoe UI", 10, "bold"))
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
    foreground=[("active", "#ffffff")]
)
style.configure(
    "TEntry", 
    fieldbackground="#3c3c3c", 
    foreground="#ce9178",
    insertcolor="#d4d4d4",
    borderwidth=1,
    relief="solid"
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
    bg="#1e1e1e",
    fg="#d4d4d4",
    insertbackground="#d4d4d4",
    font=("Consolas", 10), 
    bd=1, 
    relief="solid",
    height=12,
    highlightthickness=1,
    highlightbackground="#3c3c3c",
    highlightcolor="#3c3c3c",
)
historico_text.tag_configure("label", foreground="#569cd6")
historico_text.tag_configure("heroi", foreground="#ce9178")
historico_text.tag_configure("resultado", foreground="#dcdcaa")
historico_text.tag_configure("data", foreground="#9cdcfe")
historico_text.tag_configure("sep", foreground="#505050")
historico_text.grid(row=6, column=0, padx=15, pady=(0, 20), sticky='nsew')

# Permitir que o campo de texto expanda com a janela
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

# Preencher o histórico inicial
atualizar_historico()

root.mainloop()