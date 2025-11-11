from random import choice

animals=(['dog', 'cat', 'rabbit'])
a,b,c = animals
print(a)
print(b)
print(c)
print(animals)
choice=input("enter your choice")
if choice == 'a':
    print(a)
elif choice == 'b':
    print(b)
elif choice == 'c':
    print(c)
else:
    print("choose a valid option")


names=('goku', 'ichigo', 'naruto', 'luffy')
a,b,c,d=names
while True:
   choice=input("enter your choice")

   if choice == 'a':
    print(a)
   elif choice == 'b':
    print(b)
   elif choice == 'c':
    print(c)
   elif choice == 'd':
    print(d)
   else :
     print("choose a valid option")