# Peça ao usuário para digitar 3 notas e armazene em uma lista. Depois, calcule a média dessas notas.

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
notas = [nota1, nota2, nota3]
media = (nota1 + nota2 + nota3)/3 
print(f'Sua média é: {media}')

