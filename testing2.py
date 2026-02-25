import tkinter as tk
from tkinter import messagebox


class Testing:

    def __init__(self):

        self.root = tk.Tk()
        self.root.geometry("700x700")

        self.root.title("GUI Testing.")

        self.count = 0

        self.icon = tk.PhotoImage(file='yeah2.png') 
        self.root.iconphoto(True, self.icon)

        self.root.config(background="#BAE0E0")

        self.label = tk.Label(self.root, 
                              text="Hello World.", 
                              font=('Arial', 18, 'bold'), 
                              fg='#00FF00', 
                              bg='#000000', 
                              relief='raised', 
                              bd=10, 
                              padx=20, 
                              pady=20,
                              image=self.icon,
                              compound='bottom')
        self.label.pack()
        #self.label.place(x=100, y=100)

        self.button = tk.Button(self.root,
                                text="Click me.",
                                command=self.click,
                                font=('Comic Sans', 15),
                                fg='#00ff00',
                                bg='#000000',
                                activeforeground='#000000',
                                activebackground='#00ff00',
                                state='active',
                                image=self.icon,
                                compound='bottom')
        self.button.pack()

        self.entry = tk.Entry(self.root,
                              font=('Comic Sans', 30),
                              fg='#00ff00',
                              bg='#000000')
        #self.entry.insert(0, 'SpongeBob')
        #self.entry.config(show='*')
        self.entry.pack(side='left')

        self.submit_button = tk.Button(self.root,
                                       text="Submit",
                                       command=self.submit)
        self.submit_button.pack(side='right')

        self.delete_button = tk.Button(self.root,
                                       text="Delete",
                                       command=self.delete)
        self.delete_button.pack(side='right')

        self.backspace_button = tk.Button(self.root,
                                       text="Backspace",
                                       command=self.backspace)
        self.backspace_button.pack(side='right')
        
        #broken
        self.checkbox = tk.Checkbutton(self.root,
                                           text="I agree.",
                                           variable='x',
                                           onvalue=1,
                                           offvalue=0,
                                           command=self.display)
        self.checkbox.pack()

        self.x = tk.IntVar()
        #broken
        

        self.root.mainloop()

    def click(self):
        global count
        self.count+=1
        print(self.count)

    def submit(self):
        self.username = self.entry.get()
        print("Hello "+ self.username)
        #self.entry.config(state='disabled')

    def delete(self):
        self.entry.delete(0, tk.END)

    def backspace(self):
        self.entry.delete(len(self.entry.get())-1, tk.END)
    
    #broken
    def display(self):
        if(self.x.get() == 1):
            print("You agree!")
        else:
            print("You don't agree.")
    #broken
    
Testing()