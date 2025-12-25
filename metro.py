def min_cost(n, x, y, k, z):
    cost1 = n * x
    cost2 = n * y
    groups = n // k
    rest = n % k
    cost3 = groups * z + rest * min(x, y)
    return min(cost1, cost2, cost3)

n = int(input("Кількість пасажирів: "))
x = int(input("Ціна звичайного квитка: "))
y = int(input("Ціна безлімітного квитка: "))
k = int(input("Людей у групі: "))
z = int(input("Ціна групового квитка: "))

print("Мінімальна вартість:", min_cost(n, x, y, k, z))

input("Натисніть Enter, щоб вийти...")
