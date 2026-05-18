from tkinter import *
import random

root=Tk()
root.title("Password Genrater")
root.geometry("400x400")


label=Label(root)
arrey_3d=[[["0","1","2","3","4","5","6","7","8","9"],["Head","Tail"],["A","B","C","D","E","F","G","H","I"]]]
print(arrey_3d[0][2][3])


def new_password():
    random_1=random.randint(0, 9)
    random_2=random.randint(0,1)
    random_3=random.randint(0, 8)    
    
    letter_1=str(arrey_3d[0][0][random_1])
    letter_2=(arrey_3d[0][1][random_2])
    letter_3=(arrey_3d[0][2][random_3])
    
    label["text"]=letter_1+""+letter_2+""+letter_3
    
btn=Button(root,text="Genrate Password",command=new_password)
btn.place(relx = 0.5,rely = 0.3 , anchor=CENTER)    
    
label.place(relx=0.5 , rely=0.6 , anchor=CENTER)
    
    
root.mainloop()