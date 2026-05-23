n = int(input("Enter a number: "))
odds_under = [i for i in range(1, n) if i % 2]
odds = [i for i in range(1, n + 1) if i % 2]
fruits = ["apple", "banana", "cherry", "mango"]
cap_fruits = [f.capitalize() for f in fruits]
print(odds_under)
print(odds)
print(cap_fruits)

