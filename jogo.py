pontos1 = 0
pontos2 = 0

jogador_1 = input("Digite seu Nome: ")
jogador_2 = input("Digite seu Nome: ")
x = 0
while x == 0:
    Palavra = input(f"{jogador_1}, Digite Uma palavra:  ")
    Palavra =  Palavra.split()
    if Palavra[0].lower().startswith("c") or Palavra[0].lower().startswith("s") or len(Palavra) > 1:
        print(f"{jogador_1} Perdeu")
        break
    else:
        pontos1 +=1
    Palavra = input(f"{jogador_2}, Digite Uma palavra:  ")
    Palavra = Palavra.split()
    if Palavra[0].lower().startswith("c") or Palavra[0].lower().startswith("s") or len(Palavra) > 1:
        print(f"{jogador_2} Perdeu")
        break
    else:
        pontos2 +=1


print(F"{jogador_1} fez {pontos1} \n{jogador_2} fez {pontos2}")
