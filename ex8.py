print(120* '-')
print('Programa que coloca aumento de 15 por cento no salário de um funcionário')

#criando a variável para guardar o salário
salario = int(input("Digite o salário do funcionário: R$"))
#para achar o novo salario somamos o salário inteiro pelo salário em multiplicado po 15 e depois dividimos por 100, para saber o valor da porcentagem aplicada ao salário
novoSalario = salario + ((salario * 15) / 100)

print(f'O novo salário do funcionário será de R${novoSalario:.2f}')