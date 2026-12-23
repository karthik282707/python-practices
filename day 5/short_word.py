s=input()
word=s.split()
short=word[0]
for i in word:
    if len(i)<len(short):
        short=i
print(short)
    