'''python program to calculate compound interest'''
p = float(input("enter principal value: "))
r = float(input("enter rate of interest: "))
t = float(input("Enter time: "))

amount = p * (1 + r / 100) ** t
ci = amount - p

print("compound interest: ", ci)
