monto = int(input("INTRODUZCA MONTO A RETIRAR"))
if monto % 10 == 0:
    
    moneda = int(input("INTRODUZCA EL TIPO DE MONEDA; 1 Bs, 2 $"))
    if moneda == 1:
        if monto > 10000:
            print("CANTIDAD EXCEDE LIMITE DIARIO ( MAXIMO 10.000 Bs)")
    else:
            print("CANTIDAD PERMITIDA")
elif moneda == 2:
    if monto > 500:
            print("CANTIDAD EXCEDE LIMITE DIARIO ( MAXIMO 500 %)")
    else:
        print("CANTIDAD PERMITIDA")
else:
    print("MONTO NO COMPATIBLE CON DENOMINACIONES DISPONIBLES")
     
    cuenta = int(input("INTRODUZCA EL TIPO DE CUENTA: 1 AHORRO, 2 CORRIENTE"))
    if  cuenta == 1:
                print("NO HAY COMISIÓN")
    elif    cuenta == 2:
                print("AVISO: SE APLICA UNA COMISIÓN, POR CUENTA CORRIENTE")
    else:
        print("TIPO DE CUENTA INVÁLIDA")
        
       
        # MATCH CASE
        
    match "TIPO_CUENTA": # 1 Ahorro, # 2 Corriente
            case 1:
                print("CUENTA AHORRO, SIN COMISIÓN")
                total = monto
            case 2:
                print("CUENTA CORRIENTE + COMISIÓN 5 %")
                total = monto *0.05
            case _:
                print("ERROR: TIPO DE CUENTA INVÁLIDA")
                
                
        # DESGLOSE DE BILLETES
            
    cantidad_100 = monto // 100
    residuo = monto % 100
            
    cantidad_50 = residuo // 50
    residuo =  residuo % 50
            
    cantidad_20 = residuo // 20
    residuo = residuo % 20
        
    cantidad_10 = residuo // 10
    resiudo = residuo % 10
        
        # MOSTRAR RESULTADO
         
    print(f"Billetes de 100: [Cantidad:100]")
    print(f"Billetes de 50: [Cantidad:50]")
    print(f"Billetes de 20 [Cantidad_20]")
    print(f"Billetes de 10: [Cantidad:10]")