
#Criando a fila
fila = []

while True:
    #Menu do atendente
    print("================ SELECIONE UMA OPÇÃO ==================")
    print("1 - ADICIONAR NA FILA")
    print("2 - LISTAR FILA")
    print("3 - CHAMAR PRÓXIMO DA FILA")
    print("4 - SAIR")
    print("=======================================================")


    #Criar Input
    #Validar para que só aceite números if não for número repete
    while True:

        option = input("DIGITE A OPÇÃO ESCOLHIDA: ")
        # SE option for 0-9 = Se .isdigt retornar true if se false else
        if option.isdigit():
            option = int(option)
            break
        else:
            print("\n")
            print("++++++++++++++ Entrada inválida! Tente novamente ++++++++++++++")
            print("\n")


    #Iniciando as verificações
    if option == 1:
        print("=======================================================")        
        print("ADICIONAR PESSOA A FILA")
        print("=======================================================")
        nome = input("Informe o nome completo: ")
        fila.append(nome)
        print("=======================================================")
        print("ADICIONADO NA FILA COM SUCESSO")
        print("=======================================================")
    elif option == 2:
        print("LISTAR FILA")
        print("=======================================================")
        listar = len(fila)
        print(f"Sua fila atual tem {listar} pessoas para serem atendidas")

        for p_fila in range(len(fila)):
            print(f"{p_fila + 1} - {fila[p_fila]}")

        print("=======================================================")
    elif option == 3:
        print("CHAMAR PRÓXIMO DA LISTA")
        print("=======================================================")
        if len(fila) == 0:
            print("NÃO EXISTEM MAIS PESSOAS NA FILA")
        else:
            chamar = fila.pop(0)
            print(f"Chamando: {chamar}")
        
        print("=======================================================")
    elif option == 4:

        if len(fila) > 0:
            print(f"EXISTEM {len(fila)} PESSOAS NA FILA QUE NÃO FORAM ATENDINDAS, DESEJA ENCERRAR MESMO ASSIM?")
            print("1 - CONTINUAR")
            print("2 - SAIR MESMO ASSIM")

            while True:
                option_2 = input("DIGITE A OPÇÃO ESCOLHIDA: ")
                # SE option for 0-9 = Se .isdigt retornar true if se false else
                if option_2.isdigit():
                    option_2 = int(option_2)
                else:
                    print("++++++++++++++ Entrada inválida! Tente novamente ++++++++++++++")

                if option_2 == 1:
                    print("Continuar atendimento")
                    break
                elif option_2 == 2:
                    print("ATÉ MAIS")
                    exit()
                
        

                 

                    

            






    





