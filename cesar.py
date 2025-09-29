#Функция шифрования
def encrypt(plaintext,shift):
    final_text=""
    for i in range(len(plaintext)):
        #Сдвиг по номеру в таблице аски
        num=(ord(plaintext[i])-32+shift)%95+32
        final_text+=chr(num)
    return(final_text)

#Расшифрование с помощью обратного ключа
def decrypt(plaintext,shift):return(encrypt(plaintext,shift*(-1)))


