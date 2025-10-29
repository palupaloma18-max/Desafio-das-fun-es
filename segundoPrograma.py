def tabuada():
    for i in range (1, 11):
        resultado = num * i 
        print(f"{num} X {i} = {resultado}")


num = int(input("Digite um número: "))

tabuada()