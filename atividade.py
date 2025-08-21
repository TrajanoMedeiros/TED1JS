# Inicializa as listas e variáveis para os dados
alturas = []
generos = []
masculinos = []
femininos = 0

# Coleta os dados de 15 pessoas
for i in range(15):
    altura = float(input(f"Digite a altura da {i+1}ª pessoa (em metros): "))
    genero = int(input(f"Digite o gênero da {i+1}ª pessoa (1 para Masculino, 2 para Feminino): "))

    alturas.append(altura)
    generos.append(genero)

    if genero == 1:
        masculinos.append(altura)
    elif genero == 2:
        femininos += 1

# Cálculos dos resultados
maior_altura = max(alturas)
menor_altura = min(alturas)

media_masculino = sum(masculinos) / len(masculinos) if masculinos else 0

# Exibição dos resultados
print(f"\nResultados:")
print(f"A maior altura do grupo é: {maior_altura:.2f} metros")
print(f"A menor altura do grupo é: {menor_altura:.2f} metros")
print(f"A média de altura dos homens é: {media_masculino:.2f} metros")
print(f"O número de mulheres no grupo é: {femininos}")
