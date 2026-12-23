s=input()
seen =set()
for i in s:
   if i in seen:
      print(i)
      break
   else:
      seen.add(i)