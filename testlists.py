Students=[{"name":"Tejas", "Score": 40},
          {"name":"Alice", "Score": 80},
          {"name":"Paul", "Score": 50},
          {"name":"Loki", "Score": 65},
          {"name":"Thor", "Score":85}]


total=0
for student in Students:
    total+=student["Score"]
classaverage=total/len(Students)
print(classaverage)



