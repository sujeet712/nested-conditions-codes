d = int(input())
score = 0

first_40 = 2*40
next_20 = 20*4
next_60 = 60*6

b = 50

if  d <=40:
   score = d*2
elif  41 <= d < 60:
    score = first_40 + (d-40)*4
elif  61 <= d < 120:
    score = first_40 + next_20 + (d - 60)*6
else:
    score = first_40 + next_20 + next_60 + (d - 120)*8
print(score+b)
    
    
    
