saldo = 5.00
ejecutando = True

print(" BIENVENDO A LA MÁQUINA DE SNACKS ")
print("Saldo inicial: 5.00 Bs.")

while ejecutando == True:
    print("\n MENÚ DE LA MÁQUINA")
    print("Saldo disponible:", saldo, "Bs.")
    print("1. Papas ........ 1.50 Bs.")
    print("2. Chocolates ... 2.00 Bs.")
    print("3. Refresco ..... 2.50 Bs.")
    print("4. Salir")
    
    opcion = input("\nSeleccione una opción (1-4): ")
    
    
    compra_exitosa = False
    precio_producto = 0.0
    nombre_producto = ""
    
    
    if opcion == "1":
        nombre_producto = "Papas"
        precio_producto = 1.50
        compra_exitosa = True
    elif opcion == "2":
        nombre_producto = "Chocolates"
        precio_producto = 2.00
        compra_exitosa = True
    elif opcion == "3":
        nombre_producto = "Refresco"
        precio_producto = 2.50
        compra_exitosa = True
    elif opcion == "4":
        print("\nGracias por usar la máquina.")
        ejecutando = False
    else:
        print("\nOpción incorrecta. Intente de nuevo.")
        
    
    if compra_exitosa == True:
        if saldo >= precio_producto:
            saldo = saldo - precio_producto  
            print("\n¡Compra exitosa! Aquí tiene sus:", nombre_producto)
            print("Saldo restante:", saldo, "Bs.")
          
            if saldo <= 0:
                print("Ya no le queda saldo disponible.")
                ejecutando = False
            else:
              
                print("\n¿Desea seguir comprando?")
                respuesta = input("Presione 's' para SÍ o cualquier otra tecla para NO: ")
                
                if respuesta == "s" or respuesta == "S":
                    print("Regresando al menú...")
                else:
                    print("Decidió salir.")
                    ejecutando = False
        else:
            print("\nNo tiene dinero suficiente para:", nombre_producto)
            print("Cuesta:", precio_producto, "Bs. y usted tiene:", saldo, "Bs.")

print("\nSu cambio es:", saldo, "Bs.")
print(" VELVA PRONT")