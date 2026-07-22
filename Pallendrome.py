word=input("Enter your word :")#cat
rev=""
for ch in word:
    rev=ch+rev
print(rev)
if(rev==ch):
    print("Word is Pallindrome",word)
else:
    print("word is not pallendrome",word)