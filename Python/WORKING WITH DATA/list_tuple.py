a = [1,2,3, 'Naim', 'Fahim', 8.9, 3.4]
#list is mutable

a[0] = 100

a.append([1,2,3]) #add new element at the end
a.insert(1, 'new') #insert new element at index 1

#print(a.index(3)) #2 #return index of first occurance of 3
a.reverse() #reverse the list

tuple() #immutable
t = (1,2,3)
#t[0] = 100 #error
print(t)

t_r = tuple(reversed(t))
print(t_r)

print(a)
print(a[-1])
print(len(a))



#s = "Hello" -->['H', 'e', 'l', 'l', 'o']

s = "Hello"
print(list(s))

