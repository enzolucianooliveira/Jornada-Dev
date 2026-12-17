tempo_estudo = int(input("Quanto tempo você estudou hoje?: "))

horas = tempo_estudo // 60
minutos = tempo_estudo % 60

if minutos == 0 and horas > 1:
    print (f"Você estudou por {horas} horas")
elif horas == 1 and minutos == 0:
    print(f"Você estudou por {horas} hora")
elif horas == 1:
    print(f"Você estudou por {horas} hora e {minutos} min")
else:
    print(f"Você estudou por {horas} horas e {minutos} min")