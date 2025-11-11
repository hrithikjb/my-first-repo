from tkinter import Variable

names=('goku', 'ichigo', 'naruto', 'luffy')
a,b,c,d=names
while True:
    choice =input("enter your choice 'a', 'b', 'c', 'd', or 'e' to exit")

    if choice == 'a':
        print(a)
    elif choice == 'b':
        print(b)
    elif choice == 'c':
        print(c)
    elif choice == 'd':
        print(d)
    elif choice == 'e':
        print("end")
        break
    else:
        print("END")
