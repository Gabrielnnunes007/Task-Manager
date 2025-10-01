from controller.tarefa_controller import TarefaController
from model.tarefa import Tarefa
class Principal:
  def __init__(self):
    self.tarefaController = TarefaController()
    
  def menu(self):
    opcoes = ['1','2','3','4']
    while True:
      try:
        print("Bem Vindo ao gerenciador de tafefas\n")
        print("Selecione a opção desejada: ")
        opcao = input("1 - Adicionar Tarefa\n" + 
                "2 - Remover tarefa\n" +
                "3 - Listar tarefas\n" +
                "4 - Listar tarefas por prioridade\n" +
                "5 - Sair\n" +
                "Escolha uma opção: ")
        print()
        if opcao not in opcoes:
          raise Exception("Opção Inválida. Digite entre 1 - 4")
      except Exception as e:
        print(e)
      
      if opcao == '1':
        print("MENU ADICIONAR TAREFA\n")
        tarefa = Tarefa(
          descricao = input("Descreva a tarefa: "),
          prioridade = input("Selecione a prioridade: baixa, media ou alta -> ")
                      )
        self.tarefaController.adicionar_tarefa(tarefa)
      elif opcao == '2':
        id_tarefa = int(input("Digite o id da tarefa a ser removida: "))
        self.tarefaController.remover_tarefa(id_tarefa)
      elif opcao == '3':
        self.tarefaController.listar_tarefas()
      elif opcao == '4':
        prioridade = input("Selecione a prioridade: baixa, media ou alta -> ")
        self.tarefaController.listar_tarefas_por_prioridade(prioridade)
      elif opcao == '5':
        print("Encerrando programa!!!")
        break
      else:
        print("Opção Inválida. Tente novamente: ")