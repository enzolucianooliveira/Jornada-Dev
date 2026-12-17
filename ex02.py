import sys

tempo_estudo = int(input("Quanto tempo você estudou hoje?: "))

if tempo_estudo < 0:
    print("Digite um número positivo")
    sys.exit(1)
else:
    pass

horas = tempo_estudo // 60
minutos = tempo_estudo % 60

# Bloco 1 - Horas
if horas == 0:
    qtd_horas = ""
elif horas == 1:
    qtd_horas = f"{horas} hora"
elif horas > 1:
    qtd_horas = f"{horas} horas"
else:
    qtd_horas = ""

# Bloco 2 - Minutos
if minutos == 0:
    qtd_min = ""
elif minutos >= 1:
    qtd_min = f"{minutos} min"
else:
    qtd_min = ""

#Bloco 3 - Juntando os blocos
if qtd_horas and qtd_min:
    print(f"Você estudou por {qtd_horas} e {qtd_min}")
elif qtd_horas:
    print(f"Você estudou por {qtd_horas}")
elif qtd_min:
    print(f"Você estudou por {qtd_min}")
else: 
    print("Você não estudou por nenhuma quantidade de tempo")