import random
num= random.randint(1, 100)
if num >=60:
    clasificacion = "Aprobado"
    print("La clasificacion es ", clasificacion)
    if num >=90 and num <=100:
        clasificacion = "Excelente"
        print("El numero es ", num)
        print("La clasificacion es ", clasificacion)
    if num >=80 and num <=90:
        clasificacion = "Muy bueno"
        print("El numero es ", num)
        print("La clasificacion es ", clasificacion)
    elif num >=70 and num <=80:
        clasificacion = "Aprobado"
        print("El numero es ", num)
        print("La clasificacion es ", clasificacion)
    elif num >=60 and num <=70:
        clasificacion = "Recuperacion"
        print("El numero es ", num)
        print("La clasificacion es ", clasificacion)
else:
    clasificacion = "Reprobado"
    print("El numero es ", num)
    print("La clasificacion es ", clasificacion)    