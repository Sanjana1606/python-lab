mixed_one = ["apple", 10, 20,"juice"]
mixed_two = ["milkshake", 5, 25, "avacado", 35]
mixedlist = [mixed_one + mixed_two]
for item in mixedlist:
    if isinstance(item,(int,float)):
        mixed_one.append(item)
    else:
        mixed_two.append(item)
print(item)