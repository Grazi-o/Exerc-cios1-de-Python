print(120 * '-')
print('Programa que calcula a quatidade de tinta precisa para uma parede de acordo com sua largura e altura em metros')

#criando duas variáveis, uma para guardar o valor da largura e outra para a altura
largura = int(input("Digite a largura: "))
altura = int(input("Digite a altura: "))
#calculando a área
area = largura * altura

#mostrando a área da parede e falando quanto de tinta será necessária, no qual dividimos a área concebida por dois, pois a cada 2 metros quadrados de área é adequado 1 litro de tinta 
print('Para pintar os', area, 'metros quadrados da parede serão necessários', area / 2, 'litros de tintas')