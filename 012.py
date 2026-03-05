# Programa 1 - Verificar se pode tirar habilitação

idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Você pode tirar a carteira de motorista.")
else:
    print("Você ainda não pode tirar a carteira de motorista.")

_________________________________________________________________________

# Programa 2 - Comparar dois números

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

if num1 == num2:
    print("Os números são iguais.")
else:
    print("Os números são diferentes.")

_________________________________________________________________________

# Programa 3 - Verificar aprovação do aluno

nota = float(input("Digite a nota do aluno: "))

if nota >= 6:
    print("Aluno aprovado.")
else:
    print("Aluno reprovado.")

_________________________________________________________________________

# Programa 1 - Verificar se pode entrar na montanha-russa

altura = float(input("Digite sua altura em metros: "))
idade = int(input("Digite sua idade: "))

if altura > 1.40 and idade >= 12:
    print("Você pode entrar na montanha-russa.")
else:
    print("Você não pode entrar na montanha-russa.")

_________________________________________________________________________

# Programa 2 - Verificar desconto

valor = float(input("Digite o valor da compra: "))
vip = input("Você é cliente VIP? (s/n): ")

if valor > 200 or vip == "s":
    print("Você ganhou desconto!")
else:
    print("Você não ganhou desconto.")
_________________________________________________________________________

# Programa 3 - Verificar acesso ao sistema

senha = input("Digite a senha: ")

if not senha == "1234":
    print("Acesso negado.")
else:
    print("Acesso permitido.")

_________________________________________________________________________

# Sistema de verificação de usuário

print("=== Sistema de Verificação ===")

# Entrada de dados
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura em metros: "))
nota = float(input("Digite sua nota na prova: "))
senha = input("Crie uma senha: ")

print("\n--- Resultados ---")

# Verificação de maioridade
if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")

# Verificação para entrar na montanha-russa
if altura > 1.40 and idade >= 12:
    print("Pode entrar na montanha-russa.")
else:
    print("Não pode entrar na montanha-russa.")

# Verificação de aprovação
if nota >= 6:
    print("Aluno aprovado.")
else:
    print("Aluno reprovado.")

# Verificação de bônus
if nota >= 9 or idade >= 18:
    print("Você ganhou um bônus especial.")
else:
    print("Sem bônus.")

# Verificação de senha
if not senha == "":
    print("Senha cadastrada com sucesso.")
else:
    print("Senha inválida.")
