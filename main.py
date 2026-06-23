from tkinter import *
import tkinter as tk
import customtkinter
from tkinter import ttk

import pywinstyles
from PIL import Image, ImageTk
import random

from pywinstyles import set_opacity

customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

w = 1920
h = 1080
name_list = []
asked = []
score = 0
is_clicked = False


class Menu:
    def __init__(self, parent):
        self.parent = parent
        self.root = root
        self.scrollable_frame = customtkinter.CTkScrollableFrame(
            self.parent,
            width=1920,
            height=1080
        )
        self.scrollable_frame.pack(fill="both", expand=True)
       # self.main_frame = tk.Frame(root)
        #self.main_frame.pack(fill="both", expand=True)

   #     self.my_canvas = tk.Canvas(self.main_frame)
    #    self.my_canvas.pack(side="left", fill="both", expand=True)
#
 #       self.scrollbar = ttk.Scrollbar(self.main_frame, orient="vertical", command=self.my_canvas.yview)
  #      self.scrollbar.pack(side="right", fill="y")

   #     self.my_canvas.configure(yscrollcommand=self.scrollbar.set)
    #    self.scrollable_frame = tk.Frame(self.my_canvas)
     #   self.my_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
      #  self. scrollable_frame.bind("<Configure>", lambda e: self.my_canvas.configure(scrollregion=self.my_canvas.bbox("all")))

        background_color = "#cc3628"

        root.overrideredirect(True)


        self.original_bg_image = Image.open("Screenshot 2026-05-18 124046.png")
        self.bg_photo = ImageTk.PhotoImage(self.original_bg_image)
        self.bg_label = Label(self.scrollable_frame, image=self.bg_photo)
        self.bg_label.image = self.bg_photo
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)




        self.bar = Label(self.scrollable_frame,width=1080, height=4, bg="#153c7d")
        self.bar.place(x=0,y=0)
        #self.image2 = Image.open('Falcon.png')
        #self.phoneix = ImageTk.PhotoImage(self.image2)
        #self.canvas.create_image(150,150,image=self.phoneix)
        #self.image_label = Label(parent, image=self.phoneix, width=420, height = 410, borderwidth=0, border=0)
        #self.image_label.image = self.phoneix
        #self.image_label.place(x=11, y=100)

        self.text = Label(self.scrollable_frame,text="Mount Roskill Grammar", font=("arial",30,"underline","bold"),bg="#cc3628",)
        self.text.place(x=870, y=500)
        self. text2 = Label(self.scrollable_frame, font=("arial",20), bg="#cc3628",text="Mount Roskill Grammar was founded 1953 and began with a roll of 363 students, \n that intial started as a part of an auckland rugby union")
        self.text2.place(x=600, y=560)
        # Create button and image
        self.button = PhotoImage(file='button_menu (1).png')
        self.img = Label(self.scrollable_frame, borderwidth=0, width=200, bg="#cc3628" ,image=self.button,activebackground="#cc3628", activeforeground="white")
        self.img.place(x=60, y=470)

        self.button2 = PhotoImage(file='button_pita.png')
        self.img2 = Button(self.scrollable_frame, borderwidth=0, command=self.pita, width=200, bg="#cc3628", image=self.button2, activebackground="#cc3628", activeforeground="white")
        self.img2.place(x=60, y=540)

        self.button3 = PhotoImage(file='spec.png')
        self.img3 = Button(self.scrollable_frame, borderwidth=0, command=self.specials, width=200, bg="#cc3628", image=self.button3,
                           activebackground="#cc3628", activeforeground="white")
        self.img3.place(x=60, y=610)

        self.button4 = PhotoImage(file='button_main.png')
        self.img4 = Button(self.scrollable_frame, borderwidth=0, command=self.main,width=200, bg="#cc3628", image=self.button4,
                           activebackground="#cc3628", activeforeground="white")
        self.img4.place(x=60, y=680)

        self.button5 = PhotoImage(file='button_sides (1).png')
        self.img5 = Button(self.scrollable_frame, borderwidth=0, width=200, command=self.sides,bg="#cc3628", image=self.button5,
                           activebackground="#cc3628", activeforeground="white")
        self.img5.place(x=61, y=750)

        self.btn_order = PhotoImage(file='button_order (1).png')
        self.img_order = customtkinter.CTkButton(self.scrollable_frame, fg_color=("black"), command=self.order,corner_radius=100,height=65,width=10, border_width=3, bg_color="#153c7d")
        self.img_order.place(x=1070, y=0)

        self.parent.bind("<Configure>", self.resize_bg)

        self.quiz_frame = Frame(self.scrollable_frame, background=background_color)
        self.quiz_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

        self.content_frame = Frame(self.quiz_frame, background=background_color)
        self.content_frame.grid()
        self.bg_label.pack()


        self.info = Label(text="hi")

    def resize_bg(self, event):
        if event.widget == self.parent:
            new_image = self.original_bg_image.resize((event.width, event.height))
            self.bg_photo = ImageTk.PhotoImage(new_image)
            self.bg_label.config(image=self.bg_photo)
            self.bg_label.image = self.bg_photo

    #Chicken
    #Pita - Teriyaki


    #Fresh
    #plain
    #pita
    #with shredded chicken, fresh veggies, cheese, and yummy teriyaki sauce.
    def trueflase(self):
        global is_clicked
        is_clicked = True

    is_clicked = True

    def order(self):
        try:
            self.overlay.destroy()
        except:
            pass

        self.overlay = tk.Frame(self.parent, background="black")
        pywinstyles.set_opacity(self.overlay, value=9999)
        self.order_menu.place(x=0, y=0)


        self.order_menu = tk.Frame(
            self.overlay,
            width=300,
            height=1080,
            bg="white"
        )
        pywinstyles.set_opacity(self.order_menu, value=9999)
        self.order_menu.place(x=1620, y=0)

        self.overlay.lift()
        self.overlay.grab_set()

        self.overlay.bind("<Button-1>", self.close_overlay)

        self.order_menu.bind("<Button-1>", lambda e: "break")

    def close_overlay(self, event):
        if not hasattr(self, "order_menu"):
            return

        x = event.x_root
        y = event.y_root

        menu_x = self.order_menu.winfo_rootx()
        menu_y = self.order_menu.winfo_rooty()
        menu_w = self.order_menu.winfo_width()
        menu_h = self.order_menu.winfo_height()

        inside_menu = (
                menu_x <= x <= menu_x + menu_w and
                menu_y <= y <= menu_y + menu_h
        )

        if not inside_menu:
            self.overlay.destroy()
            self.overlay.destroy()

    def pita(self):
        self.background = Label(self.scrollable_frame,width=200, height=200, bg="#cc3628")
        self.background.place(x=600,y=500)
        self.image9 = PhotoImage(file='button.png')
        self.img9 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image9)
        self.img9.place(x=400, y=400)

        self.image12 = PhotoImage(file='button.png')
        self.img12 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image12)
        self.img12.place(x=800, y=800)

        self.image42 = PhotoImage(file='button.png')
        self.img42 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image42)
        self.img42.place(x=1200, y=1200)

    def main(self):
        self.background = Label(self.scrollable_frame,width=200, height=200, bg="#cc3628")
        self.background.place(x=600,y=500)

        self.image9 = PhotoImage(file='button.png')
        self.img9 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image9)
        self.img9.place(x=400, y=400)

        self.image12 = PhotoImage(file='button.png')
        self.img12 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image12)
        self.img12.place(x=500, y=400)

        self.image42 = PhotoImage(file='button.png')
        self.img42 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image42)
        self.img42.place(x=700, y=400)

    def sides(self):
        self.background = Label(self.scrollable_frame,width=200, height=200, bg="#cc3628")
        self.background.place(x=600,y=500)


        self.image9 = PhotoImage(file='button.png')
        self.img9 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image9)
        self.img9.place(x=400, y=400)

        self.image12 = PhotoImage(file='button.png')
        self.img12 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image12)
        self.img12.place(x=800, y=800)

        self.image42 = PhotoImage(file='button.png')
        self.img42 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image42)
        self.img42.place(x=1500, y=400)

    def specials(self):
        self.background = Label(self.scrollable_frame,width=200, height=200, bg="#cc3628")
        self.background.place(x=600,y=500)

        self.image9 = PhotoImage(file='button.png')
        self.img9 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image9)
        self.img9.place(x=400, y=800)

        self.image12 = PhotoImage(file='button.png')
        self.img12 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image12)
        self.img12.place(x=800, y=400)

        self.image42 = PhotoImage(file='button.png')
        self.img42 = Label(self.scrollable_frame,borderwidth=100, width=200, bg="#cc3628", image=self.image42)
        self.img42.place(x=1500, y=400)


if __name__ == "__main__":
        root = tk.Tk()
        root.geometry("1920x1080")
        root.minsize(10,10)
        root.maxsize(1920,1080)
        root.iconbitmap("Falcon.png")
        root.title("General Knowledge Quiz")
        root.configure(bg="#800517")
        Menu_object = Menu(root)
        root.mainloop()

for x in range(9999):
    customtkinter.CTkScrollableFrame(Menu_object,)

import tkinter as tk


class App:
    def __init__(self, root):
        self.root = root
        self.root.geometry("400x300")

        # Create a new top-level window for our transparent elements
        self.overlay = tk.Toplevel(root)
        self.overlay.geometry("200x150+100+100")

        # Set opacity for the ENTIRE overlay window (0.0 = invisible, 1.0 = solid)
        self.overlay.attributes('-alpha', 0.6)

        # Element 1 inside the overlay
        self.label1 = tk.Label(self.overlay, text="Layered Element 1")
        self.label1.pack(pady=10)

        # Element 2 inside the overlay
        self.label2 = tk.Label(self.overlay, text="Layered Element 2")
        self.label2.pack(pady=10)


root = tk.Tk()
app = App(root)
root.mainloop()


import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Tkinter Scrollbar")


frame = ttk.Frame(root)
frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# create a scrollbar and add it to the frame
v_scrollbar = ttk.Scrollbar(frame)
v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# create a text widget and add it to the frame
text = tk.Text(frame, height=8)
text.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, )

# configure scrollbar
text['yscrollcommand']=v_scrollbar.set
v_scrollbar.config(command=text.yview)

# insert some text into the text widget
text.insert(tk.END, "\n" * 20)

root.mainloop()


