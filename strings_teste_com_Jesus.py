# 1. Receba uma string via input() e remova espaços extras antes de armazená-la.


string  = input("Um bom som é da hora?").stript()


# 2. Transforme um nome digitado pelo usuário em title case.

nome = input("Nome e sobrenome: \U0001f525 ").title()

# 4. Verifique se uma string contém apenas caracteres alfabéticos.
palavras = 'string'
palavras.isalpha()

# ESTA É A RESPOSTA CORRETA!!!


# 5. Divida uma frase digitada pelo usuário em palavras, armazenando-as em uma lista.

palavras = input().split()
# ► esta é a resposta correta, o split sem sep explicito divide a string em um alista de sub-strings com base nos espaços.

# 6. Converta uma string numérica para um inteiro e realize uma operação matemática com ela.
string_num = '1, 2, 3, 4' #string numerica
print(string_num)
lista_string = string_num.split(',') # transformação da string numa lista de substrings onde o delimitador vrgula, faz com que a cada encontro de virgula, o que vem antes dela se torna um elemento no 9indice da lista que esta sendo criada, e esta criação é feita de forma ordenacional(cada substring vi sendo adicionada a cada delimitador virgula encontrado) 
print(lista_string) 

lista_string_limpas = [num.strip() for num in lista_string] #  para cada num na minha lista recem criada de substrings numericas, a cada iteração feito prlo list comprehension atraves do for, acada valor que num assume em cada iteração, remova os espaços em branco que este elemento em seu indice envolto em aspas da list possui.
print(lista_string_limpas)

lista_inteiros = [int(num) for num in lista_string_limpas] # para cada num da nova lista de substrings que agora estão limpas , limpeza esta feita pelo .strip(), a cada iteração , pegue esta substring e a converta para inteiro, e tal conversão se dá pelo fato e  as strings serem numerricas.
print(lista_inteiros)

# 7. Substitua todas as ocorrências da palavra "Python" por "Django" em uma entrada do usuário.


# nome = input("Nome e sobrenome: \U0001f525 ").title()
entrada = input("Digite cinco palavras iguais:\n\U0001f525 ").strip()
print(entrada.replace('python', 'django'))

# abaixo é o output:

# Digite cinco palavras iguais:
# 🔥 python, python, python, python, python
# django, django, django, django, django

entrada_quantidade = input("digite uma frase:\n\U0001f525 ").strip()

print(len(entrada_quantidade))

#digite uma frase:
# output :
# 🔥 Meu Deus, tenha misericórdi de mim.
# 35

# 9. Faça um programa que solicite ao usuário um e-mail e verifique se contém "@"

email = input("\U0001f525 Digite seu email:\n \U0001f525").strip().lower()
try:
    if '@' in email:
        print(f"seu email esta correto {email}")

    else:
        raise TypeError("\U0000274c Forma incorreta de email!.\n Esta faltando o '@' !!!")
except TypeError as t:
    print(f"\U000026a0 Erro: {t}")

# 🔥 Digite seu email:
# 🔥ducaf187@hotmail.com
# seu email esta correto ducaf187@hotmail.com


# 10. Insira um caractere separador entre cada palavra digitada pelo usuário.


entrada = input("\U0001f525 Digite uma palavra:\n\U0001f525 ").strip().title()
print(" ♥ ".join(entrada))

# 🔥 Digite uma palavra:
# 🔥 jesus
# J ♥ e ♥ s ♥ u ♥ s


# 11. Receba uma lista de nomes separados por vírgula e exiba os nomes formatados corretamente.

lista_nomes = input("\U0001f525 Digite 5 nomes de pessoas importantes para você:\n\U0001f525 ").strip().title().split(", ")

lista_nomes_limpa = [nome.strip() for nome in lista_nomes]
print(lista_nomes_limpa)


lista_nomes_formatada = " ♥\n♥ ".join(lista_nomes_limpa)
print(lista_nomes_formatada)

# 🔥 Digite 5 nomes de pessoas importantes para você:
# 🔥 Deus, Jesus, Espírito Santo, Paulo, Sabrina
# ['Deus', 'Jesus', 'Espírito Santo', 'Paulo', 'Sabrina']
# Deus ♥
# ♥ Jesus ♥
# ♥ Espírito Santo ♥
# ♥ Paulo ♥
# ♥ Sabrina

# 11. Receba uma lista de nomes separados por vírgula e exiba os nomes formatados corretamente.

lista_nomes = input("\U0001f525 Digite 5 nomes de pessoas importantes para você:\n\U0001f525 ").strip().title().split(", ")

lista_nomes_limpa = [nome.strip() for nome in lista_nomes]
print(lista_nomes_limpa)


lista_nomes_formatada = " ♥\n♥ ".join(lista_nomes_limpa)
print(lista_nomes_formatada)

# 🔥 Digite 5 nomes de pessoas importantes para você:
# 🔥 Deus, Jesus, Espírito Santo, Paulo, Sabrina
# ['Deus', 'Jesus', 'Espírito Santo', 'Paulo', 'Sabrina']
# Deus ♥
# ♥ Jesus ♥
# ♥ Espírito Santo ♥
# ♥ Paulo ♥
# ♥ Sabrina

# 12. Receba uma frase e verifique se a primeira palavra da string é "Olá".

frase = input("\U0001f525 Digite uma frase:\n\U0001f525 ").strip().capitalize()

primeiro_vocabulo = frase.split()[0]


try:
    if primeiro_vocabulo == 'Olá':
        print("O vocábulo 'Olá' esta na frase.")
    else:
        raise TypeError("Dentro de sua frase não há o vocábulo 'Olá' !")
except TypeError as t:
    print(f"\U0000274c Erro: {t}")
else:
    print("\U0001f525 A verificação foi feita com sucesso...")
finally:
    print("\U0001f44b Encerrando operação... ") 

#output:
# 🔥 Digite uma frase:
# 🔥 Olá, Deus, olhe para mim e cuide de meu coração
# O vocábulo 'Olá' esta na frase.

# 🔥 A verificação foi feita com sucesso...
# 👋 Encerrando operação... 

# 🔥 Digite uma frase:
# 🔥 Deus, Meu Senhor, eu preciso de Ti a todo momento
# ❌ Erro: {t}
# 👋 Encerrando operação... 

# 🔥 Digite uma frase:
# 🔥 Deus, meu Senhor, venha em meu socorro
# ❌ Erro: Dentro de sua frase não há o vocábulo 'Olá' !
# 👋 Encerrando operação... 



# 13. Concatene duas strings recebidas via input() e exiba o resultado.

string_1 = input("\U0001f525 digite a primeira parte da frase:\n ").strip().title()
string_2 = input("Agora complete sua frase:\n ").strip().title()
frase_completa = string_1 + string_2

print(frase_completa)

# 🔥 digite a primeira parte da frase:
#  Meu Rei e Senhor
# Agora complete sua frase:
#  eu preciso do Senhor agora e a todo momento
# Meu Rei E SenhorEu Preciso Do Senhor Agora E A Todo Momento    

# 14. Utilize zfill() para exibir um número com exatamente 5 dígitos.

numero = '42'
novo_num = numero.zfill(5)
print(novo_num)
print(numero)

# 00042
# 42


frase = input("\U0001f525 digite uma frase e a termine com qualquer pontuação:\n\U0001f525 ").rstrip(".,!?")

print(frase)

# 🔥 digite uma frase e a termine com qualquer pontuação:
# 🔥 Meu Rei, cuide de minhas costas e me livre de todo mal, Senhor!!!
# Meu Rei, cuide de minhas costas e me livre de todo mal, Senhor



# 16. Peça um nome ao usuário e exiba apenas as 3 primeiras letras.

nome = input("\U0001f525 digite um nome:\n\U0001f525 ").strip()

try:
    if len(nome) <3:
        raise ValueError(f"\U0000274c Digite o nome com no minimo tres letras!")
    
    nome = nome.ljust(3)
    
    nome_1, nome_2, nome_3 = nome[:3]

except ValueError as v:
    print(f"Erro: {v}")
else:
    print("O fatiamento funcionou corretamente")
finally:
    print("encerrando oeração...")

print(nome)
print(nome_1)
print(nome_2)
print(nome_3)


# 17. Verifique quantas vezes a letra "a" aparece em uma string.

entrada = input(f"\U0001f525 Digite uma palavra:\n\U0001f525 ").strip().title()

try:
    if not entrada:
        raise ValueError("Digite algo para ser contabilizado.")

    if entrada.isdigit():
        raise TypeError("\U0000274c Digite somente caracteres alfabéticos!")

    vogais = 'aeiou'
    for vogal in vogais:# para cada vogal que a cada iteração de percorrmento da string conterá uma das vogais de vogais:
        if vogal in entrada:# se esta vogal que a cada 'percorrimento da string ao achar uma vogal assume ela e esta vogal estiver na string que esta sendo percorrida na entrada, faça:
            quantidade = entrada.count(vogal)# o .count() pode ter como seu parametro de checagem, mais de uma especificação dentro de aspas? 
            print(f"A letra '{vogal}' aparece {quantidade}X na string.")# aqui há duas formatações de strings entre chaves, mas por que so uma tem estas chaves dentro de aspas simples?

    # if 'a' in entrada:
    #     quantidade = entrada.count('a')
    #     print(f"A letra 'a' aparece {quantidade}x na string.")

    # elif 'e' in entrada:
    #     quantidade = entrada.count('e')
    #     print(f"A letra 'e' aparece {quantidade}x na string.")

    # elif 'i' in entrada:
    #     quantidade = entrada.count('i')
    #     print(f"A letra 'i' aparece {quantidade}x na string.")

    # elif 'o' in entrada:
    #     quantidade = entrada.count('o')
    #     print(f"A letra 'o' aparece {quantidade}x na string.")

    # elif 'u' in entrada:
    #     quantidade = entrada.count('u')
    #     print(f"A letra 'u' aparece {quantidade}x na string.")

except ValueError as v:
    print(f"\U0000274c Erro: {v}")
else:
    print("\n\U0001f44b As análises ocorreram bem...")
finally:
    print("\U0001f44b Encerrando operação...")


# 18. digite breves afirmações do que Jesus é para você;

sentencas = input("digite breves afirmações do que Jesus é para você;\n\U0001f525 ").strip().title().split(".")

print(sentencas)

senteencas = [frase.strip() for frase in sentencas if frase.strip()]

for indice, frase in enumerate(sentencas, 1):
    print(f"\nEstas são minhas verdades:\n Em {indice}º:\n\U0001f525 {frase}")


# 🔥 Deus, olhe para minhas tristeza. Jesus, ta dificil com o Pai, mas não vou desistir do Meu Senhor que a Ti me deu. Espírito Santo me ajude a agradar a Deus
# ['Deus, Olhe Para Minhas Tristeza', ' Jesus, Ta Dificil Com O Pai, Mas Não Vou Desistir Do Meu Senhor Que A Ti Me Deu', ' Espírito 
# Santo Me Ajude A Agradar A Deus']

# Estas são minhas verdades:
#  Em 1º:
# 🔥 Deus, Olhe Para Minhas Tristeza

# Estas são minhas verdades:
#  Em 2º:
# 🔥  Jesus, Ta Dificil Com O Pai, Mas Não Vou Desistir Do Meu Senhor Que A Ti Me Deu

# Estas são minhas verdades:
#  Em 3º:
# 🔥  Espírito Santo Me Ajude A Agradar A Deus


# 19. Converta um texto para letras maiúsculas e substitua "Python" por "Java".

texto = "Python, Java Script, C".strip()
novo_texto_com_Java = texto.replace("Python", "Java").upper()

print(texto)
print(novo_texto_com_Java)

# Python, Java Script, C
# JAVA, JAVA SCRIPT, C




lista = input("Digite quantas palavras vc quiser:\n\U0001f525 ").strip().title().split(", ")
print("\n", lista)

lista = [palavra.strip() for palavra in lista if palavra.strip()]
print("\n", lista)

for indice, palavra in enumerate(lista, 1):
    print(f"\nEste item:'{palavra}' esta na prateleira: {indice}")

nova_str = ", ".join(lista)
print("\n", nova_str)


# Digite quantas palavras vc quiser:
# 🔥 café   ,    leite    , abacaxi   , limão    , pão,    maça

#  ['Café   ', '   Leite    ', 'Abacaxi   ', 'Limão    ', 'Pão', '   Maça']

#  ['Café', 'Leite', 'Abacaxi', 'Limão', 'Pão', 'Maça']

# Este item:'Café' esta na prateleira: 1

# Este item:'Leite' esta na prateleira: 2

# Este item:'Abacaxi' esta na prateleira: 3

# Este item:'Limão' esta na prateleira: 4

# Este item:'Pão' esta na prateleira: 5

# Este item:'Maça' esta na prateleira: 6

#  Café, Leite, Abacaxi, Limão, Pão, Maça


texto = input("\U0001f525 Digite um texto:\n\U0001f525 ").strip().title()# aqui a formatação do title(0 esta interferindo no output??
vogais = 'aeiouAEIOU'

for vogal in vogais:
    texto = texto.replace(vogal, "*")


print(texto)

# gite um texto:
# 🔥 A vida é feita de pequenos momentos. Às vezes, um sorriso inesperado, uma palavra de apoio ou um gesto gentil podem transformar 
# o dia de alguém. Cultivar gratidão e espalhar bondade faz do mundo um lugar melhor para todos
# * V*d* É F**t* D* P*q**n*s M*m*nt*s. Às V*z*s, *m S*rr*s* *n*sp*r*d*, *m* P*l*vr* D* *p*** ** *m G*st* G*nt*l P*d*m Tr*nsf*rm*r * D** D* *lg*ém. C*lt*v*r Gr*t*dã* * *sp*lh*r B*nd*d* F*z D* M*nd* *m L*g*r M*lh*r P*r* T*d*s


string_num = input("\U0001f525 Qual a sequência que vc quer para conversão?\n\U0001f525 ").strip()

try:
    float_str = float(string_num)
    print(f"A tranformação ficou assim: {float_str}")
except:
    pass
else:
    print("\n\U0001f44b Tudo ocorreu bem na converão para float.")
finally:
    print("\U0001f44b Encerrando operação...")

# 🔥 Qual a sequência que vc quer para conversão?
# 🔥 1235456987532                                                    
# A tranformação ficou assim: 1235456987532.0

# 👋 Tudo ocorreu bem na converão para float.
# 👋 Encerrando operação...


nome = input("\U0001f525 Qual é o seu nome?\n\U0001f525 ").strip().title()
print(nome)

ultima_letra = nome.endswith("o")
print(ultima_letra)

ultima_letra1 = nome[-1]
print(ultima_letra1)

# 🔥 Qual é o seu nome?
# 🔥 Eduardo
# Eduardo
# True
# o


# 24. Receba um texto e exiba apenas os caracteres nas posições ímpares.

texto = input("Digite um texto para sabermos onde estão os caracteres nas posções impares:\n\U0001f525 ").strip()

print(len(texto))

for indice, caracter in enumerate(texto):
    if indice % 2 ==1:
        print(f"Este caracter '{caracter}' esta na posição impar {indice}.")

# Digite um texto para sabermos onde estão os caracteres nas posções impares:
# 🔥 A vida é cheia de surpresas. Às vezes, os momentos mais simples são os que trazem mais felicidade. Um sorriso, um gesto de carinho ou uma palavra de apoio podem fazer toda a diferença no dia de alguém.
# 201
# Este caracter ' ' esta na posição impar 1.
# Este caracter 'i' esta na posição impar 3.
# Este caracter 'a' esta na posição impar 5.
# Este caracter 'é' esta na posição impar 7.
# Este caracter 'c' esta na posição impar 9.
# Este caracter 'e' esta na posição impar 11.
# Este caracter 'a' esta na posição impar 13.
# Este caracter 'd' esta na posição impar 15.
# Este caracte ...
# .... caracter ...





