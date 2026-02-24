import random

lista_gradova= '''Beograd Berlin Pariz Madrid Rim Atina Moskva Varsava London Lisabon
Sofija Bukurest Bern Helsinki Oslo Stokholm Kopenhagen Dublin Prag
Bratislava Ljubljana Sarajevo Zagreb Podgorica Skoplje'''

lista_gradova = [grad.strip() for grad in lista_gradova.split()]

grad=random.choice(lista_gradova)
grad_lw=grad.lower()

grad_slova=[]
pokusaj=["_" for i in grad]
koriscena_slova=[]

print("Pogodi glavni grad u evropi")

while True:
    print(" ".join(pokusaj))

    slovo=input("Unesite vase slovo : ").lower()
    
    if len(slovo) != 1 or not slovo.isalpha():
        print("Unesite samo jedno slovo")
        continue
    elif slovo in koriscena_slova:
        print("vec ste uneli to slovo")
        continue
    if slovo:
        koriscena_slova.append(slovo)

        if slovo in grad_lw:
            print("Pogodak")

            for i,s in enumerate(grad_lw):
                if slovo==s:
                    pokusaj[i]=grad[i]
            continue
        
        else:

            print("nema tog slova")
            continue
    
    if "".join(pokusaj) == grad:
        print("\nBravo! Pogodio si grad:", grad)
        break
  
    