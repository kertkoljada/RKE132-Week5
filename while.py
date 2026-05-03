#Kirjutage programm, mis kordab parooli küsimist seni, kuni kasutaja annab õige vastuse.

""" password = ""

while password != "1234":
    password = input("Enter password: ")

print("Welcome!") """


import random # impordime mooduli random, mis võimaldab genereerida juhuslikke arve.

salajane = random.randint(1, 5) # random.randint(1, 5) genereerib juhusliku täisarvu vahemikus 1 kuni 5 (kaasa arvatud).

arv = 0

while arv != salajane:
    arv = int(input("Arva number vahemikus 1 kuni 5: "))

print("Õige! Arvasid ära!")

