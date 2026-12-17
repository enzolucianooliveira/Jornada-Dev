tempo_estudo = int(input("Quanto tempo você estudou hoje?: "))

horas = tempo_estudo // 60
minutos = tempo_estudo % 60


print(f"Você estudou por {horas} horas e {minutos} min")