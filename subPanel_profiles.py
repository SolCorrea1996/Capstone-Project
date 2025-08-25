'''
    Developers: Truong Pham, Nyseem Robertson
    
    Description: This program provides a GUI-based user profile management and user list viewer
    using Tkinter and MySQL. It allows a logged-in user to view and update their
    profile and credentials, and administrators to manage users through a Treeview interface.
            
    Where does it fit:
    This file is part of a larger tkinter-based admin panel application that manages user profiles.
    It integrates with the MySQL database to:
    - Display the current user's profile
    - Allow users to update their username and password with validation
    - Ensure security via password hashing
    - Serve as a self-contained, modular component accessible from the main GUI window
'''

import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import hashlib
import re
from tkinter import *


class ShowProfile:
    def __init__(self, root, user_id, connection):
        self.root = root
        self.user_id = user_id
        self.connection = connection
        self.profile_window = tk.Toplevel(root)
        self.profile_window.title("User Profile")
        self.profile_window.geometry("400x300")
        self.profile_window.transient(self.root)
        self.display_profile()

    """
    Fetches and displays the logged-in user's profile information.
    """
    def display_profile(self):
        try:
            cursor = self.connection.cursor()  # Use the passed connection
            cursor.execute("SELECT id, username FROM USERS WHERE id = %s", (self.user_id,))
            user = cursor.fetchone()

            if user:
                user_id, username = user  # Now you get both id and username
                tk.Label(self.profile_window, text="User Profile", font=("Arial", 18)).pack(pady=10)
                self.username_label = tk.Label(self.profile_window, text=f"Username: {username}")
                self.username_label.pack()

                change_button = tk.Button(self.profile_window, text="Change Credentials", 
                                        command=lambda: self.change_credentials(user_id))
                change_button.pack(pady=20)
            else:
                messagebox.showerror("Error", "User not found") 

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        finally:
            if cursor:
                cursor.close()


    """
    Opens a new window allowing the user to change their username and password.
    
    @param user_id: The ID of the user changing credentials.
    """
    def change_credentials(self, user_id):
        change_window = tk.Toplevel(self.root)
        change_window.title("Change Credentials")
        change_window.geometry("365x360")
        change_window.transient(self.root)

        def toggle_password():
            if show_var.get():
                password_entry.config(show="")
                confirm_password_entry.config(show="")
            else:
                password_entry.config(show="*")
                confirm_password_entry.config(show="*")

        tk.Label(change_window, text="New Username:").pack(pady=5)
        username_entry = tk.Entry(change_window)
        username_entry.pack(pady=5)
 
        tk.Label(change_window, text="New Password:").pack(pady=5)
        password_entry = tk.Entry(change_window, show="*")
        password_entry.pack(pady=5)

        tk.Label(change_window, text="Confirm Password:").pack(pady=5)
        confirm_password_entry = tk.Entry(change_window, show="*")
        confirm_password_entry.pack(pady=5)

        show_var = tk.BooleanVar()
        tk.Checkbutton(change_window, text="Show Password", variable=show_var, command=toggle_password).pack()

        submit_button = tk.Button(change_window, text="Update", 
                                  command=lambda: self.update_credentials(user_id, username_entry.get(), password_entry.get(), confirm_password_entry.get(), change_window))
        submit_button.pack(pady=10)

        w = Label(change_window, text ='Password Requirements:', font = "15")
        w.pack()

        msg = Message( change_window, text = "Password must be at least 8 characters long and include at least one letter, one number, and one special character (@#$%*&!).", font=("Arial", 8, "bold"))

        msg.pack()

    """
    Validates password strength using regex.
    
    @param new_password: The new password entered by the user.
    @return: Tuple (bool, message)
    """
    def validate_password(new_password):
        pattern = re.compile(r"^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$")
        if pattern.match(new_password):
            return True, ""
        else:
            return False, "Password must be at least 8 characters long and include at least one letter, one number, and one special character (@#$%*&!)."
         
    """
    Checks password using validate_password and shows messagebox if invalid.
    
    @param password: The password to check
    @return: Boolean indicating validity
    """
    def check_password(self, password):
        is_valid, message = ShowProfile.validate_password(password)
        if not is_valid:
            messagebox.showerror("Invalid Password", message)
            return False
        return True
    
    
    """
    Updates the user's credentials (username and password) in the database.

    @param user_id: User's ID.
    @param new_username: The new username input.
    @param new_password: The new password input.
    @param window: The Tkinter window to close on success.
    """
    def update_credentials(self, user_id, new_username, new_password, confirm_password, window):
        if not new_username or not new_password:
            messagebox.showerror("Error", "Username and Password cannot be empty!")
            return
        
        if not new_password == confirm_password:
            messagebox.showerror("Error", "Passwords do not match!")
            return
        
        if not self.check_password(new_password):
            return  # Stop the update if password is invalid

        hashed_password = self.hash_password(new_password)

        try:
            cursor = self.connection.cursor()  # Use the passed connection
            cursor.execute("UPDATE USERS SET username = %s, password = %s WHERE id = %s",
                          (new_username, hashed_password, user_id))
            self.connection.commit()

            messagebox.showinfo("Success", "Credentials updated successfully!")
            if self.username_label:
                self.username_label.config(text=f"Username: {new_username}")
            window.destroy()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}") 
        finally:
            if cursor:
                cursor.close()

    """
    Hashes the password using SHA-256.
    
    @param password: Plain text password
    @return: Hashed password
    """
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()



class UserView:
    def __init__(self, root, connection, user_id):
        self.root = root
        self.connection = connection  # Use the passed connection
        self.user_id = user_id 

    """
    Displays a window showing all users in a Treeview table.
    """
    def view_users(self):
        try:
            cursor = self.connection.cursor()  # Use the passed connection
            cursor.execute("SELECT id, username, role FROM USERS")
            users = cursor.fetchall()

            self.user_window = tk.Toplevel(self.root)
            self.user_window.title("User List")
            self.user_window.geometry("800x500")
            self.user_window.transient(self.root)

            tk.Label(self.user_window, text="Search:").pack(pady=5)
            self.search_entry = tk.Entry(self.user_window)
            self.search_entry.pack(pady=5)
            self.search_entry.bind("<KeyRelease>", self.filter_users)

            columns = ("ID", "Username", "Role")
            self.tree = ttk.Treeview(self.user_window, columns=columns, show='headings')
            for col in columns:
                self.tree.heading(col, text=col, command=lambda c=col: self.sort_users(c))
                self.tree.column(col, width=120)
            self.tree.pack(fill=tk.BOTH, expand=True)

            for user in users:
                self.tree.insert("", tk.END, values=user)

            menu = tk.Menu(self.user_window, tearoff=0)
            menu.add_command(label="Edit User", command=self.edit_user)
            menu.add_command(label="Delete User", command=self.delete_user)

            self.tree.bind("<Button-3>", lambda event: self.show_context_menu(event, menu))

            button_frame = tk.Frame(self.user_window)
            button_frame.pack(pady=10)
            
            tk.Button(button_frame, text="Create New User", command=self.create_user).pack(side=tk.LEFT, padx=5)
            tk.Button(button_frame, text="Edit Selected User", command=self.edit_user).pack(side=tk.LEFT, padx=5)
            tk.Button(button_frame, text="Delete Selected User", command=self.delete_user).pack(side=tk.LEFT, padx=5)

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        finally:
            if cursor:
                cursor.close()

    """
    Displays a context menu when right-clicking on a Treeview item.

    @param event: The event triggering the context menu.
    @param menu: The context menu to display.
    """
    def show_context_menu(self, event, menu):
        selected_item = self.tree.identify_row(event.y)
        if selected_item:
            self.tree.selection_set(selected_item)
            menu.tk_popup(event.x_root, event.y_root)
        else:
            menu.unpost()

    """
    Filters the user list based on search input.

    @param event: Optional event triggered by a key release.
    """
    def filter_users(self, event=None):
        search_query = self.search_entry.get().lower()
        for row in self.tree.get_children():
            self.tree.delete(row)

        cursor = self.connection.cursor()  # Use the passed connection
        cursor.execute("SELECT id, username, role FROM USERS WHERE LOWER(username) LIKE %s", (f"%{search_query}%",))
        users = cursor.fetchall()
        for user in users:
            self.tree.insert("", tk.END, values=user)
        cursor.close()

    """
    Sorts the user list in the Treeview by the specified column.

    @param column: The column by which to sort the users.
    """
    def sort_users(self, column):
        items = [(self.tree.set(k, column), k) for k in self.tree.get_children("")]
        items.sort()
        for index, (val, k) in enumerate(items):
            self.tree.move(k, "", index)

    """
    Validates password strength using a regular expression.

    @param password: The password string to validate.
    @return: A tuple with a boolean indicating validity and a message.
    """
    def validate_password(self, password):
        pattern = re.compile(r"^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$")
        if pattern.match(password):
            return True, ""
        else:
            return False, "Password must be at least 8 characters long and include at least one letter, one number, and one special character (@$!%*#?&)."

    """
    Opens a window to edit the selected user's information.
    Prevents editing the current user's own account from this view.
    """
    def edit_user(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a user to edit.")
            return
    
        user_data = self.tree.item(selected_item[0], "values")
        user_id = int(user_data[0])

        if user_id == self.user_id:
            messagebox.showinfo("Action Denied", "You cannot edit your own account from this view.")
            return

        user_data = self.tree.item(selected_item[0], "values")
        user_id, username, role = user_data

        edit_window = tk.Toplevel(self.root)
        edit_window.transient(self.root)
        edit_window.title("Edit User")
        edit_window.geometry("300x400")

        entries = {}

        def toggle_password():
            if show_var.get():
                password_entry.config(show="")
                confirm_password_entry.config(show="")
            else:
                password_entry.config(show="*")
                confirm_password_entry.config(show="*")

        tk.Label(edit_window, text="Username:").pack()
        username_entry = tk.Entry(edit_window)
        username_entry.insert(0, username)
        username_entry.pack()
        entries["Username"] = username_entry

        tk.Label(edit_window, text="Password:").pack()
        password_entry = tk.Entry(edit_window, show="*")
        password_entry.pack()
        entries["Password"] = password_entry

        tk.Label(edit_window, text=" Confirm Password:").pack()
        confirm_password_entry = tk.Entry(edit_window, show="*")
        confirm_password_entry.pack()
        entries["Confirm Password"] = confirm_password_entry


        show_var = tk.BooleanVar()
        tk.Checkbutton(edit_window, text="Show Password", variable=show_var, command=toggle_password).pack()

        tk.Label(edit_window, text="Role:").pack()
        role_combobox = ttk.Combobox(edit_window, values=["User", "Admin"], state="readonly")
        role_combobox.set(role)
        role_combobox.pack(pady=5)
        entries["Role"] = role_combobox

        tk.Button(edit_window, text="Save", command=lambda: self.update_user(user_id, entries, confirm_password_entry, edit_window)).pack(pady=10)

        w = Label(edit_window, text ='Password Requirements:', font = "15")
        w.pack()

        msg = Message( edit_window, text = "Password must be at least 8 characters long and include at least one letter, one number, and one special character (@#$%*&!).", font=("Arial", 8, "bold"))

        msg.pack()


    """
    Updates the selected user's details (username, password, role) in the database.

    @param user_id: The ID of the user being updated.
    @param entries: A dictionary containing the updated user data.
    @param edit_window: The window to close upon successful update.
    """
    def update_user(self, user_id, entries, confirm_password_entry, edit_window):
        try:
            cursor = self.connection.cursor()  # Use the passed connection
            cursor.execute("SELECT username, password, role FROM USERS WHERE id = %s", (user_id,))
            old_data = cursor.fetchone()
            if not old_data:
                messagebox.showerror("Error", "User not found.")
                return

            new_username = entries["Username"].get().strip() or old_data[0]
            new_password = entries["Password"].get().strip()
            confirm_password = entries["Confirm Password"].get().strip()
            new_role = entries["Role"].get()

            if new_password != confirm_password:
                messagebox.showerror("Password Mismatch", "Passwords do not match.")
                return

            # Validate new password only if it's being changed
            if new_password:
                is_valid, msg = self.validate_password(new_password)
                if not is_valid:
                    messagebox.showerror("Invalid Password", msg)
                    return
                new_password = self.hash_password(new_password)
            else:
                new_password = old_data[1]  # Keep old password
            

            cursor.execute("""UPDATE USERS SET username = %s, password = %s, role = %s WHERE id = %s""",
                        (new_username, new_password, new_role, user_id))
            self.connection.commit()
            messagebox.showinfo("Success", "User updated successfully!")
            edit_window.destroy()
            self.refresh_users()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        finally:
            cursor.close()


    """
    Deletes the selected user from the database, with confirmation.

    @param user_id: The ID of the user to delete.
    """
    def delete_user(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a user to delete.")
            return

        user_data = self.tree.item(selected_item[0], "values")
        user_id = int(user_data[0])
        if user_id == self.user_id:
            messagebox.showinfo("Action Denied", "You cannot delete your own account.")
            return
        
        confirm = messagebox.askyesno("Delete User", "Are you sure you want to delete this user?")

        if confirm:
            try:
                cursor = self.connection.cursor()  # Use the passed connection
                cursor.execute("DELETE FROM USERS WHERE id = %s", (user_id,))
                self.connection.commit()
                self.refresh_users()
                messagebox.showinfo("Success", "User deleted successfully!")
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Error: {err}")
            finally:
                cursor.close()

    """
    Opens a new window to allow the user to create a new profile.
    The window includes fields for 'Username', 'Password', and 'Role'.
    It also includes a confirmation password field and displays a message about password requirements.

    @param self: The instance of the class.
    """
    def create_user(self):
        create_window = tk.Toplevel(self.root)
        create_window.transient(self.root)
        create_window.title("Create New User")
        create_window.geometry("300x400")

        fields = ["Username", "Password", "Confirm Password", "Role"]
        entries = {}

        def toggle_password():
            if show_var.get():
                password_entry.config(show="")
                confirm_password_entry.config(show="")
            else:
                password_entry.config(show="*")
                confirm_password_entry.config(show="*")

        for field in fields:
            tk.Label(create_window, text=f"{field}:").pack()
            if field == "Role":
                role_combo = ttk.Combobox(create_window, values=["User", "Admin"], state="readonly")
                role_combo.set("User")
                role_combo.pack()
                entries[field] = role_combo
            else:
                is_password = field in ["Password", "Confirm Password"]
                entry = tk.Entry(create_window, show="*" if is_password else "")
                entry.pack()
                entries[field] = entry
                if field == "Password":
                    password_entry = entry
                elif field == "Confirm Password":
                    confirm_password_entry = entry
                
        show_var = tk.BooleanVar()
        tk.Checkbutton(create_window, text="Show Password", variable=show_var, command=toggle_password).pack()
        
        tk.Button(create_window, text="Create", command=lambda: self.add_user(entries, create_window)).pack(pady=10)

        w = Label(create_window, text ='Password Requirements:', font = "15")
        w.pack()

        msg = Message( create_window, text = "Password must be at least 8 characters long and include at least one letter, one number, and one special character (@#$%*&!).", font=("Arial", 8, "bold"))

        msg.pack()

    """
    Refreshes the user list displayed in the Treeview widget by deleting the existing rows
    and fetching the latest data from the database.

    @param self: The instance of the class.
    """
    def refresh_users(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        cursor = self.connection.cursor()  # Use the passed connection
        cursor.execute("SELECT id, username, role FROM USERS")
        users = cursor.fetchall()
        for user in users:
            self.tree.insert("", tk.END, values=user)
        cursor.close()

    """
    Hashes the provided password using the SHA-256 algorithm.

    @param password: The password to be hashed.
    @return: The SHA-256 hash of the password.
    """
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    """
    Validates and adds a new user to the database.

    This method validates the input fields for username, password, and role, checks the password strength,
    hashes the password, and then inserts the new user into the database.

    @param entries: A dictionary containing the input fields for the form.
    @param create_window: The window to be closed once the user is created.
    @param self: The instance of the class. 
    """
    def add_user(self, entries, create_window):
        try:
            username = entries["Username"].get().strip()
            password = entries["Password"].get().strip()
            confirm_password = entries["Confirm Password"].get().strip()
            role = entries["Role"].get()

            if not username or not password or not role:
                messagebox.showwarning("Input Error", "All fields are required.")
                return
            
            if password != confirm_password:
                messagebox.showerror("Password Mismatch", "Passwords do not match.")
                return
            
            is_valid, msg = self.validate_password(password)
            if not is_valid:
                messagebox.showerror("Invalid Password", msg)
                return

            hashed_password = self.hash_password(password)

            cursor = self.connection.cursor()  # Use the passed connection
            cursor.execute("INSERT INTO USERS (username, password, role) VALUES (%s, %s, %s)",
                           (username, hashed_password, role))
            self.connection.commit()
            messagebox.showinfo("Success", "User created successfully!")
            create_window.destroy()
            self.refresh_users()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        finally:
            cursor.close()



