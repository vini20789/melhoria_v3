import tkinter as tk
from tkinter import messagebox
import json
import os

ARQUIVO_CLIENTES = "clientes.json"

def validar_num(entry):
    texto = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, ''.join(filter(str.isdigit, texto))[:11])

def gerar_id(lista):
    return max([c["id"] for c in lista], default=0) + 1

def salvar(cliente, clientes, janela, novo=True):
    if not all(cliente.values()):
        messagebox.showerror("Erro", "Preencha todos os campos.")
        return

    if novo:
        cliente["id"] = gerar_id(clientes)
        clientes.append(cliente)
    else:
        for i, c in enumerate(clientes):
            if c["id"] == cliente["id"]:
                clientes[i] = cliente
                break

    with open(ARQUIVO_CLIENTES, "w", encoding="utf-8") as f:
        json.dump(clientes, f, ensure_ascii=False, indent=4)

    messagebox.showinfo("Sucesso", "Dados salvos com sucesso.")
    janela.destroy()

def criar_form(janela, cliente, clientes, novo):
    janela.configure(bg="black")
    labels = ["Nome", "CPF", "Email", "Telefone"]
    entries = {}

    for i, campo in enumerate(labels):
        tk.Label(janela, text=f"{campo}:", fg="white", bg="black").place(x=30, y=30 + i*40)
        e = tk.Entry(janela, width=30)
        e.place(x=130, y=30 + i*40)
        e.insert(0, cliente[campo.lower()] if campo.lower() in cliente else "")
        if campo in ["CPF", "Telefone"]:
            e.bind("<KeyRelease>", lambda ev, ent=e: validar_num(ent))
        entries[campo.lower()] = e

    tk.Button(janela, text="Salvar", bg="#333", fg="white",
              command=lambda: salvar({**cliente, **{k: v.get() for k, v in entries.items()}},
                                     clientes, janela, novo)).place(x=160, y=200)

def abrir_cadastro(master, tree):
    janela = tk.Toplevel(master)
    janela.title("Cadastro de Cliente")
    janela.geometry("400x280")
    if os.path.exists(ARQUIVO_CLIENTES):
        with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
            clientes = json.load(f)
    else:
        clientes = []
    criar_form(janela, {"nome": "", "cpf": "", "email": "", "telefone": ""}, clientes, novo=True)

def abrir_edicao(master, cliente_id):
    with open(ARQUIVO_CLIENTES, "r", encoding="utf-8") as f:
        clientes = json.load(f)
    cliente = next((c for c in clientes if c["id"] == cliente_id), None)
    if not cliente:
        messagebox.showerror("Erro", "Cliente não encontrado.")
        return

    janela = tk.Toplevel(master)
    janela.title("Editar Cliente")
    janela.geometry("400x280")
    criar_form(janela, cliente, clientes, novo=False)
    return janela
