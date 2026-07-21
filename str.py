txt=(input("Enter the text you want reversed : "))
rev=""
for i in txt:
    rev=i+rev
print("The reverse of", txt, "is", rev)