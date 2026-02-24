import random

tajni_broj=random.randint(1,100)

print("Pogodi broj 1-100 u sto manje pokusaja")

pokusaji=0

while True:
    unos= input('Unesite broj : ').strip()
    if unos=='':
        print("Polje ne moze biti prazno")
        continue

    try:
        broj=int(unos)
    except ValueError:
        print("Morate uneti validan broj...")
        continue
    pokusaji += 1

    if broj == tajni_broj:
        print("Pogodio si broj u ",pokusaji, " pokusaja... Bravo ")
        break
    elif broj< tajni_broj:
        print("Tajni broj je veci")
        print(pokusaji,"Pokusaja")

    else:
        print("tajni broj je manji")
        print(pokusaji,"Pokusaja")
