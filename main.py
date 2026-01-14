# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    import random
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_list = []

    [password_list.append(random.choice(letters)) for _ in range(random.randint(8, 10))]
    [password_list.append(random.choice(symbols)) for _ in range(random.randint(2, 4))]
    [password_list.append(random.choice(numbers)) for _ in range(random.randint(2, 4))]

    random.shuffle(password_list)
    password = "".join(password_list)

    password_entry.insert(0, password)
    print(f"Your password is: {password}")


# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():
    website_name = website_entry.get()
    email_used = email_entry.get()
    generated_password = password_entry.get()

    if len(website_name) == 0 or len(generated_password) == 0:
        messagebox.showerror(title="Oops 😐", message="Please don't leave any of the fields empty!")
    else:
        is_ok = messagebox.askokcancel(title=website_name,
                                       message=f"These are the details entered: \nEmail: {email_used} \nPassword: {generated_password} \nIs it Okay to save")

        if is_ok:
            with open("data.txt", "a") as data:
                data.write(f"{website_name} | {email_used} | {generated_password}\n")

                website_entry.delete(0, len(website_name))
                password_entry.delete(0, len(generated_password))


# ---------------------------- UI SETUP ------------------------------- #
import tkinter
from tkinter import messagebox

window = tkinter.Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)
window.minsize(width=500, height=300)

logo_img = tkinter.PhotoImage(file="logo.png")
canvas = tkinter.Canvas(width=200, height=200, highlightthickness=0)
canvas.create_image(100, 100, image=logo_img)
canvas.grid(column=1, row=0)

# website label
website_label = tkinter.Label(text="Website:")
website_label.grid(column=0, row=1)

# email label
email_label = tkinter.Label(text="Email/Username:")
email_label.grid(column=0, row=2)

# password label
password_label = tkinter.Label(text="Password:")
password_label.grid(column=0, row=3)

# website entry
website_entry = tkinter.Entry(width= 35)
website_entry.focus()
website_entry.grid(column=1, columnspan=2, row=1)

# email entry
email_entry = tkinter.Entry(width=35)
email_entry.insert(0, string="angelayu@gmail.com")
email_entry.grid(column=1, columnspan=2, row=2)

# password entry
password_entry = tkinter.Entry(width=18)
password_entry.grid(column=1, row=3)

# generate password button
generate_password_button = tkinter.Button(text="Generate Password", highlightthickness=0, command=generate_password)
generate_password_button.grid(column=2, row=3)

# add button
add_button = tkinter.Button(width=30, text="Add", command=save)
add_button.grid(column=1, columnspan=2, row=4)

window.mainloop()
