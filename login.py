import tkinter as tk
from tkinter import messagebox
from dashboard import abrir_dashboard

usuarios = {
    "vinicius": "1234",
    "user": "senha"
}

def autenticar(entry_usuario, entry_senha, janela_login):
    usuario = entry_usuario.get()
    senha = entry_senha.get()
    if usuario in usuarios and usuarios[usuario] == senha:
        janela_login.destroy()
        abrir_dashboard(usuario)
    else:
        messagebox.showerror("Erro", "Usuário ou senha incorretos!")

def tela_login():
    janela_login = tk.Tk()
    janela_login.attributes("-fullscreen", True)
    janela_login.configure(bg="black")
    janela_login.title("Tela de Login")

    tk.Label(janela_login, text="Usuário:", fg="white", bg="black", font=("Arial", 16)).place(x=600, y=300)
    entry_usuario = tk.Entry(janela_login, font=("Arial", 16))
    entry_usuario.place(x=700, y=300)

    tk.Label(janela_login, text="Senha:", fg="white", bg="black", font=("Arial", 16)).place(x=600, y=350)
    entry_senha = tk.Entry(janela_login, font=("Arial", 16), show="*")
    entry_senha.place(x=700, y=350)

    tk.Button(janela_login, text="Entrar", font=("Arial", 14), bg="#333", fg="white",
              command=lambda: autenticar(entry_usuario, entry_senha, janela_login)).place(x=750, y=420)

    janela_login.mainloop()
