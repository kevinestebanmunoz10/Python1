res=input('desea ingresar al programa?S/N:' )
if res.upper()=='S':
    print('menú')
    print('1. numeros Mayor a Menor')
    print('2. numeros Pares')
    print('3. Numeros Negativos-positivos')
    print('4. Salir')
    opc=input('seleccione una opción: ')
    while opc!='4':
        if (opc=='1'):
           num1=int(input('ingrese primer numero: '))
           num2=int(input('ingrese segundo numero: '))
           if (num1 > num2):
              print(num1,num2)
           elif (num1 < num2):
              print(num2,num1)    
           else:
            print('los numeros son iguales')
        if (opc=='2'):
            num1=int(input('ingrese primer numero: '))
            num2=int(input('ingrese segundo numero: '))
            if (num1 %2 ==0 and num2 % 2==0):
               print(num1,'y',num2,'son pares')
            elif (num1 %2 !=0 and num2 %2 !=0):
               print(num1,'y',num2,'son impares')
            elif (num1 %2 !=0 or num2 %2 !=0):
               print('uno de los dos numeros ingresados no es par')
        if (opc=='3'):
            num1=int(input('ingrese primer numero: '))
            num2=int(input('ingrese segundo numero: '))
            if (num1 > 0 and num2 > 0):
               print(num1,'y',num2,'son Positivos')
            elif (num1 < 0 and num2 < 0):
               print(num1,'y',num2,'son Negativos')
            elif (num1 < 0 or num2 < 0):
               print('un numero de los ingresados es negativo')
               print('menú')
        opc=input('ingrese otra opcion: ')
    print('Hasta pronto')