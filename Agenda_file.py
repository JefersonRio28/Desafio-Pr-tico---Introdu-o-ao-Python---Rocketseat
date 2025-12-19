# -*- coding: utf-8 -*-

def adicionar_contato(nome_adicionado,numero_adicionado,email_adicionado,contato_favorito):
    
    if contato_favorito.casefold()=="1":
        contato_favorito=True
    
    novo_contato=[nome_adicionado,numero_adicionado,email_adicionado,contato_favorito]
    lista_de_contatos.append(novo_contato)
    print(f"O contato {nome_adicionado} foi adicionado com sucesso!")
    
    return lista_de_contatos

def imprimir_lista_de_contatos(lista_de_contatos):
    
    if len(lista_de_contatos)==0:
        print("\nNão há contatos na lista no momento!")
    else:
        for indice,contato in enumerate(lista_de_contatos,start=1):
            nome=contato[0]
            numero=contato[1]
            email=contato[2]
            
            if contato[3]==True:
                favorito="✓"
                
            else:
                favorito=" "
            
            print(f"\n{indice} - Nome:{nome} - Número:{numero} - E-mail:{email} - [{favorito}]Favorito")
    
    return

def editar_contato(lista_de_contatos,contato_a_ser_editado):
    while True:
        
        try:
            selecao=int(input("\nO que desejar editar: 1- Nome; 2 - Telefone; 3 - E-mail; 4 - Favorito"))
            
            if selecao>4 or selecao<0:
                print("Opção digitada inválida!")
                continue
            
            if selecao == 1:
                nome=input("Digite o novo nome:");
                lista_de_contatos[contato_a_ser_editado-1][0]=nome
                print("Contato editado com sucesso!")
            elif selecao == 2:
                numero=input("Digite o novo numero:");
                lista_de_contatos[contato_a_ser_editado-1][1]=numero
                print("Contato editado com sucesso!")
            elif selecao == 3:
                email=input("Digite o novo e-mail:");
                lista_de_contatos[contato_a_ser_editado-1][2]=email
                print("Contato editado com sucesso!")
            elif selecao == 4:
                while True:
                    try:
                        favorito=int(input("Deseja adicionar como favorito? 1 - sim; 2 - nao:"))
                        if favorito>2 or favorito<1:
                            print("Opção digitada inválida!")
                            continue
                        if favorito==1:
                            favorito=True
                        lista_de_contatos[contato_a_ser_editado-1][3]=favorito
                        print("Contato editado com sucesso!")
                        
                    except ValueError:
                        print("\nErro: Entrada inválida. Por favor, digite apenas números.\n")
                        continue
            else:
                print("Opção inválida!")
                break
            continuacao=input("Deseja continuar a ediçao: 1 - Sim; 2 - Não")
            if continuacao=="2":
                break
            
        except ValueError:
            print("\nErro: Entrada inválida. Por favor, digite apenas números.\n")
            continue
        
    return

def marcar_desmarcar_favorito(lista_de_contatos,marcar_desmarcar_contato):
    
    if lista_de_contatos[marcar_desmarcar_contato-1][3]==True:
        lista_de_contatos[marcar_desmarcar_contato-1][3]=False
        favorito="desmarcado"
    else:
        lista_de_contatos[marcar_desmarcar_contato-1][3]=True
        favorito="marcado"
        
        print(f"\nO contato - {lista_de_contatos[marcar_desmarcar_contato-1][0]} foi {favorito} como favorito")
    
    return

def remover_contato(lista_de_contatos,contato_a_ser_deletado):
    
    lista_de_contatos.pop(contato_a_ser_deletado-1)
    print("\nContato deletado com sucesso!")
    
    return

lista_de_contatos=[]

while True:
    print("\n")
    print("Lista de contatos")
    print("1 - Adicionar novo contato")
    print("2 - Lista de contatos")
    print("3 - Editar contatos existentes")
    print("4 - Marcar/Desmarcar favoritos")
    print("5 - Apagar contato")
    print("6 - Encerrar")
    print("\n")
    
    try:
        
        opcao=int(input("\nDigite a opção desejada:\n"))
        
        if opcao<0:
            print("Opção digitada inválida!")
            continue
        
        if opcao == 1:
            nome_adicionado=input("Nome do contato:")
            numero_adicionado=input("Número do contato:")
            email_adicionado=input("Endereço de e-mail:")
            contato_favorito=input("Contato favorito - 1 - sim; 2 - nao:")
            adicionar_contato(nome_adicionado,numero_adicionado,email_adicionado,contato_favorito)
        elif opcao == 2:
            imprimir_lista_de_contatos(lista_de_contatos)
        elif opcao == 3:
            imprimir_lista_de_contatos(lista_de_contatos)
            
            if len(lista_de_contatos)!=0:
                while True:
                    try:
                        contato_a_ser_editado=int(input("Qual contato deseja editar?"))
                        if contato_a_ser_editado<1:
                            print("Número de contato inválido!")
                            continue
                    
                        editar_contato(lista_de_contatos,contato_a_ser_editado)
                        
                    except ValueError:
                        print("\nErro: Entrada inválida. Por favor, digite apenas números.\n")
                        continue
                
        elif opcao == 4:
            imprimir_lista_de_contatos(lista_de_contatos)
            if len(lista_de_contatos)!=0:
                while True:
                    try:
                        marcar_desmarcar_contato = int(input("\nQual contato deseja marcar/desmarcar como favorito:\n"))
                        if marcar_desmarcar_contato<1:
                            print("Número de contato inválido!")
                            continue
                            
                        marcar_desmarcar_favorito(lista_de_contatos,marcar_desmarcar_contato)
                            
                    except ValueError:
                        print("\nErro: Entrada inválida. Por favor, digite apenas números.\n")
                        continue
                
        elif opcao == 5:
            imprimir_lista_de_contatos(lista_de_contatos)
            if len(lista_de_contatos)!=0:
                while True:
                    try:
                        contato_a_ser_deletado=int(input("\nQual contato deseja deletar:"))
                        if contato_a_ser_deletado<1:
                            print("Número de contato inválido!")
                            continue
                            
                        remover_contato(lista_de_contatos,contato_a_ser_deletado)
                            
                    except ValueError:
                        print("\nErro: Entrada inválida. Por favor, digite apenas números.\n")
                        continue
                
        else:
            break
    
    except ValueError:
        print("\nErro: Entrada inválida. Por favor, digite apenas números.\n")
        continue
