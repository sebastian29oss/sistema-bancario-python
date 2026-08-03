#Base de datos de usuarios.
#Cada usuario tiene su contraseña y su saldo.

usuarios = {
    "sebas": {
        "contraseña": "123",
        "saldo": 50000
    },
    "juan": {
        "contraseña": "456",
        "saldo": 30000
    },
    "jose": {
        "contraseña": "jose2258",
        "saldo": 199999000
    },
    "isabella": {
        "contraseña": "isa987",
        "saldo": 99999999999999999999999999
    },
    "didier": {
        "contraseña": "fotocopia21",
        "saldo": 900
    },
    "maria" : {
        "contraseña": "888",
        "saldo" : 20000
    }
}
contador = 0
#Esta función valida el inicio de sesión.
def validacion():
    global contador
    while True:
        usuario = input("¿Cuál es su usuario?: ")
        if usuario in usuarios:
            contra= input("¿Cuál es su contraseña?: ")
            if contra == usuarios[usuario]["contraseña"]:
                print("Bienvenido..")
                contador = 0
                return usuario
            
            else:
                contador +=1
                print(f"Contraseña incorrecta, intento {contador} de 3")
                if contador ==3:
                    print("Cuenta bloqueada.")
                    exit()
        else:
           print("Ese usuario no existe")
        
#Muestra el menú principal de iniciar sesión.
def mostrar_menu():
    print("¿bienvenido que te gustaría hacer?")
    print("1. Ver saldo")
    print("2. retirar")
    print("3. Consignar")
    print("4. enviar dinero a otra cuenta")
    print("5. salir")
    print("6. cerrar sesión")
    
#Muestra el saldo del usuario que inició sesión.   
def ver_saldo():
    print(usuarios[usuario_actual]["saldo"])
    
#Permite retirar dinero validando que el dato sea correcto
#Y que el usuario tenga el saldo suficiente    
def retirar_dinero():
    while True:
        try:
            retiro = int(input("¿Cual es la cantidad a retirar?:  "))
            if retiro <= usuarios[usuario_actual]["saldo"] and retiro >0:
                print("Retiro exitoso.")
                usuarios[usuario_actual]["saldo"] -= retiro
                print(f"Tu nuevo saldo es: {usuarios [usuario_actual]["saldo"]}")
                return
            elif retiro <=0:
                print("cantidad inválida.")
        
            else:
                print("saldo insuficiente")
        except ValueError:
            #si escriben ketras en vez de un número,
            #Vuelve a pedir la cantidad.
            print("Eso no es un dato válido")

#Permite consignar dinero al usuario.
def consignar_dinero():
    while True:
        try:
            consignacion = int(input("Ingrese la cantidad a consignar:  "))
    
        
            if consignacion >0:
                print("Consignación exitosa.")
                usuarios[usuario_actual]["saldo"] += consignacion
                print(f"Tu nuevo saldo es: {usuarios [usuario_actual]["saldo"]}")
                return
            else:
                print("cantidad invalida")
        except ValueError:
            #Si el dato no es un número,
            #vuelve a pedir la cantidad.
            print("Esa cantidad no es válida")
        
#Envía dinero de un usuario a otro.   
def enviar_dinero():
    while True:
        
            
        quien= input("A quién le vas a consignar?:  ")
        #Verifica que el usuario exista
        #Y que no se esté enviando dinero a sí mismo.
        if quien in usuarios and quien != usuario_actual:
            
            while True:
                try:
                        
                
                    enviar = int(input("Ingrese la cantidad a enviar:  "))
                    if enviar <= usuarios[usuario_actual]["saldo"] and enviar > 0:
                        print("Envío exitoso.")
                        usuarios[usuario_actual]["saldo"] -= enviar
                        usuarios[quien]["saldo"] += enviar
                        print(f"Tu nuevo saldo es: {usuarios [usuario_actual]["saldo"]}")
                        return
                    elif enviar <=0:
                        print("cantidad invalida")
                    else:
                        print("saldos insuficientes")
                except ValueError:
                    #Si escribe algo diferente a un número,
                    #Vuelve a pedir la cantidad.
                    print("Ingrese una cantidad válida")
                    
        elif quien == usuario_actual:
            print("ERROR, No puedes enviarte dinero a tí mismo.")
        else:
            print("Usuario invalido, intentelo de nuevo")
            
#El programa se mantiene ejecutándose
#hasta que el usuario decida salir.      
    
while True:
    usuario_actual = validacion()
    #mientras el usuario tenga la sesión abierta,
    #Seguirá viendo el menú.
    while True:
    
            
        mostrar_menu()
        
        try:
            
            opcion = int(input("ingrese la opción:  "))
            if opcion ==1:
                ver_saldo()
            
            elif opcion == 2:
                retirar_dinero()
            
            elif opcion == 3:
                consignar_dinero()
            
            elif opcion == 4:
                enviar_dinero()
            
            elif opcion == 5:
                print("Saliendo.....")
                exit()
            elif opcion ==6:
                print("Sesión cerrada correctamente")
                break
            else:
                print("Opción invalida.")
        
        except ValueError:
            print("Escriba una opción válida")
            
