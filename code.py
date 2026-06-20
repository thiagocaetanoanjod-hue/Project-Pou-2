from IPython.core.formatters import default
from IPython.core.display import Math

def jogo():
  energia = 100
  fome = 30
  felicidade = 90
  cultura = 50
  fisico = 50

  while True:
    print(nome, " está com os seguintes atributos: ")
    print("Energia: ", energia, " - Fome: ", fome, " - Felicidade: ", felicidade, " - Cultura: ", cultura, " - Físico: ", fisico, " ")
    print(" O que você deseja fazer com seu bichinho virtual? ")
    print("1 - Alimentar; 2 - Brincar; 3 - Dormir; 4 - Passear; 5 - Estudar; 6 - Natação; 7 - Sair ")
    acao = int(input("Digite sua escolha: "))
    match (acao):
      case 1:
        fome = fome - 30
        if (fome < 0): fome = 0
        print(nome, " foi alimentado! ")
      
      case 2:
        felicidade = felicidade + 20
        if (felicidade > 100): felicidade = 100
        fome = fome + 10
        energia = energia - 5
        cultura = cultura - 15
        print(nome, " brincou e está mais feliz!")
      case 3:
        energia = 100
        fome = fome + 30
        felicidade = felicidade - 10
        print(nome, " dormiu e está descansado! ")
    

      case 4:
          energia = energia - 20
          felicidade = felicidade + 10
          fome = fome + 5
          cultura = cultura + 10
          print(nome, " foi levado para passear! ")
        

      case 5:
          energia = energia - 20
          felicidade = felicidade + 10
          cultura = cultura + 20
          fome = fome + 5
          fisico = fisico - 10
          print(nome, " foi levado para estudar! ")
        

      case 6:
          energia = energia - 30
          felicidade = felicidade + 10
          fisico = fisico + 40
          fome = fome + 20
          cultura = cultura - 5
          print(nome, " foi levado para natação! ")
        

      case 7:
        print("Saindo...")
        break

      case _:
        print("Opção inválida.")
        continue

    if cultura > 100:
      cultura = 100

    if (fisico > 100): 
      fisico = 100

    if (energia > 100): 
      energia = 100

    if (felicidade > 100): 
      felicidade = 100


    if (energia < 30):
      print(nome, " está muito cansado e precisa dormir! ")

    if (fome > 50):
      print(nome, " está com fome! ")
      
    if (fome > 100):
      print(nome, " morreu de fome. ")
      break
          
    if (felicidade <= 0):
      print(nome, " morreu de tristeza. ")
      break
          
    if (cultura <= 0):
      print(nome, " morreu de ignorância. ")
      break
          
    if (energia <= 0):
      print(nome, " morreu de cansaço. ")
      break


while True:
  print("Bem-vindo ao Jogo do Bichinho Virtual!")
  print("1 - Novo Jogo")
  print("2 - Carregar Jogo")
  print("3 - Sair")
  opcaoInicial = int(input("Digite sua escolha: "))
  if (opcaoInicial == 3):
    break
  elif (opcaoInicial == 2):
    nome = "Bichinho"
    jogo()
  elif (opcaoInicial == 1):
    nome = input("Digite o nome do seu bichinho: ")
    jogo()
  else:
    print("Opcao invalida. Tente novamente")