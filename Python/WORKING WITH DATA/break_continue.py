a = [1,2,3,4, "a", 5,6,7]

for i in a:
    if type(i) == type('b'):
        break # stop the loop
    else:
        print(i)
print("----")
for i in a:
    if type(i) == type('b'):
        continue # skip the current iteration
    else:
        print(i)