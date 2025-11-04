
print('Metodos de Envio (Menu)')
print('1. GET')
print('2. POST')
print('3. PUT')
print('4. DELETE')
print('SALIR')
Method=input(' ingrese una opcion: ')
match Method:
    case '1':
      print('Fetching resource...')
    case '2':
      print('Creating resource...')
    case '3':
      print('updating resource...')
    case '4':
      print('Deleting resource...')
    case _:
      print('unsuported HTTP Method')
print('\n')

    #   upper

print('Metodos de Envio (Menu)')
print('GET')
print('POST')
print('PUT')
print('DELETE')
print('SALIR')
Method=input(' ingrese una opcion: ')
match Method.upper():
    case 'GET':
      print('Fetching resource...')
    case 'POST':
      print('Creating resource...')
    case 'PUT':
      print('updating resource...')
    case 'DELETE':
      print('Deleting resource...')
    case _:
      print('unsuported HTTP Method')
print('\n')

    #   lower

print('Metodos de Envio (Menu)')
print('get')
print('post')
print('put')
print('delete')
print('salir')
Method=input(' ingrese una opcion: ')
match Method.lower():
    case 'get':
      print('Fetching resource...')
    case 'post':
      print('Creating resource...')
    case 'put':
      print('updating resource...')
    case 'delete':
      print('Deleting resource...')
    case _:
      print('unsuported HTTP Method')

# While
print('Metodos de Envio (Menu)')
print('1. GET')
print('2. POST')
print('3. PUT')
print('4. DELETE')
print('5. SALIR')
Method=input(' ingrese una opcion: ')
while (Method!='5'):
    match Method:
      case '1':
        print('Fetching resource...')
    

      case '2':
        print('Creating resource...')
     

      case '3':
        print('updating resource...')
     

      case '4':
        print('Deleting resource...')
      

      case '5':
        print('Usted ha decidido Salir')
     

      case _:
        print('unsuported HTTP Method')

    Method=input(' ingrese otra opcion: ')

