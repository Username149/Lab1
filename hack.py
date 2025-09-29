
#Функция расшифровки текста с помощью ключа
def decrypt(plaintext,shift):
    final_text=""
    for i in range(len(plaintext)):
        num=(ord(plaintext[i])-32+shift*(-1))%95+32
        final_text+=chr(num)
    return(final_text)

#Модуль подбора ключа для расшифровки
def hack(ciphertext):
    max_score=0
    num_max=0
    true_text=""
    average_len=5.6
    alf='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'

    #Вероятность использования каждой буквы из алфавита
    cost = {'a': 8.17, 'b': 1.49, 'c': 2.78, 'd': 4.25, 'e': 12.7, 'f': 2.23, 'g': 2.02, 'h': 6.09, 'i': 6.97,
            'j': 0.15, 'k': 0.7, 'l': 4.03, 'm': 2.41, 'n': 6.75, 'o': 7.51, 'p': 1.93, 'q': 0.1, 'r': 5.9, 's': 6.3,
            't': 9.06, 'u': 2.76, 'v': 0.98, 'w': 2.36, 'x': 0.15, 'y': 1.97, 'z': 0.07}

    for i in range(95):
        decrypted_text=decrypt(ciphertext,i)
        score=0
        for d in range(len(decrypted_text)):
            #перевод букв в значения вероятности использования
            if decrypted_text[d] in alf: score+=cost[decrypted_text[d].lower()]
        #увеличение вероятности правельности текста засчет сопостовления со средней длиной слова
        score*=sum([len(decrypted_text)-abs(len(l)-average_len) for l in ((decrypted_text.split()))])
            
        if score>max_score:
            max_score=score
            true_text=decrypted_text
            num_max=i
    return((true_text,num_max))
            
print(hack('Khoor/#Zruog$'))
