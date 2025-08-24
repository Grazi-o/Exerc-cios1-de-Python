print(120* '-')
print('Programa que transforma graus Celsius(°C) em graus Fahrenheit(°F)')

#criando a variável para guardar o graus celsius
celsius = int(input("Digite a temperatura em graus Celsius: "))
#a fórmula para calcular graus Fahrenheit(°F) a partir de graus Celsius(°C) é: (°C × 9/5) + 32
fahrenheit = (celsius * 1.8) + 32

print(f'A temperatura em Fahrenheit é °{fahrenheit:.2f}')


