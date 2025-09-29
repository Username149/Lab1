import random

#Ищет простые числа до указанного числа
def find_prime(maxnum):
    nums=[1]
    for x in range(1,maxnum+1):
        a=True
        for i in nums:
            if x%i==0 and i!=1:a=False
        if a and x!=1:nums.append(x)
    return(nums)

#Определяет, простое число или нет
def is_prime(num):return find_prime(num)[-1]==num

#Выдает диапозон простых чисел от однго указанного значения до другого
def sized_is_prime(minnum,maxnum):
    nums=[]
    for n in is_prime(maxnum)[::-1]:
        if n>minnum:nums.append(n)
        else:break
    return(nums[::-1])

#Выдает максимальный общий делитель
def gcd(a,b):
    max_del=1
    for i in range(1,max(a,b)//2):
        if a%i==0 and b%i==0:max_del=i
    return(max_del)

#Находит такой d, что остаток от ed равен 1
def multiplicative_inverse(e,phi):
    for d in range(1,phi):
        if (e*d)%phi==1:return(d)

#Создает 2 пары ключей шифрования
def generate_keypair(p,q):
    n=p*q
    phi=(p-1)*(q-1)
    e=1
    while not(gcd(e,phi)==1 and e!=1):e=random.randint(1,phi)
    d=multiplicative_inverse(e,phi)
    return(((e,n),(d,n)))

#Шифрует текст ключ парой
def encrypt(public_key, text):
    e,n=public_key[0],public_key[1]
    cipher_list=[]
    for i in range(len(text)):
        num=((ord(text[i])-32)%95+32)
        c=num**e%n
        cipher_list.append(c)
    return(cipher_list)

#Дешифрует текст ключ парой
def decrypt(privat_key,cipher_list):
    d,n=privat_key[0],privat_key[1]
    text=""
    for i in range(len(cipher_list)):
        num=cipher_list[i]
        m=num**d%n
        text=text+chr(m)
    return(text)
        


    
        
