# Simulando a entrada do usuário (pode substituir por input())
comando = input("Digite um comando: ")

# Verificação do comando
if comando.strip().lower() == "sair":
    print("Saindo do jogo...")
else:
    print("Comando não reconhecido.")
    
    
#que está acontecendo aqui:
# input(): Captura o que a pessoa digitar.

#.strip(): Garante que se o usuário digitar "sair " (com um espaço no final), o programa ainda entenda.

#.lower(): Garante que "SAIR", "Sair" ou "sair" funcionem da mesma forma.
#if/else: A estrutura de decisão que faz a mágica acontecer.