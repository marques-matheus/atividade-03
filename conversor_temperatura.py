temperatura = float(input("Digite a temperatura: "))
origem = input("Digite a unidade de origem (C/F/K): ").upper()
destino = input("Digite a unidade de destino (C/F/K): ").upper()

if origem == "C":
    celsius = temperatura
elif origem == "F":
    celsius = (temperatura - 32) * 5 / 9
else:
    celsius = temperatura - 273.15

if destino == "C":
    resultado = celsius
elif destino == "F":
    resultado = celsius * 9 / 5 + 32
else:
    resultado = celsius + 273.15

print(f"Resultado: {resultado:.2f} {destino}")
