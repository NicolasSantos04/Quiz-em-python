print("Seja bem-vindo ao Quiz!")
user_answer = input("Digite (Start) para iniciar: ")

#.lower() transforma todos os caracteres da string em letras minúsculas
#.strip() remove espaços em branco do começo e do fim da string
if user_answer.strip().lower() != "start":
    print("Encerrando Quiz...")
    quit()

print("Iniciando...")
print("Vamos para a primeira pergunta!\n")

# Pergunta 1
primeira = input("1) Qual é a capital da França?\n").strip().lower()
if primeira == "paris":
    print("Você acertou! Vamos para a pergunta de número 2!.\n")
else:
    print("Você errou essa.")
    nova_tentativa = input("Deseja tentar novamente? (sim ou não?)\n").strip().lower()
    if nova_tentativa == "sim":
        primeira = input("Digite novamente: ").strip().lower()
        if primeira != "paris":
            print("Game Over...\nEncerrando Quiz...")
            quit()
        else:
            print("Muito bem! Vamos para a próxima pergunta!")
    else:
        print("Encerrando Quiz...")
        quit()

# Pergunta 2
segunda = input("2) Em que ano o homem pisou na Lua pela primeira vez?\n").strip()
if segunda == "1969":
    print("Você acertou! Vamos para a pergunta de número 3!.\n")
else:
    print("Você errou essa.")
    nova_tentativa = input("Deseja tentar novamente? (sim ou não?)\n").strip().lower()
    if nova_tentativa == "sim":
        segunda = input("Digite novamente: ").strip()
        if segunda != "1969":
            print("Encerrando Quiz...")
            quit()
    else:
        print("Encerrando Quiz...")
        quit()

# Pergunta 3
terceira = input("3) Qual é o maior planeta do sistema solar?\n").strip().lower()
if terceira == "júpiter":
    print("Você acertou! Vamos para a pergunta de número 4!\n")
else:
    print("Você errou essa.")
    nova_tentativa = input("Deseja tentar novamente? (sim ou não?)\n").strip().lower()
    if nova_tentativa == "sim":
        terceira = input("Digite novamente: ").strip().lower()
        if terceira != "júpiter":
            print("Encerrando Quiz...")
            quit()
    else:
        print("Encerrando Quiz...")
        quit()

# Pergunta 4
quarta = input("4) Quem pintou a obra Mona Lisa?\n").strip().lower()
if quarta == "leonardo da vinci":
    print("Você acertou! Vamos para a última pergunta!\n")
else:
    print("Você errou essa.")
    nova_tentativa = input("Deseja tentar novamente? (sim ou não?)\n").strip().lower()
    if nova_tentativa == "sim":
        quarta = input("Digite novamente: ").strip().lower()
        if quarta != "leonardo da vinci":
            print("Encerrando Quiz...")
            quit()
    else:
        print("Encerrando Quiz...")
        quit()

# Pergunta 5
quinta = input("5) Qual é o país conhecido como 'terra do sol nascente'?\n").strip().lower()
if quinta == "japão" or quinta == "japao":
    print("Parabéns! Você concluiu o Quiz!")
else:
    print("Você errou essa.")
    nova_tentativa = input("Deseja tentar novamente? (sim ou não?)\n").strip().lower()
    if nova_tentativa == "sim":
        quinta = input("Digite novamente: ").strip().lower() 
        if quinta != "japão" and quinta != "japao":
            print("Encerrando Quiz...")
            quit()
    else:
        print("Encerrando Quiz...")
        quit()

print("Encerrando Quiz...")
quit()
