from data.banco_de_dados import BancoDeDados
from .tarefa import Tarefa

class TarefaModel:
  def __init__(self):
    self.banco_de_dados = BancoDeDados()
    self.banco_de_dados._conectar()
    self.banco_de_dados._criar_tabela()

  def salvar_tarefa(self, tarefa:Tarefa):
    try:
      self.banco_de_dados.inserir(tarefa)
      print("\nTarefa Salva com sucesso!")
    except Exception as e:
      print(f"Erro ao salvar tarefa: {e}")

  def deletar_tarefa(self,id_tarefa):
    try:
      self.banco_de_dados.deletar(id_tarefa)
      print("Tarefa removida com sucesso!")
    except Exception:
      print("Tarefa não encontrada com esse id")  
      
  def buscar_tarefas(self):
    try:
        tarefas = self.banco_de_dados.listar()
        if not tarefas:
          raise Exception("Não há tarefas!")
        return tarefas
    except Exception as e: 
      print(e)
      return []
    
  def buscar_tarefas_por_prioridade(self, prioridade):
    try:
      tarefas_por_prioridade = self.banco_de_dados.listar_prioridade(prioridade)
      if not tarefas_por_prioridade:
        raise Exception("Não há tarefas com esta prioridade!\n")
      return tarefas_por_prioridade
    except Exception as e: 
      print(e)
      return []


  
