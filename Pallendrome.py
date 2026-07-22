word=input("Enter your word :")#cat
rev=""
for ch in word:
    rev=ch+rev
print("reverse Word",rev)
print("orginal Word",word)
if(rev==word):
    print("Pallindrome")
else:
    print("Not Pallindrome")