import random

#cria uma lista de palavras que serão sorteadas 
palavras = ['cadeira', 'fogao', 'mesa', 'comida', 'faca', 'colher', 'prato', 'talher']

#aqui a gente sorteia uma daspalavras
palavra_sorteada = random.choice(palavras)

#criamos uma str com traços que representa o tamanho da palavra sorteada
palavra_escondida = '-' * len(palavra_sorteada)

#criamos uma lista vazia para armazenar as letras que ja foram faladas
letras_advinhada = []

tentativas = 6

while True:
    
#mostra na tela a palavra escondida
    print(palavra_escondida)
    
#pede para o joador digitar uma letra
    letra = input('Digite uma letra:')
    
#verifica se o jogador ja tentou essa letra 
    if letra in letras_advinhada:
        print('Você ja tentou essa letrra, tente outra')
        continue
    
#adiciona a letra na lista de letras advinhadas
    letras_advinhada.append(letra)
    
#Verifica se tem a letra digitada pelo jogador na palavra 
    if letra in palavra_sorteada:
        palavra_escondida = ''.join(letra if letra == palavra_sorteada[indice] else palavra_escondida[indice] for indice in range(len(palavra_sorteada)))
        
#Se a letra nao tiver na palavra perde uma tentativa
    else:
        tentativas -= 1
        print (f'Você tem {tentativas} tentativas')
        
#Se o jogador acertar a palavra o programa encerra  
    if palavra_escondida == palavra_sorteada:
        print('Parabens você ganhou!!')
        break
    
#Se o jogador zerar as tentativas o programa encerra  
    elif tentativas == 0:
        print('Tentativas esgotadas. Você perdeu!')
        break

    