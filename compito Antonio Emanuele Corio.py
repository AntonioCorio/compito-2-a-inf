#esercizio1#
L=[1,2,3,67,11]
def filtra_dispari(L):
    i=0
    ll=[]
    while i<len(L):
        if L[i]%2==1:
            ll.append(L[i])
        i+=1
    return ll

print (filtra_dispari(L))

#esercizio2#
def somma_indici_dispari(L):
    somma=0
    for index,elem in enumerate(L):
        if index%2 ==1:
            somma+=elem
    return somma

print(somma_indici_dispari(L))

#esercizio4#
s='a b c t'
def conta_spazzi(s):
    num=0
    for elem in s:
        if elem ==' ':
            num+=1
        else:
            pass
    return num

print(conta_spazzi(s))


#esercizio6#
ss='vanessa panino antonio sergio'
def parola_più_lunga(ss):
    parola_max=None
    lunghezza=0
    for parola in ss.split(" "):
        if len(parola)> lunghezza:
            parola_max=parola
            lunghezza=len(parola)
    return parola_max

print(parola_più_lunga(ss))

#esercizio8#
d={'uno':1,'due':2,'tre':3}
def inverti_dizionario(d):
    DD={}
    for chiave in d:
        if d[chiave] not in DD:
            DD[d[chiave]]= [chiave]
        else:
            DD[d[chiave]].append(chiave)
    return DD

print(inverti_dizionario(d))

#esercizio9#
AA='vanessaeantonio'
def conta_lettere(AA):
    D={}
    for carattere in AA:
        if carattere not in D:
            D[carattere]=1
        else:
            D[carattere]+=1
    return D

print(conta_lettere(AA))
    
#esercizio3#
lista=[1,2,3,4,5,6,7]
i=len(lista)
def spezza_lista(lista,i):
    c=lista[0:i]
    b=lista[i:0]
    return c,b 

print (spezza_lista(lista,i))


            
