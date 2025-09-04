import random
palabras=['casa','perro']
letras_introducidas=[]
palabra_elegida= random.choice(palabras)
print(palabra_elegida)
vidas=5
#Contar len
def indice():
    for i in range(len(palabras)):
        print(f'{palabras[i]}')

while True:
        ans=input('Ingrese una letra: \n>').lower()
        if ans in letras_introducidas:
            print('Ya introdujiste esa palabra!')
            continue
        letras_introducidas.append(ans)
        if ans in palabra_elegida:
            print('Encontraste una palabra', end='')
        else:
            print('Fallaste!')
            vidas -= 1
            print(f'Te quedan {vidas} vidas')

        allans=True
        print()
        for i in palabra_elegida:
            if i in letras_introducidas:
                print(i,end=' ')
            else:
                print('_',end='')
                allans=False
        print()
        if vidas<=0:
            print('Has perdido todas tus vidas!')
            break
        if allans:
            print(f'Has granado con {vidas} vidas')
            break    

            
