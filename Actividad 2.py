nom=input('ingrese nombre del cliente: ')
com=int(input('ingrese el monto de la compra '))
if (com > 200000):
    des=com*0.15
    total=com-des
    print('Hola', nom)
    print('tipo de cliente:VIP')
    print('Total a pagar:', total)
elif (com > 150000):
     des=com*0.1
     total=com-des
     print('Hola', nom)
     print('tipo de cliente:Frecuente')
     print('Total a pagar:', total)
elif (com > 100000):
     des=com*0.05
     total=com-des
     print('Hola', nom)
     print('tipo de cliente:Normal')
     print('Total a pagar:', total)
