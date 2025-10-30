# ESERCIZI
# 1 - Crea una variabile citta con il nome della tua città e stampala.
# 2 - Crea due variabili a e b, assegna loro dei numeri e stampa la loro somma.
# 3 - Crea una variabile piove con valore False, poi stampala.

città = "Milano"
print(città)

x = 3
y = 5

print(x + y)

piove = False
print(piove)


#Calcola l’area di un rettangolo di base 8 e altezza 5.

base = 8 
altezza = 5
area = base * altezza
print(area)

#Dato un numero n = 7, calcola il quadrato e il cubo.

n = 7
quadrato = n * 2
cubo = n * 3
print(quadrato , cubo)

#Dati due numeri, stampa il resto della divisione.

numerouno = 4
numerodue = 86
resto = numerodue % numerouno
print(resto)


#Scrivi un programma che chieda all’utente la sua età e dica se può guidare (>=18).

etautente = int(input("Quanti anni hai? "))

if etautente >= 18:
    print("Sì, puoi guidare!")
else:
    print("No, non puoi guidare!") 


#Chiedi all’utente un numero e stampa se è positivo, negativo o zero.

numeroutente= int(input("Inserisci un numero "))

if numeroutente > 0:
    print("Il tuo numero è positivo")
elif numeroutente < 0:
    print("Il tuo numero è negativo")
else:
    print("il tuo numero è zero")


#Stampa i numeri da 1 a 10 usando un for

for i in range(1,11):
    print(i)

#Stampa tutti i numeri pari da 0 a 20.

for i in range(22):
    if i % 2 == 0:
        print(i)

#Fai un contatore che parte da 5 e arriva a 0 usando while.

n = 5

while n > 0:
    print(n)
    n -= 1


#Crea una lista di 5 numeri e stampa la somma di tutti.  

listanumeri = [1,3,5,2,5]  
somma = 0

for numero in listanumeri:
    somma += numero
print(somma) 
