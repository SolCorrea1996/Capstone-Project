'''
    Developers: Truong Pham, Nyseem Robertson

    Description: This file implements a tkinter-based login panel for a desktop application 
    that connectsto a MySQL database. It supports secure password hashing, "Remember Me" 
    functionality, and role-based redirection to different main windows upon successful login.

    Where does this fit: This is the entry point of the application and handles initial user 
    authentication before directing users to either the admin interface or the standard user 
    interface.
'''

import tkinter as tk
from tkinter import messagebox
import hashlib
import json
import os
import windowUtils as winUtils

class LoginPanel:

    def __init__(self, connection):
        self.root = tk.Tk()
        self.username = None

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Set proportional width and height
        width = int(screen_width * 0.3)
        height = int(screen_height * 0.6)

        # Set geometry of window and centers window
        self.root.geometry(f"{width}x{height}")
        self.center_window(width, height)


        self.root.title("Login UI with Database")

        # Show password function
        def toggle_password():
            if show_var.get():
                self.password_entry.config(show="")
            else:
                self.password_entry.config(show="*")
              

        # Main label
        label = tk.Label(self.root, text="Welcome to the Login System", font=("Arial", 16))
        label.pack(pady=20)

        # Frame for login form
        frame = tk.Frame(self.root, relief=tk.RAISED, borderwidth=2)
        frame.pack(pady=20, padx=40, fill='both', expand=True)

        tk.Label(frame, text='Login System', font=("Arial", 14)).pack(pady=12, padx=10)

        # Username entry
        tk.Label(frame, text='Username:').pack(pady=5)
        self.username_entry = tk.Entry(frame)
        self.username_entry.pack(pady=5, padx=10)

        # Password entry
        tk.Label(frame, text='Password:').pack(pady=5)
        self.password_entry = tk.Entry(frame, show="*")
        self.password_entry.pack(pady=5, padx=10)

        # Show password button
        show_var = tk.BooleanVar()
        tk.Checkbutton(frame, text="Show Password", variable=show_var, command=toggle_password).pack()

        # Login button
        login_button = tk.Button(frame, text='Login', command= lambda : self.login(connection))
        login_button.pack(pady=12, padx=10)

        # Remember Me checkbox
        self.remember_me_var = tk.BooleanVar()
        checkbox = tk.Checkbutton(frame, text='Remember Me', variable=self.remember_me_var)
        checkbox.pack(pady=12, padx=10)


        # Load remembered username if it exists
        remembered_user = self.load_remembered_user()
        if remembered_user:
            self.username_entry.insert(0, remembered_user)
            self.remember_me_var.set(True)

        self.root.mainloop()

    """
    Hashes the given password using SHA256 for secure storage and comparison.

    @param (str) password - The user's password.
    @returns - str: A hexadecimal hash of the password.
    """
    def hash_password(self, password):
        """Hashes the password using SHA256"""
        h = hashlib.sha256()
        h.update(password.encode())
        return h.hexdigest()
    

    """
    Saves the username to a file if the 'Remember Me' checkbox is selected.
    Deletes the file if the checkbox is not selected.

    @param (str) username - The username to save.
    """
    def save_remembered_user(self, username):
        """Save the username to a local file if 'Remember Me' is checked."""
        if self.remember_me_var.get():
            with open("remember_me.json", "w") as file:
                json.dump({"username": username}, file)
        else:
            if os.path.exists("remember_me.json"):
                os.remove("remember_me.json")


    """
    Loads the remembered username from file if it exists.

    @returns (str) or None - The remembered username, or None if not available.
    """
    def load_remembered_user(self):
        """Load the remembered username if it exists."""
        if os.path.exists("remember_me.json"):
            with open("remember_me.json", "r") as file:
                data = json.load(file)
                return data.get("username")
        return None
    

    """
    Handles login authentication by checking user credentials against the database.
    Shows success or error message accordingly.

    @param connection - A MySQL database connection object.
    """
    def login(self, connection):
        """
        Handles the user login process.
        """
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showerror('Login Failed', "Username and password cannot be empty")
            return

        cursor = None
        try:
            cursor = connection.cursor()

            # Fetch password hash and role
            cursor.execute("SELECT id, password, role FROM USERS WHERE username = %s", (username,))
            user = cursor.fetchone()

            if user:
                user_id, stored_hash, role = user

                if self.hash_password(password) == stored_hash:
                    self.save_remembered_user(username)
                    messagebox.showinfo("Login Successful", "You have logged in successfully!")
                    self.username = username
                    self.root.destroy()
                    self.open_main_window(user_id, role, connection)
                else:
                    messagebox.showerror('Login Failed', "Invalid username or password")
            else:
                messagebox.showerror('Login Failed', "Invalid username or password")

        except Exception as err:
            messagebox.showerror('Database Error', f"Error: {err}")

        finally:
            if cursor:
                cursor.close()


    """
    Opens the appropriate main window based on the user's role.
    
    @param (int) user_id - The ID of the logged-in user.
    @param (str) role - The role of the user (e.g., 'Admin', 'User').
    @param connection - A MySQL database connection object.
    """
    def open_main_window(self, user_id, role, connection):
        if role == 'Admin':
            winUtils.open_admin_page(user_id, connection)
        else:
            winUtils.open_user_page(user_id, connection)


    """
    Centers the application window on the screen.
    
    @param (int) width - Width of the window.
    @param (int) height - Height of the window.
    """
    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
