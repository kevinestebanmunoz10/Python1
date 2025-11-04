# IMC
nom=input('Ingrese su Nombre ')
peso=int(input('ingrese su peso '))
Alt=float(input('ingrese su altura '))
imc=(peso/(Alt**2))
if (imc <=18.5):
    print('hola', nom)
    print('su peso es: bajo')
    print('su IMC es de:', imc)
elif (imc <=25):
    print('hola', nom)
    print('su peso es: Normal')
    print('su IMC es de:', imc)    
elif (imc <=30):
    print('hola', nom)
    print('su peso es: Sobrepeso')
    print('su IMC es de:', imc)
else:
    print('hola', nom)
    print('su peso es: Obesidad')
    print('su IMC es de:', imc)
