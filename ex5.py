print(120 * '-')
print("Programa que transforma real em dólar e o resto é em real")

#criando a variável para guardar o valor
valor = int(input("Digite um valor em real: R$"))

#dividimos o valor por 5.10 para mostrar ele em dólar e em seguida pegamos o valor sem estar exato e subtraimos por ele exato, assim o que sobrar é real 
print("R$", valor, "é igual à: $", valor // 5.10, "e R$", (valor / 5.10) - (valor // 5.10))
