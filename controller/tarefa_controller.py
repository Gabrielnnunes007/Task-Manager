from model.tarefaModel import TarefaModel
from model.tarefa import Tarefa
class TarefaController:
  def __init__(self):
    self.tarefaModel = TarefaModel()
    self.prioridades = ['baixa','media','alta']
  
  def adicionar_tarefa(self,tarefa: Tarefa):
    while True:
      try:
        if not tarefa.descricao.lower(): 
          raise ValueError("O campo não pode ficar vazio!")
        
        if not tarefa.prioridade.lower():
          raise ValueError("O campo não pode ficar vazio!")
        
        if tarefa.prioridade.lower() not in self.prioridades:
          raise ValueError("Opção Inválida. Escolha entre baixa, média ou alta")   
        
        self.tarefaModel.salvar_tarefa(tarefa)
        break
      except ValueError as e:
        print(e)
        tarefa.descricao = input("Descreva a tarefa: ").lower()
        tarefa.prioridade = input("Selecione a prioridade: baixa, media ou alta ->").lower()
    print(20*'- -')
    
  def remover_tarefa(self,id_tarefa: int):
    while True:
      try:
        if not id_tarefa:
          raise ValueError("O campo não pode ficar vazio!")
        
        if not int(id_tarefa):
          raise ValueError("O id precisa ser um número inteiro")
        
        self.tarefaModel.deletar_tarefa(id_tarefa)
        break
      except ValueError as e:
        print(e)
        id_tarefa = int(input("Digite o id da tarefa a ser removida: "))

  def listar_tarefas(self):
    tarefas = self.tarefaModel.buscar_tarefas()
    for tarefa in tarefas:
      print(f"Id: {tarefa[0]}")
      print(f"Descrição: {tarefa[1]}")
      print(f"Prioridade: {tarefa[2]}")
      print(20*'- -')

  def listar_tarefas_por_prioridade(self, prioridade):
    while True:
      try:
        if not prioridade.lower():
          raise ValueError("O campo não pode ficar vazio!")
        
        if prioridade.lower() not in self.prioridades:
          raise ValueError("Opção Inválida. Escolha entre baixa, média ou alta")
        
        tarefas = self.tarefaModel.buscar_tarefas_por_prioridade(prioridade)
        for tarefa in tarefas:
          print(f"\nId: {tarefa[0]}")
          print(f"Descrição: {tarefa[1]}")
          print(f"Prioridade: {tarefa[2]}")
          print(20*'- -')
        break
      except ValueError as e:
        print(e)
        prioridade = input("Selecione a prioridade: baixa, media ou alta ->").lower()