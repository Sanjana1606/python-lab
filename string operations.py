#Experiment 5: string operations
text = input("Enter a string: ")
print("First characters    :", text[0] if text else "Empty string")
print("Last letter    :", text[-1] if text else "Empty string")
print("First 5 characters   :", text[:5])
print ("Reversal string   :",text[::-1])

print("Uppercase :", text.upper())
print("Lowercase :",text.lower())

sub = input("Enter a character/substring to count :")
print("Occurance count: ",text.count(sub))

old = input("Enter a word to replace: ")
new = input("Enter a new word: ")
print("After replacement :", text.replace(old,new))
words = text.split()
print("Split words : ", words)
print("Joined with '-' :", "-" ,join(words))
start_sub = input("Enter starting substring to check: ")
end_sub = input("Enter ending substring to check:")
print("Start with given substring: ", text.startwith(start_sub))
print("Ends with given substring : ", text.endswith(end_sub))