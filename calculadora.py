def calculadora (n1, n2, operacao):
    if operacao == "soma":
        return n1 + n2
    elif operacao == "subtração":
        return n1 - n2
    elif operacao == "multiplicação":
        return n1 * n2
    elif operacao == "divisão":
        if n2 == 0:
            return ("O numéro digitado dever ser maior do que 0.")
        return n1 / n2

#Seja bem vindo a calculadora virtual 
    
operacao = input("Escolha entre as 4 operações: soma, subtração, divisão e muliplicação: ")

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: ")) 

resultado = calculadora(n1, n2, operacao)
                        
print(resultado)


