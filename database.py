import mysql.connector
from mysql.connector import Error
from logger import Logger
from tkinter import messagebox

class DatabaseManager:
    def __init__(self, host="localhost", user="root", password="preencher", database="tkinterdb"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.logger = Logger()

    def connect(self):
        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            return conn
        except Error as e:
            self.logger.log_error(str(e))
            messagebox.showerror("Erro de Conexão", f"Não foi possível conectar ao MySQL:\n{e}")
            return None

    def validate_user(self, username, senha):
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM usuarios WHERE username=%s AND senha=%s", (username, senha))
                return cursor.fetchone() is not None
            except Error as e:
                self.logger.log_error(str(e))
                messagebox.showerror("Erro no Banco de Dados", str(e))
            finally:
                conn.close()
        return False

    def create(self, nome, preco):
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO produtos (nome, preco) VALUES (%s, %s)", (nome, preco))
                conn.commit()
            except Error as e:
                self.logger.log_error(str(e))
                messagebox.showerror("Erro no Banco de Dados", str(e))
            finally:
                conn.close()

    def read(self):
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM produtos")
                return cursor.fetchall()
            except Error as e:
                self.logger.log_error(str(e))
                messagebox.showerror("Erro no Banco de Dados", str(e))
            finally:
                conn.close()
        return []

    def update(self, id_produto, nome, preco):
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("UPDATE produtos SET nome=%s, preco=%s WHERE id=%s", (nome, preco, id_produto))
                conn.commit()
            except Error as e:
                self.logger.log_error(str(e))
                messagebox.showerror("Erro no Banco de Dados", str(e))
            finally:
                conn.close()

    def delete(self, id_produto):
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM produtos WHERE id=%s", (id_produto,))
                conn.commit()
            except Error as e:
                self.logger.log_error(str(e))
                messagebox.showerror("Erro no Banco de Dados", str(e))
            finally:
                conn.close()
