nombre = input('¿Cual es tu nombre?: ')
edad = int(input('¿Cual es tu edad?: '))
altura = float(input("¿Cuanto mides?: "))

print(f'Hola {nombre}, tienes {edad} años y mides {altura} metros')
if edad > 80:
    print("Eres viejo")
elif edad < 30 and edad > 11:
    print("Eres joven")
elif edad <10:
    print('Eres un niño') 
    
if altura > 1.80:
    print('Eres alto')    
elif altura < 1.60:
    print("Eres baj@")