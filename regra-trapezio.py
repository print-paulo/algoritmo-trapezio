fimAnos = 4

valor1 = 1000
valor2 = 200

h = (fimAnos - 0) / 4

y = []

for i in range(0, fimAnos + 1):
    if i == 0 or i == fimAnos:
        y.append(valor1 + valor2 * i)
    else:
        y.append((valor1 + valor2 * i) * 2)
        
resultadoTrapezio = sum(y) * h / 2

print(resultadoTrapezio)