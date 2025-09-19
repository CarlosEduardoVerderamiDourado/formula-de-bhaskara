import math

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

delta = (b**2) - 4*a*c

if a == 0 :
    print('Nao coloque o  valor de A = 0');
else:
    if delta < 0:
        print('Rais de dalte inesistente');
    elif delta == 0:
        x = -b / (2*a)
        print("Raiz dupla:", x)
    else:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        print("Raízes:", x1, "e", x2)