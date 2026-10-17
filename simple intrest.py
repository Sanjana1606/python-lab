principle = float(input("enter the principle amount ="))
rate = int(input("enter rate = "))
time = int(input("enter the time in years = "))
simple_intrest = (principle + rate + time)/100
total_amount = (principle + simple_intrest)
print("simple intrest = " , simple_intrest)
print("total amount =", total_amount)
