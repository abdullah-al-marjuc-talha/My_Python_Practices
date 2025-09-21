a = "this is a string"

print(a[0])
print(a[15])
print(a[4])

print(len(a)) #len machine, len methoden
print([len(a) - 1]) #maximum index = total length - 1
print(a[len(a) - 1]) #last caracter printing

#print(a[16])

b = "RAHIM"
print(b[-2])
print(b[0])
print(b[-5])


#immutable data type
print(b[1])
b[1] = 'o'
print(b)