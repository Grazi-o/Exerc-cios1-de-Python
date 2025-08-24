print(120* '-')
print('Programa que calcula os custos de um carro alugado')

#criando duas variáveis, uma para guardar a quantidade de Km percorrido e outra para a quantidade de dias percorridos
qtdKm = int(input("Digite a quantidade de Km percorrido: "))
qtdDias = int(input("Digite a quantidade de dias pelos quais o carro foi alugado: "))

#para calcular o preço a ser pago é preciso somar o produto de 60 (preço já definido) pela quantidade dos dias que o carro foi alugado por 0.15 (preço já definido) multiplicado pela quantidade de Km percorrido
custo = (qtdDias * 60) + (qtdKm * 0.15)

print(f'O preço a ser pago pelo carro alugado é de R${custo:.2f}')