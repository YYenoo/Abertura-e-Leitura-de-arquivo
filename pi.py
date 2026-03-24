#abertura de arquivo
with open('teste4.txt', 'a', encoding='utf-8') as arq:
  arq.write('\nOlá mundo!')


#leitura de arquivo
with open ('teste.txt', 'r', encoding='utf-8') as arq:
    conteudo = arq.read()
    print (conteudo)


#try e except
try:
    with open ('teste5.txt', 'r', encoding='utf-8') as arq:
        conteudo = arq.read()
        print (conteudo)
except FileNotFoundError:
    print('arquivo não encontrado')