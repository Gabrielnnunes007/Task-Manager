import sqlite3
from model.tarefa import Tarefa
class BancoDeDados:  
  def __init__(self, nome_banco="data/banco_de_dados.db"):
    self.nome_banco = nome_banco
    self._criar_tabela()
    
  def _conectar(self):
    return sqlite3.connect(self.nome_banco)
  
  def _criar_tabela(self):
    conector = self._conectar()
    cursor = conector.cursor()
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS tarefas (
                     id INTEGER PRIMARY KEY AUTOINCREMENT,
                     descricao TEXT NOT NULL,
                     prioridade TEXT NOT NULL
                   )
                   """)
    conector.commit()
    conector.close()
    
  def inserir(self, tarefa:Tarefa):
    conector = self._conectar()
    cursor = conector.cursor()
    cursor.execute("INSERT INTO tarefas (descricao, prioridade) VALUES (?,?)",(tarefa.descricao,tarefa.prioridade))
    conector.commit()
    conector.close()
    
  def listar(self):
    conector = self._conectar()
    cursor = conector.cursor()
    cursor.execute("SELECT * FROM tarefas")
    tarefas = cursor.fetchall()
    conector.close()
    return tarefas
  
  def listar_prioridade(self,prioridade):
    conector = self._conectar()
    cursor = conector.cursor()
    cursor.execute("SELECT * FROM tarefas WHERE prioridade = ?",(prioridade,))
    listar_prioridades = cursor.fetchall()
    conector.close()
    return listar_prioridades
  
  def deletar(self, id_tarefa):
    conector = self._conectar()
    cursor = conector.cursor()
    cursor.execute("DELETE from tarefas WHERE id = ?",(id_tarefa,))
    conector.commit()
    conector.close()
    