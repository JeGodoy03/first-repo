#Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu PREÇO NORMAL e CONDIÇÃO DE PAGAMENTO:
#À vista dinheiro/cheque: 10% de desconto
#À vista no cartão: 5% de desconto
#Em até 2x no cartão: Preço normal
#3x ou mais no cartão: 20% de juros

print('-=-'*20)
print('BEM-VINDO!')
print('Forma de Pagamento')
print('-=-'*20)
produto = float(input('Digite o valor do produto: '))
forma_pagamento = int(input('Formas de pagamento \n[ 1 ] Para pagamento À VISTA em Dinheiro/Cheque digite \n[ 2 ]Para pagamento À VISTA no CARTÃO digite \n[ 3 ] Para pagamento PARCELADO no cartão em 2x digite \n[ 4 ] Para pagamento PARCELADO no cartão em 3x ou mais digite \nQual a forma de pagamento: '))
if forma_pagamento == 1:
    print('Pagamento à vista em dinheiro/cheque = Desconto de 10%')
    print('Seu valor para pagamento é: {:.2f}'.format(produto-(produto/100)*10))
    print('Pagamento finalizado com sucesso!')
elif forma_pagamento == 2:
    print('Pagamento à vista em cartão = Desconto de 5%')
    print('Seu valor para pagamento é: {:.2f}'.format(produto-(produto/100)*5))
    print('Pagamento finalizado com sucesso!')
elif forma_pagamento == 3:
    print('Pagamento parcelado em 2x')
    print('Seu valor para pagamento é: {:.2f} sem juros'.format(produto))
    print('Com parcelas de R${:.2f} ao mês.'.format(produto / 2))
    print('Pagamento finalizado com sucesso!')
elif forma_pagamento == 4:
    totparcela = int(input('Quantas parcelas deseja pagar:'))
    print('Pagamento parcelado em {}x'.format(totparcela))
    print('Seu produto terá um acréscimo de 20% de juros')
    print('Seu valor para pagamento é: {:.2f}'.format(produto + (produto / 100) * 20))
    print('Com parcelas de R${:.2f} ao mês.'.format((produto + ((produto *20)/100))/totparcela))
    print('Pagamento finalizado com sucesso!')
else:
    print('Pagamento inválido')
    print('Tente novamente')
print('Volte sempre!')
print('-=-'*20)
print('Obrigada por comprar conosco!')
print('É sempre um prazer atendê-lo!')
