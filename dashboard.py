import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from cadastro import abrir_cadastro, abrir_edicao

ARQUIVO_CLIENTES = "clientes.json"

def carregar_clientes(tree):
    tree.delete(*tree.get_children())
    if os.path.exists(ARQUIVO_CLIENTES):
        with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
            clientes = json.load(f)
            for c in clientes:
                tree.insert("", "end", values=(c["id"], c["nome"], c["cpf"], c["email"], c["telefone"]))

def excluir_cliente(tree):
    selecionado = tree.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Selecione um cliente.")
        return
    item = tree.item(selecionado)
    cliente_id = item["values"][0]

    confirmar = messagebox.askyesno("Confirmar", f"Deseja excluir o cliente ID {cliente_id}?")
    if confirmar:
        with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
            clientes = json.load(f)
        clientes = [c for c in clientes if c["id"] != cliente_id]
        with open(ARQUIVO_CLIENTES, "w", encoding="utf-8") as f:
            json.dump(clientes, f, ensure_ascii=False, indent=4)
        carregar_clientes(tree)
        messagebox.showinfo("Sucesso", "Cliente excluído.")

def editar_cliente(tree, master):
    selecionado = tree.selection()
    if not selecionado:
        messagebox.showwarning("Aviso", "Selecione um cliente.")
        return
    cliente_id = tree.item(selecionado)["values"][0]
    janela = abrir_edicao(master, cliente_id)
    master.wait_window(janela)
    carregar_clientes(tree)

def abrir_dashboard(usuario):
    janela = tk.Tk()
    janela.attributes("-fullscreen", True)
    janela.configure(bg="black")
    janela.title("Painel de Clientes")

    tk.Label(janela, text=f"Bem-vindo, {usuario}!", fg="white", bg="black", font=("Arial", 18)).pack(pady=10)

    colunas = ("id", "nome", "cpf", "email", "telefone")
    tree = ttk.Treeview(janela, columns=colunas, show="headings", height=20)

    for col in colunas:
        tree.heading(col, text=col.upper())
        tree.column(col, anchor=tk.CENTER, width=200)

    style = ttk.Style(janela)
    style.configure("Treeview", font=("Arial", 12), rowheight=30, background="white", fieldbackground="black", foreground="black")
    style.configure("Treeview.Heading", font=("Arial", 13, "bold"), background="#222", foreground="black")

    tree.pack(pady=20)

    frame = tk.Frame(janela, bg="black")
    frame.pack()

    tk.Button(frame, text="Adicionar", command=lambda: abrir_cadastro(janela, tree),
              bg="#444", fg="white", font=("Arial", 12), width=12).pack(side=tk.LEFT, padx=10)
    tk.Button(frame, text="Editar", command=lambda: editar_cliente(tree, janela),
              bg="#666", fg="white", font=("Arial", 12), width=12).pack(side=tk.LEFT, padx=10)
    tk.Button(frame, text="Excluir", command=lambda: excluir_cliente(tree),
              bg="#a00", fg="white", font=("Arial", 12), width=12).pack(side=tk.LEFT, padx=10)

    carregar_clientes(tree)
    janela.mainloop()
    