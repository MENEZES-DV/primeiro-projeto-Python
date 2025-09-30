# Primeiro projeto pessoal
import time

while True:

    print("\n")
    print("~~~~ SEJA BEM VINDO AO GERENCIADOR DE TAREFAS ~~~~")

    print("\n")
    time.sleep(1)
    iniciar = int(input("DIGITE '1' PARA INICIALIZAR: "))
    time.sleep(1)

    while iniciar == 1:

        tarefas = []

        tarefas.append("Conferir e-mails")
        tarefas.append("Organizar agenda")
        tarefas.append("Atualizar relatórios")
        tarefas.append("Revisar projetos")
        tarefas.append("Preparar apresentação")
        tarefas.append("Contato com fornecedores")
        tarefas.append("Fazer backup")
        tarefas.append("Atualizar softwares")
        tarefas.append("Planejar dia seguinte")

        def add_tarefa():
            adicionar = input("DIGITE A TAREFA QUE DESEJA ADICIONAR: ")
            tarefas.append(adicionar)

            time.sleep(1)
            print("\n")
            print("*** ADICIONANDO TAREFA ***")
            time.sleep(2)
            print("*** TAREFA ADICIONADA ***")
            time.sleep(1)

        def listar_tarefas(): 
            j = 1
            print("*** LISTANDO SUAS TAREFAS ***")
            for i in range(len(tarefas)):
                print(f" {j} {tarefas[i]}")
                j += 1
                time.sleep(0.5)

        def marcar_como_concluida():
            listar_tarefas()
            concluida = int(input(" QUAL O DIGITO DA TAREFA QUE DESEJA MARCAR COMO CONCLUÍDA?: "))
            concluida -= 1
            aux = tarefas[concluida]
            if concluida < len(tarefas): 
                tarefas.append(f"{aux} / TAREFA CONCLUIDA")
                del tarefas[concluida]

                time.sleep(1)
                print("\n")
                print("*** MARCANDO TAREFA COMO CONCLUIDA ***")
                time.sleep(2)
                print("*** ALTERAÇÃO PARA CONCLUIDA FINALIZADA ***")
                time.sleep(1)

            else:
                print("*** ESTA TAREFA NÃO EXISTE ***")
                
        def remover_tarefa():
            listar_tarefas()
            remover = int(input(" QUAL O DIGITO DA TAREFA QUE DESEJA REMOVER?: "))
            remover -= 1 
            if remover < len(tarefas):
                del tarefas[remover]

                time.sleep(1)
                print("\n")
                print("*** REMOVENDO TAREFA ***")
                time.sleep(2)
                print("*** TAREFA REMOVIDA ***")
                time.sleep(1)
            else:
                time.sleep(1)
                print("\n")
                print("*** ESTA TAREFA NAO EXISTE ***")
                time.sleep(1)
                
        while True: #looping infinito, pois a condição para execução sempre sera verdadeira.
            funcoes = {
            "1" : add_tarefa,
            "2" : listar_tarefas,
            "3" : marcar_como_concluida,
            "4" : remover_tarefa,

        }
            print("\n")
            print (" ------Controle de tarefas------ \n 1-Adicionar tarefa. \n 2-Ver tarefas. \n 3-Marcar tarefa como concluida. \n 4-Remover tarefa. \n 5-Sair do programa.")
            menu = input(" Digite a operação que deseja executar: ")
            print("\n")

            if menu in funcoes:
                funcoes[menu]()

            elif menu == "5":
                iniciar = 0
                print("\n")
                print("*** FINALIZANDO O SISTEMA ***")
                time.sleep(2)
                print("*** SISTEMA FINALIZADO ***")
                time.sleep(2)
                break

            else:
                time.sleep(1)
                print("*** ESTA OPERAÇÃO NÃO EXISTE ***")
                time.sleep(2)