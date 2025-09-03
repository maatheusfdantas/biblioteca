import tkinter as tk
from tkinter import ttk, messagebox
import datetime

#Classes simples

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

class Membro:
    def __init__(self, nome):
        self.nome = nome
        self.livros = []

class Emprestimo:
    def __init__(self, membro, livro):
        self.membro = membro
        self.livro = livro
        self.data = datetime.date.today()
        self.devolvido = False

class Biblioteca:
    def __init__(self):
        self.livros = []
        self.membros = []
        self.emprestimos = []

    def cadastrar_livro(self, titulo, autor):
        self.livros.append(Livro(titulo, autor))

    def cadastrar_membro(self, nome):
        self.membros.append(Membro(nome))

    def emprestar(self, nome_membro, titulo_livro):
        membro = next((m for m in self.membros if m.nome == nome_membro), None)
        livro = next((l for l in self.livros if l.titulo == titulo_livro), None)

        if not membro or not livro:
            return "Membro ou livro não encontrado."
        if not livro.disponivel:
            return "Livro indisponível."

        livro.disponivel = False
        membro.livros.append(livro)
        self.emprestimos.append(Emprestimo(membro, livro))
        return "Empréstimo realizado!"

    def devolver(self, nome_membro, titulo_livro):
        for e in self.emprestimos:
            if e.membro.nome == nome_membro and e.livro.titulo == titulo_livro and not e.devolvido:
                e.devolvido = True
                e.livro.disponivel = True
                e.membro.livros.remove(e.livro)
                return "Devolução realizada!"
        return "Empréstimo não encontrado."

#Interface

class Programa:
    def __init__(self, root):
        self.bib = Biblioteca()
        self.root = root
        root.title("Biblioteca Simples com Abas")
        root.geometry("500x400")

        notebook = ttk.Notebook(root)
        notebook.pack(expand=True, fill="both")


        self.frame_cadastro = tk.Frame(notebook)
        notebook.add(self.frame_cadastro, text="Cadastro")


        self.frame_operacoes = tk.Frame(notebook)
        notebook.add(self.frame_operacoes, text="Operações")

        self.montar_cadastro()
        self.montar_operacoes()

    def montar_cadastro(self):
        tk.Label(self.frame_cadastro, text="Cadastro de Membro", font=("Arial", 12, "bold")).pack(pady=5)
        self.entry_nome = tk.Entry(self.frame_cadastro)
        self.entry_nome.pack()
        tk.Button(self.frame_cadastro, text="Cadastrar Membro", command=self.cadastrar_membro).pack(pady=5)

        tk.Label(self.frame_cadastro, text="Cadastro de Livro", font=("Arial", 12, "bold")).pack(pady=5)
        self.entry_titulo = tk.Entry(self.frame_cadastro)
        self.entry_titulo.pack()
        self.entry_autor = tk.Entry(self.frame_cadastro)
        self.entry_autor.pack()
        tk.Button(self.frame_cadastro, text="Cadastrar Livro", command=self.cadastrar_livro).pack(pady=5)

    def montar_operacoes(self):
        tk.Label(self.frame_operacoes, text="Operações", font=("Arial", 12, "bold")).pack(pady=5)

        tk.Label(self.frame_operacoes, text="Nome do Membro:").pack()
        self.entry_nome_op = tk.Entry(self.frame_operacoes)
        self.entry_nome_op.pack()

        tk.Label(self.frame_operacoes, text="Título do Livro:").pack()
        self.entry_titulo_op = tk.Entry(self.frame_operacoes)
        self.entry_titulo_op.pack()

        tk.Button(self.frame_operacoes, text="Emprestar", command=self.emprestar).pack(pady=2)
        tk.Button(self.frame_operacoes, text="Devolver", command=self.devolver).pack(pady=2)
        tk.Button(self.frame_operacoes, text="Ver Histórico", command=self.ver_historico).pack(pady=5)

        self.log = tk.Listbox(self.frame_operacoes, width=60, height=10)
        self.log.pack(pady=10)

    # Funções ligadas aos botões

    def cadastrar_membro(self):
        nome = self.entry_nome.get()
        if nome:
            self.bib.cadastrar_membro(nome)
            messagebox.showinfo("OK", f"Membro {nome} cadastrado.")
            self.entry_nome.delete(0, tk.END)
        else:
            messagebox.showerror("Erro", "Digite o nome.")

    def cadastrar_livro(self):
        titulo = self.entry_titulo.get()
        autor = self.entry_autor.get()
        if titulo and autor:
            self.bib.cadastrar_livro(titulo, autor)
            messagebox.showinfo("OK", f"Livro '{titulo}' cadastrado.")
            self.entry_titulo.delete(0, tk.END)
            self.entry_autor.delete(0, tk.END)
        else:
            messagebox.showerror("Erro", "Digite título e autor.")

    def emprestar(self):
        msg = self.bib.emprestar(self.entry_nome_op.get(), self.entry_titulo_op.get())
        messagebox.showinfo("Resultado", msg)

    def devolver(self):
        msg = self.bib.devolver(self.entry_nome_op.get(), self.entry_titulo_op.get())
        messagebox.showinfo("Resultado", msg)

    def ver_historico(self):
        self.log.delete(0, tk.END)
        for e in self.bib.emprestimos:
            status = "Devolvido" if e.devolvido else "Emprestado"
            self.log.insert(tk.END, f"{e.livro.titulo} - {e.membro.nome} ({status})")

# iniciar
root = tk.Tk()
programa = Programa(root)
root.mainloop()
