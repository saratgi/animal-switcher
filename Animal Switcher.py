# --- imports --- #
import tkinter as tk
from PIL import Image, ImageTk

# --- window --- #
root = tk.Tk()
root.title("Animal Switcher 🐾")
root.geometry("550x450+600+200")
root.config(bg="#FFC0CB")
root.iconbitmap("assets/icon.ico")

# --- state, variables, images --- #
# cat image
cat_img = Image.open("assets/cat.png")
cat_img = cat_img.resize((200, 200))
cat_img = ImageTk.PhotoImage(cat_img)

# dog image
dog_img = Image.open("assets/dog.png")
dog_img = dog_img.resize((200, 200))
dog_img = ImageTk.PhotoImage(dog_img)

# bunny image
bunny_img = Image.open("assets/bunny.png")
bunny_img = bunny_img.resize((300, 200))
bunny_img = ImageTk.PhotoImage(bunny_img)

# turtle image
turtle_img = Image.open("assets/turtle.png")
turtle_img = turtle_img.resize((200, 200))
turtle_img = ImageTk.PhotoImage(turtle_img)

current_animal = "cat"

# --- functions --- #

def switch_animal():
    global current_animal

    if current_animal == "cat":
       animal_img_label.config(image=dog_img)
       animal_img_label.image = dog_img
       current_animal = "dog"

    elif current_animal == "dog":
        animal_img_label.config(image=bunny_img)
        animal_img_label.image = bunny_img
        current_animal = "bunny"

    elif current_animal == "bunny":
        animal_img_label.config(image=turtle_img)
        animal_img_label.image = turtle_img
        current_animal = "turtle"

    else:
        animal_img_label.config(image=cat_img)
        animal_img_label.image = cat_img
        current_animal = "cat"

    update_button_text()

def update_button_text():
    if current_animal == "cat":
        button.config(text="Next: 🐕")
    
    elif current_animal == "dog":
        button.config(text="Next 🐰")

    elif current_animal == "bunny":
        button.config(text="Next 🐢")
    
    else:
        button.config(text="Next 🐈")

def on_enter(e):
    button.config(bg="#f8d7da", text="Click me")

def on_leave(e):
    button.config(bg="white")
    update_button_text()
    
# --- widgets --- #
animal_img_label = tk.Label(root, image=cat_img, bg="#FFC1CB")
animal_img_label.image = cat_img
animal_img_label.pack(pady=(80, 20))

button = tk.Button(root, text="Next animal 🐾", command=switch_animal, activebackground="#f8d7da", bd=0, font=("Lucida Handwriting", 16))
button.pack(pady=10)

button.bind("<Enter>", on_enter)
button.bind("<Leave>", on_leave)

# --- mainloop --- # 
root.mainloop()


