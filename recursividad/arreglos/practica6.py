    #1   2   3    4  5   6   7  8    9   10  11  12
mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
dias31 = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31]
dias30 = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30]
dias28 = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28]

nombres_meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

numero_mes = int(input("Introduce el número del mes (1-12): "))

if  numero_mes == 12:

    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias31}")

elif numero_mes == 11:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias30}")
elif numero_mes == 10:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias31}")
elif numero_mes == 9:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias30}")    
elif numero_mes == 8:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias31}")
elif numero_mes == 7:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias31}")
elif numero_mes == 6:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias30}")
elif numero_mes == 5:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias31}")
elif numero_mes == 4:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias30}")    
elif numero_mes == 3:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias31}")
elif numero_mes == 2:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias28}")
elif numero_mes == 1:
    nombre_mes = nombres_meses[numero_mes - 1]
    dias = mes[numero_mes - 1]
    
    print(f"{nombre_mes} tiene {dias} días.{dias31}") 
else:
    print("Número de mes no válido. Debe estar entre 1 y 12.")
