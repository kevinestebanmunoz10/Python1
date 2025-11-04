
    # ej 1
palabra=input('ingrese una palabra: ')
for x in range(1,11):
    print(palabra)
print('\n')   
    # ej 2
edad=int(input('ingrese su edad: '))
for x in range(1, edad +1, +1):
    print (str(x))
if edad>=18:
        print('usted es mayor de edad')
else:
        print('usted es menor de edad')
print('\n') 
    # ej 3
num=int(input('ingrese un numero positivo: '))
for x in range(1,num+1):
      if x %2 != 0:
         print(x,end=',')
print('\n')       
    # ej 4
num=int(input('ingrese un numero para mostrar la tabla de multiplica: '))
for x in range(1,11):
      tabla=num*x
      print(num,'x',x,'=',tabla)      


