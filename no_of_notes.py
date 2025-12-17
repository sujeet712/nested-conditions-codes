a = int(input())

one_notes = a%5
b = a - one_notes
five_notes = int(b/5)

c = "5:"+str(five_notes)
print(c)
d = "1:"+str(one_notes)
print(d)

# 2
a = int(input())
notes5=a//5
notes1=a-5*notes5
print('5:'+ str(notes5))
print('1:'+ str(notes1))
