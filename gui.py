import tkinter as tk
from tkinter import ttk, messagebox
from database import DatabaseManager
import matplotlib.pyplot as plt

class AppGUI:
    def __init__(self):
        self.db = DatabaseManager()
        self.root = tk.Tk()
        self.root.title("Login")
        self.root.geometry("300x200")

        tk.Label(self.root, text="Usuário").pack()
        self.entry_user = tk.Entry(self.root)
        self.entry_user.pack()

        tk.Label(self.root, text="Senha").pack()
        self.entry_pass = tk.Entry(self.root, show="*")
        self.entry_pass.pack()

        tk.Button(self.root, text="Login", command=self.login).pack()

    def login(self):
        user = self.entry_user.get()
        password = self.entry_pass.get()
        if self.db.validate_user(user, password):
            self.open_main_window()
        else:
            messagebox.showerror("Erro", "Credenciais inválidas")

    def open_main_window(self):
        self.root.destroy()
        self.main = tk.Tk()
        self.main.title("Sistema de Produtos")
        self.main.geometry("600x400")

        tk.Label(self.main, text="Nome").grid(row=0, column=0)
        self.entry_nome = tk.Entry(self.main)
        self.entry_nome.grid(row=0, column=1)

        tk.Label(self.main, text="Preço").grid(row=1, column=0)
        self.entry_preco = tk.Entry(self.main)
        self.entry_preco.grid(row=1, column=1)

        tk.Button(self.main, text="Adicionar", command=self.add).grid(row=2, column=0)
        tk.Button(self.main, text="Atualizar", command=self.update).grid(row=2, column=1)
        tk.Button(self.main, text="Excluir", command=self.delete).grid(row=2, column=2)
        tk.Button(self.main, text="Gráfico", command=self.show_graph).grid(row=2, column=3)

        self.tree = ttk.Treeview(self.main, columns=("ID", "Nome", "Preço"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nome", text="Nome")
        self.tree.heading("Preço", text="Preço")
        self.tree.grid(row=3, column=0, columnspan=4, sticky="nsew")

        self.load_data()
        self.main.mainloop()

    def load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for r in self.db.read():
            self.tree.insert("", "end", values=r)

    def add(self):
        nome = self.entry_nome.get()
        preco = self.entry_preco.get()
        if nome and preco:
            self.db.create(nome, preco)
            self.load_data()

    def update(self):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            id_produto = item["values"][0]
            nome = self.entry_nome.get()
            preco = self.entry_preco.get()
            self.db.update(id_produto, nome, preco)
            self.load_data()

    def delete(self):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            id_produto = item["values"][0]
            self.db.delete(id_produto)
            self.load_data()

    def show_graph(self):
        data = self.db.read()
        if data:
            nomes = [row[1] for row in data]
            precos = [float(row[2]) for row in data]
            plt.bar(nomes, precos)
            plt.xlabel("Produtos")
            plt.ylabel("Preço")
            plt.title("Gráfico de Produtos")
            plt.show()

    def run(self):
        self.root.mainloop()
