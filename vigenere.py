#Шифрование
def encrypt(plaintext,keyword):
    plaintext,keyword=plaintext.lower(),keyword.lower()
    final_text,alf="",' abcdefghijklmnopqrstuvwxyz'

    for i in range(len(plaintext)):
        #преобразование ключ-слова в номер
        key=ord(keyword[i%len(keyword)])-ord("a")

        #Сдвиг по номеру
        num=(ord(plaintext[i])-32+key)%95+32
        final_text+=chr(num)
    return(final_text)


#Дешифрование
def decrypt(plaintext,keyword):
    plaintext,keyword=plaintext.lower(),keyword.lower()
    final_text,alf="",' abcdefghijklmnopqrstuvwxyz'
    
    for i in range(len(plaintext)):
        key=ord(keyword[i%len(keyword)])-ord("a")
        #Значение ключа, в отличии от  функции шифрования, инвентированно
        num=(ord(plaintext[i])-32-key)%95+32
        final_text+=chr(num)
    return(final_text)
print(decrypt(input("text: "),(input("key: "))))
