print(120 * '-')
print("Programa que mostra o dobro, o triplo e a raiz quadrada de um número")

#criando a variável para guardar o número
numero = int(input("Digite um número:"))

#para saber o dobro, multiplicamos o 'numero' por 2, para saber o triplo, por 3. Já a raiz quadrada, elevamos o 'numero' a 0.5 (ou 1/2), assim descobrindo a raiz quadrada do número
print("O dobro do número é:", numero * 2)
print("O triplo do número é:", numero * 3)
print("A raiz quadrada do número é:", numero ** (1/2))