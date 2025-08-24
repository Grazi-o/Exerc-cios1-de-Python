print(120 * '-')
print('Programa que fala o preço de um produto após a aplicação de 5 por cento de desconto')

#criando a variável para guardar o preço
preco = int(input("Digite o preço do produto: R$"))
#para calcular o preço do produto com o desconto, basta subtrair o preço cheio pelo preço dividido por 20, que é a mesma coisa que a porcentagem de 5
desconto = preco - (preco / 20)

print(f'O produto fica R${desconto:.2f} com desconto de 5%')

