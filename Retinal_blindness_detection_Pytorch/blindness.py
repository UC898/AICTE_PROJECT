# Importing all packages
from tkinter import *
import tkinter.ttk as ttk  # Change this import
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import mysql.connector
from tkinter.filedialog import askopenfilename, asksaveasfilename
import mysql.connector as sk
from model import *
import matplotlib.pyplot as plt
import numpy as np

print('GUI SYSTEM STARTED...')
#---------------------------------------------------------------------------------

def LogIn():
    username = box1.get()

    u = 1

    if len(username) == 0:
        u = 0
        messagebox.showinfo("Error", "You must enter something Sir")

    if u:
            password = box2.get()

            if len(password):
                query = "SELECT * FROM THEGREAT"

                sql.execute(query)

                data = sql.fetchall()

                g = 0
                b = 0

                for i in data:
                    if i[0] == username:
                        g = 1
                    if i[1] == password:
                        b = 1


                if g and b:
                    messagebox.showinfo('Hello Sir', 'Welcome to the System')
                else:
                    messagebox.showinfo('Sorry', 'Wrong Username or Password')

                global y
                y = True
            else:
                messagebox.showinfo("Error", "You must enter a password Sir!!")

def OpenFile():
    username = box1.get()
    if y:
        try:
            a = askopenfilename()
            print(a)
            value, classes = main(a)
            messagebox.showinfo("your report", ("Predicted Label is ", value, "\nPredicted Class is ", classes))

            query = 'UPDATE THEGREAT SET PREDICT = "%s" WHERE USERNAME = "%s"'%(value, username)

            sql.execute(query)
            #print(query)
            connection.commit()

            #------********************Only use when required to send message
            #send(value, classes)
            #------*********************************************************
            image = Image.open(a)
            # plotting image
            file = image.convert('RGB')
            plt.imshow(np.array(file))
            plt.title(f'your report is label : {value} class : {classes}')
            plt.show()
            #print(image)
            print('Thanks for using the system !')
            #fn, text = os.path.splitext(a) #fn stands for filename
        except Exception as error:
            print("File not selected ! Exiting..., Please try again")


    else:
        messagebox.showinfo("Hello Sir", "You need to Login first")


x = 0
y = False


def Signup():
    username = box1.get()
    password = box2.get()

    u = 1

    if len(username) == 0 or len(password) == 0:
        u = 0
        messagebox.showinfo("Error", "You must enter something Sir")

    if u:
        query1 = "SELECT * FROM THEGREAT"
        sql.execute(query1)

        data = sql.fetchall()

        z = 1

        for i in data:
            if i[0] == username:
                messagebox.showinfo("Sorry Sir", "This  username is already registered, try a new one")
                z = 0

        if z:
            query = "INSERT INTO THEGREAT (USERNAME, PASSWORD) VALUES('%s', '%s')" % (username, password)
            messagebox.showinfo("signed up", ("Hi ",username ,"\n Now you can login with your credentials !"))
            sql.execute(query)
            connection.commit()


#-----------------------------------------------------------------------------------------


connection = sk.connect(
    host="localhost",
    user="root",
    password="ms.marvel+spidey@616=2004",
    database="batch_db_new"
)

sql = connection.cursor()

# Create table if it doesn't exist
create_table_query = """
CREATE TABLE IF NOT EXISTS THEGREAT (
    USERNAME VARCHAR(255) PRIMARY KEY,
    PASSWORD VARCHAR(255) NOT NULL,
    PREDICT VARCHAR(255)
)
"""

try:
    sql.execute(create_table_query)
    connection.commit()
    print("Table created successfully")
except Exception as e:
    print(f"Error creating table: {str(e)}")

# Create main window with improved styling
root = Tk()
root.geometry('800x600')
root.title("Retinal Blindness Detection System")
root.configure(bg='#f0f0f0')  # Light gray background

# Create a main frame with padding
main_frame = ttk.Frame(root, padding="20")
main_frame.grid(row=0, column=0, sticky=(N, W, E, S))

# Configure style
style = ttk.Style()
style.configure('Title.TLabel', font=('Helvetica', 24, 'bold'), background='#f0f0f0')
style.configure('Header.TLabel', font=('Helvetica', 14), background='#f0f0f0')
style.configure('Custom.TButton', font=('Helvetica', 12))

# Title with better styling
title_label = ttk.Label(
    main_frame, 
    text="Retinal Blindness Detection System", 
    style='Title.TLabel'
)
title_label.grid(row=0, column=0, columnspan=3, pady=20)

# Create a frame for login inputs
login_frame = ttk.LabelFrame(main_frame, text="Login Details", padding="20")
login_frame.grid(row=1, column=0, columnspan=3, sticky=(W, E), pady=20)

# Username field
username_label = ttk.Label(
    login_frame, 
    text="Username:", 
    style='Header.TLabel'
)
username_label.grid(row=0, column=0, padx=5, pady=5, sticky=W)

username_entry = ttk.Entry(login_frame, width=30)
username_entry.grid(row=0, column=1, padx=5, pady=5)

# Password field
password_label = ttk.Label(
    login_frame, 
    text="Password:", 
    style='Header.TLabel'
)
password_label.grid(row=1, column=0, padx=5, pady=5, sticky=W)

password_entry = ttk.Entry(login_frame, show="•", width=30)
password_entry.grid(row=1, column=1, padx=5, pady=5)

# Button frame
button_frame = ttk.Frame(main_frame)
button_frame.grid(row=2, column=0, columnspan=3, pady=20)

# Styled buttons
signup_btn = ttk.Button(
    button_frame, 
    text="Sign Up", 
    command=Signup, 
    style='Custom.TButton', 
    width=15
)
signup_btn.grid(row=0, column=0, padx=10)

login_btn = ttk.Button(
    button_frame, 
    text="Login", 
    command=LogIn, 
    style='Custom.TButton', 
    width=15
)
login_btn.grid(row=0, column=1, padx=10)

upload_btn = ttk.Button(
    button_frame, 
    text="Upload Image", 
    command=OpenFile, 
    style='Custom.TButton', 
    width=15
)
upload_btn.grid(row=0, column=2, padx=10)

# Status frame for messages
status_frame = ttk.LabelFrame(main_frame, text="Note:", padding="10")
status_frame.grid(row=3, column=0, columnspan=3, sticky=(W, E), pady=20)

status_label = ttk.Label(
    status_frame, 
    text="See Clearly, Manage Diabetes: Early detection and treatment can save your vision", 
    style='Header.TLabel'
)
status_label.pack()

# Make the window resizable
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

# Update references to entry widgets
box1 = username_entry
box2 = password_entry

root.mainloop()

# filepath: c:\Users\DELL\Desktop\Retinal_blindness_detection_Pytorch\model.py
import torch
from torchvision.models import resnet18

def load_model(path):
    # Load the checkpoint
    checkpoint = torch.load(path, map_location='cpu', weights_only=False)

    # Initialize the model (ensure it matches the architecture used during training)
    model = resnet18()

    # Load the state dictionary from the checkpoint
    model.load_state_dict(checkpoint['model_state_dict'])

    return model

def inspect_checkpoint(path):
    checkpoint = torch.load(path, map_location='cpu', weights_only=False)
    print("Checkpoint keys:", checkpoint.keys())
