meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            'LARPER' : "alguem que finge dominar algum assunto",
            }
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ".strip()).upper()
if word in meme_dict.keys():
    print(word, "é", meme_dict[word])
else:
    print("palavra nao detectada, tente novamente")
