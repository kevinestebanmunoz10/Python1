num_per=int(input('ingrese la cantidad de personas a solicitar datos: '))
if (num_per < 0):
    print('Error al ingresar cantidad de personas')
    print('Fin')
else:
  suma_edad=0
  suma_alt=0

  for x in range(1,num_per+1):
     print('solicitando datos de persona # ',x)
     nom=input('ingrese el nombre: ')
     edad=int(input('ingrese la edad: '))
     alt=float(input('ingrese la altura: '))
     suma_edad+=edad
     suma_alt+=alt
prom_edad=suma_edad//num_per
prom_alt=suma_alt/num_per
print('el promedion de edad es: ',prom_edad)
print('el promedion de Altura es: ',prom_alt)
if (prom_edad < 15 and prom_alt < 1.55):
     print('va a ser un poco bajo')
elif (prom_edad > 15 and prom_alt > 1.68):
    print('Vas a ser alto')
else: print('tu promedio de altura es bueno')
('\n')
# ej 2
a=int(input('ingrese un numero: '))
while (a!= 0):
    print(a)
    a-=1
# ej 3
num=int(input('ingrese un numero, 0 para finalizar: '))
while (num!= 0):
    print('su numero digitado es: ',num)
    num=int(input('ingrese otro numero, 0 para finalizar: '))
print('Fin')