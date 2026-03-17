# Sistema educativo sobre redes

def mostrar_cabos():
    print("\n--- TIPOS DE CABOS DE REDE ---")
    print("1. UTP (Par trançado não blindado)")
    print("   - Mais comum")
    print("   - Usado em redes domésticas e empresas")
    
    print("\n2. STP (Par trançado blindado)")
    print("   - Possui proteção contra interferências")
    
    print("\n3. Fibra Óptica")
    print("   - Alta velocidade")
    print("   - Usa luz para transmitir dados")
    print("   - Mais cara, porém mais eficiente")

def mostrar_topologias():
    print("\n--- TIPOS DE TOPOLOGIAS DE REDE ---")
    print("1. Barramento")
    print("   - Todos os computadores conectados em um único cabo")
    
    print("\n2. Estrela")
    print("   - Todos conectados a um dispositivo central (switch)")
    print("   - Mais utilizada atualmente")
    
    print("\n3. Anel")
    print("   - Conectados em formato de círculo")
    
    print("\n4. Malha")
    print("   - Todos conectados entre si")
    print("   - Alta segurança, mas custo elevado")

def quiz():
    print("\n--- QUIZ DE REDES ---")
    
    pontos = 0
    
    print("\n1. Qual cabo é mais utilizado em redes comuns?")
    print("a) Fibra Óptica")
    print("b) UTP")
    print("c) STP")
    
    resposta = input("Resposta: ")
    
    if resposta.lower() == "b":
        print("Correto!")
        pontos += 1
    else:
        print("Errado! Resposta correta: UTP")
    
    print("\n2. Qual topologia usa um switch central?")
    print("a) Estrela")
    print("b) Barramento")
    print("c) Anel")
    
    resposta = input("Resposta: ")
    
    if resposta.lower() == "a":
        print("Correto!")
        pontos += 1
    else:
        print("Errado! Resposta correta: Estrela")
    
    print("\nPontuação final:", pontos, "/ 2")

def recomendacao():
    print("\n--- RECOMENDAÇÃO DE REDE ---")
    
    tipo = input("A rede é grande? (sim/nao): ")
    
    if tipo.lower() == "sim":
        print("Recomendação: Fibra Óptica + Topologia Estrela")
    else:
        print("Recomendação: Cabo UTP + Topologia Estrela")

# Menu principal
while True:
    print("\n===== SISTEMA DE REDES =====")
    print("1 - Ver tipos de cabos")
    print("2 - Ver topologias")
    print("3 - Fazer quiz")
    print("4 - Recomendação de rede")
    print("0 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        mostrar_cabos()
    
    elif opcao == "2":
        mostrar_topologias()
    
    elif opcao == "3":
        quiz()
    
    elif opcao == "4":
        recomendacao()
    
    elif opcao == "0":
        print("Encerrando o sistema...")
        break
    
    else:
        print("Opção inválida!")