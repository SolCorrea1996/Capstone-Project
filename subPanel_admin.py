'''
    Developers: Alex Tamaia and Lucas Robenolt

    Description: These are the sub panels that the admin will see.
    There are four classes: ManageTitlesWindow, ManageMainWindow,
    ManageSubWindow, ManageBucketWindow. These four classes are 
    called by windowUtils.py. These classes facilitate the functionality
    and styling of the sub windows themselves. Methods from windowSubUtils.py
    are called when creating/updating/deleting program titles/main categories/ 
    sub categories/buckets.

    Where does this fit: Refer to the software structure in the system
    manager documentation. This is a standalone module that is called to
    separate all the code within these windows from other modules.
'''

import tkinter as tk
from tkinter import ttk
import windowSubUtils as subUtils

####################
# Global Functions #
####################

# Clear the current frame of any sub window
def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

# Add padding to frame
def add_padding(frame):
    for widget in frame.winfo_children():
        widget.grid_configure(padx=5, pady=5)


##############################
# "Manage Titles" Sub Window #
##############################
class ManageTitlesWindow:

    options = None
    connection = None

    def update_combobox(self, combobox):
        combobox.set('')
        self.options = subUtils.SelectProgTitles(self.connection)
        combobox['values'] = self.options

    def __init__(self, parent, connection):
        
        self.connection = connection

        # Program Title window Init
        # -------------------------
        titleSub = tk.Toplevel(parent)
        titleSub.title("Manage Program Titles")
        titleSub.geometry('450x200+30+30')
        titleSub.attributes("-topmost", 1)

        # Create content frame to hold widgets
        # ------------------------------------
        titleSub_frame_views = ttk.Frame(titleSub, padding="3 3 12 12")
        titleSub_info_box    = ttk.Frame(titleSub, padding="3 3 12 12")
        titleSub_frame_main  = ttk.Frame(titleSub, padding="3 3 12 12")

        titleSub_frame_views.grid(row=0, 
                                  column=0, 
                                  sticky=(tk.N, tk.W, tk.E, tk.S))
        
        titleSub_info_box.grid(row=1,
                               column=0,
                               sticky=(tk.N, tk.W, tk.E, tk.S))
        
        titleSub_frame_main.grid(row=2,
                                 column=0,
                                 sticky=(tk.N, tk.W, tk.E, tk.S))
        
        # Widget Creation (for all views)
        # -------------------------------
        create_view_btn = ttk.Button(titleSub_frame_views,
                                     text="Create New",
                                     command=lambda : self.create_view(titleSub_frame_main, titleSub_info_box))
        
        edit_view_btn   = ttk.Button(titleSub_frame_views,
                                     text="Edit Existing",
                                     command=lambda : self.edit_view(titleSub_frame_main, titleSub_info_box))
        
        delete_view_btn = ttk.Button(titleSub_frame_views,
                                     text="Delete Existing",
                                     command=lambda : self.delete_view(titleSub_frame_main, titleSub_info_box))
        
        # Widget Placement (for all views)
        # --------------------------------
        create_view_btn.grid(row=1,
                             column=1,
                             sticky=(tk.W, tk.E))
        
        edit_view_btn.grid(row=1,
                           column=2,
                           sticky=(tk.W, tk.E))
        
        delete_view_btn.grid(row=1,
                             column=3,
                             sticky=(tk.W, tk.E))
        
        self.create_view(titleSub_frame_main, titleSub_info_box) # Start in create view

        add_padding(titleSub_frame_views) # Add padding to the frame containing three view buttons


    def create_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for create view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: CREATING NEW program titles")
        
        name_label   = ttk.Label(frame,
                                 text="Name:")
        # Entry
        nameIn       = tk.StringVar()
        nameIn_entry = ttk.Entry(frame, 
                                 width=21, 
                                 textvariable=nameIn)
        # Button
        create_btn   = ttk.Button(frame,
                                  text="Create",
                                  command=lambda : subUtils.InsertProgTitle(self.connection, nameIn.get()))
        
        # Widget Placement (for create view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        name_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))
        # Entry
        nameIn_entry.grid(row=1,
                          column=2,
                          sticky=(tk.W, tk.E))
        # Button
        create_btn.grid(row=1,
                        column=3,
                        sticky=(tk.W, tk.E))

        add_padding(frame) # Add padding to the frame containing the view contents
        

    def edit_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for edit view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: UPDATING EXISTING program titles")
        
        title_label  = ttk.Label(frame,
                                text="Program Title:")
        
        name_label   = ttk.Label(frame,
                                text="New name:")
        # Entry
        nameIn = tk.StringVar()
        nameIn_entry = tk.Entry(frame,
                                width=7,
                                textvariable=nameIn)
        # Combobox
        title_var = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)

        program_title_drop.state(["readonly"])

        # Button
        modify_btn = ttk.Button(frame,
                                text="Modify",
                                command= lambda : [subUtils.UpdateProgTitle(self.connection, title_var.get(), nameIn.get()),
                                                   self.update_combobox(program_title_drop)])
        
        # Widget Placement (for edit view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.E,tk.W))
        
        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        name_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        # Entry
        nameIn_entry.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))
        # Button
        modify_btn.grid(row=2,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_combobox(program_title_drop) # Preload available options into combobox
        

    def delete_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for delete view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: DELETING program titles")
        
        title_label = ttk.Label(frame,
                                text="Program Title:")
        # Combobox
        title_var = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)

        program_title_drop.state(["readonly"])

        # Button
        delete_btn = ttk.Button(frame,
                                text="Delete",
                                command=lambda : [subUtils.DeleteProgTitle(self.connection, title_var.get()),
                                                  self.update_combobox(program_title_drop)])

        # Widget Placement (for delete view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))

        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))
        # Button
        delete_btn.grid(row=1,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        # Some frame options
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_combobox(program_title_drop) # Preload options it combobox


#######################################
# "Manage Main-Categories" Sub Window #
#######################################
class ManageMainCatWindow:

    options = None
    connection = None

    def update_title_combobox(self, combobox):
        combobox.set('')
        self.options = subUtils.SelectProgTitles(self.connection)
        combobox['values'] = self.options

    def update_mainCat_combobox(self, combobox, progTitle):
        combobox.set('')
        self.options = subUtils.SelectMainCat(self.connection, progTitle)
        combobox['values'] = self.options

    def __init__(self, parent, connection):

        self.connection = connection
        
        # Program Title window Init
        # -------------------------
        mainCatSub = tk.Toplevel(parent)
        mainCatSub.title("Manage Main-Categories")
        mainCatSub.geometry('450x200+30+30')
        mainCatSub.attributes("-topmost", 1)

        # Create content frame to hold widgets
        # ------------------------------------
        mainCatSub_frame_views = ttk.Frame(mainCatSub, padding="3 3 12 12")
        mainCatSub_info_box    = ttk.Frame(mainCatSub, padding="3 3 12 12")
        mainCatSub_frame_main  = ttk.Frame(mainCatSub, padding="3 3 12 12")

        mainCatSub_frame_views.grid(row=0, 
                                    column=0, 
                                    sticky=(tk.N, tk.W, tk.E, tk.S))
        
        mainCatSub_info_box.grid(row=1,
                                 column=0,
                                 sticky=(tk.N, tk.W, tk.E, tk.S))
        
        mainCatSub_frame_main.grid(row=2,
                                   column=0,
                                   sticky=(tk.N, tk.W, tk.E, tk.S))

        # Widget Creation (for all views)
        # -------------------------------
        create_view_btn = ttk.Button(mainCatSub_frame_views,
                                     text="Create New",
                                     command=lambda : self.create_view(mainCatSub_frame_main, mainCatSub_info_box))
        
        edit_view_btn   = ttk.Button(mainCatSub_frame_views,
                                     text="Edit Existing",
                                     command=lambda : self.edit_view(mainCatSub_frame_main, mainCatSub_info_box))
        
        delete_view_btn = ttk.Button(mainCatSub_frame_views,
                                     text="Delete Existing",
                                     command=lambda : self.delete_view(mainCatSub_frame_main, mainCatSub_info_box))
        
        # Widget Placement (for all views)
        # --------------------------------
        create_view_btn.grid(row=1,
                             column=1,
                             sticky=(tk.W, tk.E))
        
        edit_view_btn.grid(row=1,
                           column=2,
                           sticky=(tk.W, tk.E))
        
        delete_view_btn.grid(row=1,
                             column=3,
                             sticky=(tk.W, tk.E))
        
        self.create_view(mainCatSub_frame_main, mainCatSub_info_box) # Start in create view

        add_padding(mainCatSub_frame_views) # Add padding to the frame containing three view buttons


    def create_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for create view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: CREATING NEW main categories")

        name_label   = ttk.Label(frame,
                                 text="Name:")
        
        title_label  = ttk.Label(frame,
                                 text="Program Title:")

        # Entry
        nameIn       = tk.StringVar()
        nameIn_entry = ttk.Entry(frame, 
                                 width=21, 
                                 textvariable=nameIn)
        
        # Combobox
        title_var          = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)
        
        program_title_drop.state(["readonly"])

        # Button
        create_btn   = ttk.Button(frame,
                                  text="Create",
                                  command=lambda : subUtils.InsertMainCat(self.connection, nameIn.get(), title_var.get()))
        
        # Widget Placement (for create view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        name_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        # Entry
        nameIn_entry.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))
        
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))

        # Button
        create_btn.grid(row=2,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_title_combobox(program_title_drop) # Preload available options into combobox
        

    def edit_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for edit view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: UPDATING EXISTING main categories ")

        title_label = ttk.Label(frame,
                                text="Program Title:")
        main_label  = ttk.Label(frame,
                                text="Main Category:")
        name_label  = ttk.Label(frame,
                                text="New name:")
        # Entry
        nameIn = tk.StringVar()
        nameIn_entry = tk.Entry(frame,
                                width=7,
                                textvariable=nameIn)
        # Combobox
        title_var = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)

        program_title_drop.state(["readonly"])

        main_var = tk.StringVar()
        mainCat_drop = ttk.Combobox(frame,
                                    textvariable=main_var)
        
        mainCat_drop.state(["readonly"])

        program_title_drop.bind("<<ComboboxSelected>>", lambda e : self.update_mainCat_combobox(mainCat_drop, title_var.get()))

        # Button
        modify_btn = ttk.Button(frame,
                                text="Modify",
                                command=lambda : [subUtils.UpdateMainCat(self.connection, main_var.get(), nameIn.get(), title_var.get()),
                                                  self.update_mainCat_combobox(mainCat_drop, title_var.get())])
        
        # Widget Placement (for edit view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        main_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        name_label.grid(row=3,
                        column=1,
                        sticky=(tk.W, tk.E))
        # Entry
        nameIn_entry.grid(row=3,
                          column=2,
                          sticky=(tk.W, tk.E))
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))
        
        mainCat_drop.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))
        # Button
        modify_btn.grid(row=3,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_title_combobox(program_title_drop) # Preload available options
        

    def delete_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for delete view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: DELETING main categories ")
        
        title_label = ttk.Label(frame,
                                text="Program Title:")

        main_label  = ttk.Label(frame,
                               text="Main Category:")
        # Combobox
        title_var          = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)
        
        program_title_drop.state(["readonly"])
        
        main_var     = tk.StringVar()
        mainCat_drop = ttk.Combobox(frame,
                                    textvariable=main_var)
        
        mainCat_drop.state(["readonly"])
        
        program_title_drop.bind("<<ComboboxSelected>>", lambda e : self.update_mainCat_combobox(mainCat_drop, title_var.get()))

        # Button
        delete_btn = ttk.Button(frame,
                                text="Delete",
                                command=lambda : [subUtils.DeleteMainCat(self.connection, main_var.get(), title_var.get()),
                                                  self.update_mainCat_combobox(mainCat_drop, title_var.get())])
        
        # Widget Placement (for delete view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))

        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))

        main_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))

        mainCat_drop.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))
        # Button
        delete_btn.grid(row=2,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_title_combobox(program_title_drop) # Do initial load of options
        

######################################
# "Manage Sub-Categories" Sub Window #
######################################
class ManageSubCatWindow:

    options = None
    connection = None

    def update_title_combobox(self, combobox):
        combobox.set('')
        self.options = subUtils.SelectProgTitles(self.connection)
        combobox['values'] = self.options

    def update_mainCat_combobox(self, combobox, progTitle):
        combobox.set('')
        self.options = subUtils.SelectMainCat(self.connection, progTitle)
        combobox['values'] = self.options

    def update_subCat_combobox(self, combobox, progTitle, mainCat):
        combobox.set('')
        self.options = subUtils.SelectSubCat(self.connection, mainCat, progTitle)
        combobox['values'] = self.options

    def __init__(self, parent, connection):
        
        self.connection = connection

        # Program Title window Init
        # -------------------------
        subCatSub = tk.Toplevel(parent)
        subCatSub.title("Manage Sub-Categories")
        subCatSub.geometry('450x225+30+30')
        subCatSub.attributes("-topmost", 1)

        # Create content frame to hold widgets
        # ------------------------------------
        subCatSub_frame_views = ttk.Frame(subCatSub, padding="3 3 12 12")
        subCatSub_info_box    = ttk.Frame(subCatSub, padding="3 3 12 12")
        subCatSub_frame_main  = ttk.Frame(subCatSub, padding="3 3 12 12")

        subCatSub_frame_views.grid(row=0, 
                                  column=0, 
                                  sticky=(tk.N, tk.W, tk.E, tk.S))
        
        subCatSub_info_box.grid(row=1,
                                column=0,
                                sticky=(tk.N, tk.W, tk.E, tk.S))

        subCatSub_frame_main.grid(row=2,
                                 column=0,
                                 sticky=(tk.N, tk.W, tk.E, tk.S))

        # Widget Creation (for all views)
        # -------------------------------
        create_view_btn = ttk.Button(subCatSub_frame_views,
                                     text="Create New",
                                     command=lambda : self.create_view(subCatSub_frame_main, subCatSub_info_box))
        
        edit_view_btn   = ttk.Button(subCatSub_frame_views,
                                     text="Edit Existing",
                                     command=lambda : self.edit_view(subCatSub_frame_main, subCatSub_info_box))
        
        delete_view_btn = ttk.Button(subCatSub_frame_views,
                                     text="Delete Existing",
                                     command=lambda : self.delete_view(subCatSub_frame_main, subCatSub_info_box))
        
        # Widget Placement (for all views)
        # --------------------------------
        create_view_btn.grid(row=1,
                             column=1,
                             sticky=(tk.W, tk.E))
        
        edit_view_btn.grid(row=1,
                           column=2,
                           sticky=(tk.W, tk.E))
        
        delete_view_btn.grid(row=1,
                             column=3,
                             sticky=(tk.W, tk.E))
        
        self.create_view(subCatSub_frame_main, subCatSub_info_box) # Start in create view

        add_padding(subCatSub_frame_views)


    def create_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for create view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: CREATING NEW sub categories")
        
        title_label  = ttk.Label(frame,
                                 text="Program Title:")
        
        main_label   = ttk.Label(frame,
                                 text="Main Category:")

        name_label   = ttk.Label(frame,
                                 text="Name:")
        
        # Entry
        nameIn = tk.StringVar()
        nameIn_entry = ttk.Entry(frame, 
                                 width=21, 
                                 textvariable=nameIn)
        
        # Combobox
        title_var = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)
        
        program_title_drop.state(["readonly"])
        
        main_var = tk.StringVar()
        mainCat_drop = ttk.Combobox(frame,
                                    textvariable=main_var)
        
        mainCat_drop.state(["readonly"])

        program_title_drop.bind("<<ComboboxSelected>>", lambda e : self.update_mainCat_combobox(mainCat_drop, title_var.get()))
            
        # Button
        create_btn   = ttk.Button(frame,
                                  text="Create",
                                  command=lambda : subUtils.InsertSubCat(self.connection, nameIn.get(), main_var.get(), title_var.get()))
        
        # Widget Placement (for create view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        main_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        name_label.grid(row=3,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        # Entry
        nameIn_entry.grid(row=3,
                          column=2,
                          sticky=(tk.W, tk.E))
        
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))
        
        mainCat_drop.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))

        # Button
        create_btn.grid(row=3,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_title_combobox(program_title_drop) # Preload available values
        

    def edit_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for edit view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: UPDATING EXITSTING sub categories")
        
        title_label = ttk.Label(frame,
                                text="Program Title:")
        
        main_label  = ttk.Label(frame,
                                text="Main Category:")

        sub_label  = ttk.Label(frame,
                               text="Sub Category:")
        
        name_label = ttk.Label(frame,
                               text="New name:")

        # Entry
        nameIn = tk.StringVar()
        nameIn_entry = tk.Entry(frame,
                                width=7,
                                textvariable=nameIn)
        # Combobox
        title_var = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)
        
        program_title_drop.state(["readonly"])

        main_var = tk.StringVar()
        mainCat_drop = ttk.Combobox(frame,
                                    textvariable=main_var)
        
        mainCat_drop.state(["readonly"])

        sub_var = tk.StringVar()
        subCat_drop = ttk.Combobox(frame,
                                   textvariable=sub_var)
        
        subCat_drop.state(["readonly"])

        program_title_drop.bind("<<ComboboxSelected>>", lambda e : self.update_mainCat_combobox(mainCat_drop, title_var.get()))
        mainCat_drop.bind("<<ComboboxSelected>>", lambda e : self.update_subCat_combobox(subCat_drop, title_var.get(), main_var.get()))

        # Button
        modify_btn = ttk.Button(frame,
                                text="Modify",
                                command=lambda : [subUtils.UpdateSubCat(self.connection, sub_var.get(), nameIn.get(), main_var.get(), title_var.get()),
                                                  self.update_subCat_combobox(subCat_drop, title_var.get(), main_var.get())])
        
        # Widget Placement (for edit view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        main_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        sub_label.grid(row=3,
                       column=1,
                       sticky=(tk.W, tk.E))
        
        name_label.grid(row=4,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        # Entry
        nameIn_entry.grid(row=4,
                          column=2,
                          sticky=(tk.W, tk.E))
        
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))
        
        mainCat_drop.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))

        subCat_drop.grid(row=3,
                         column=2,
                         sticky=(tk.W, tk.E))
        # Button
        modify_btn.grid(row=4,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_title_combobox(program_title_drop) # Preload available options
        

    def delete_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for delete view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: DELETING sub categories")
        
        title_label = ttk.Label(frame,
                                text="Program Title:")
        
        main_label  = ttk.Label(frame,
                                text="Main Category:")

        sub_label = ttk.Label(frame,
                              text="Sub Category:")
        # Combobox
        title_var = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)
        
        program_title_drop.state(["readonly"])

        main_var = tk.StringVar()
        mainCat_drop = ttk.Combobox(frame,
                                    textvariable=main_var)
        
        mainCat_drop.state(["readonly"])

        sub_var = tk.StringVar()
        subCat_drop = ttk.Combobox(frame,
                                   textvariable=sub_var)
        
        subCat_drop.state(["readonly"])

        program_title_drop.bind("<<ComboboxSelected>>", lambda e : self.update_mainCat_combobox(mainCat_drop, title_var.get()))
        mainCat_drop.bind("<<ComboboxSelected>>", lambda e : self.update_subCat_combobox(subCat_drop, title_var.get(), main_var.get()))

        # Button
        delete_btn = ttk.Button(frame,
                                text="Delete",
                                command=lambda : [subUtils.DeleteSubCat(self.connection, sub_var.get(),main_var.get(), title_var.get()),
                                                  self.update_subCat_combobox(subCat_drop, title_var.get(), main_var.get())])
        
        # Widget Placement (for delete view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        main_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        sub_label.grid(row=3,
                       column=1,
                       sticky=(tk.W, tk.E))
        
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))
        
        mainCat_drop.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))

        subCat_drop.grid(row=3,
                         column=2,
                         sticky=(tk.W, tk.E))
        
        # Button
        delete_btn.grid(row=3,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_title_combobox(program_title_drop) # Preload available options


###############################
# "Manage Buckets" Sub Window #
###############################
class ManageBucketWindow:

    options = None
    connection = None

    def update_title_combobox(self, combobox):
        combobox.set('')
        self.options = subUtils.SelectProgTitles(self.connection)
        combobox['values'] = self.options

    def update_mainCat_combobox(self, combobox, progTitle):
        combobox.set('')
        self.options = subUtils.SelectMainCat(self.connection, progTitle)
        combobox['values'] = self.options

    def update_bucket_combobox(self, combobox, progTitle, mainCat):
        combobox.set('')
        self.options = subUtils.SelectPermittedBkt(self.connection, mainCat, progTitle)
        combobox['values'] = self.options

    def __init__(self, parent, connection):
        
        self.connection = connection

        # Program Title window Init
        # -------------------------
        bucketSub = tk.Toplevel(parent)
        bucketSub.title("Manage Buckets")
        bucketSub.geometry('450x225+30+30')
        bucketSub.attributes("-topmost", 1)

        # Create content frame to hold widgets
        # ------------------------------------
        bucketSub_frame_views = ttk.Frame(bucketSub, padding="3 3 12 12")
        bucketSub_info_box    = ttk.Frame(bucketSub, padding="3 3 12 12")
        bucketSub_frame_main  = ttk.Frame(bucketSub, padding="3 3 12 12")

        bucketSub_frame_views.grid(row=0, 
                                  column=0, 
                                  sticky=(tk.N, tk.W, tk.E, tk.S))
        
        bucketSub_info_box.grid(row=1,
                                column=0,
                                sticky=(tk.N, tk.W, tk.E, tk.S))

        bucketSub_frame_main.grid(row=2,
                                 column=0,
                                 sticky=(tk.N, tk.W, tk.E, tk.S))

        # Widget Creation (for all views)
        # -------------------------------
        create_view_btn = ttk.Button(bucketSub_frame_views,
                                     text="Create New",
                                     command=lambda : self.create_view(bucketSub_frame_main, bucketSub_info_box))
        
        edit_view_btn   = ttk.Button(bucketSub_frame_views,
                                     text="Edit Existing",
                                     command=lambda : self.edit_view(bucketSub_frame_main, bucketSub_info_box))
        
        delete_view_btn = ttk.Button(bucketSub_frame_views,
                                     text="Delete Existing",
                                     command=lambda : self.delete_view(bucketSub_frame_main, bucketSub_info_box))
        
        # Widget Placement (for all views)
        # --------------------------------
        create_view_btn.grid(row=1,
                             column=1,
                             sticky=(tk.W, tk.E))
        
        edit_view_btn.grid(row=1,
                           column=2,
                           sticky=(tk.W, tk.E))
        
        delete_view_btn.grid(row=1,
                             column=3,
                             sticky=(tk.W, tk.E))
        
        self.create_view(bucketSub_frame_main, bucketSub_info_box) # Start in create view

        add_padding(bucketSub_frame_views)

    def create_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for create view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: CREATING NEW buckets")
        
        title_label  = ttk.Label(frame,
                                 text="Program Title:")
        
        main_label   = ttk.Label(frame,
                                 text="Main Category:")

        name_label   = ttk.Label(frame,
                                 text="Name:")
        
        # Entry
        nameIn = tk.StringVar()
        nameIn_entry = ttk.Entry(frame, 
                                 width=21, 
                                 textvariable=nameIn)
        
        # Combobox
        title_var = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)
        
        program_title_drop.state(["readonly"])
        
        main_var = tk.StringVar()
        mainCat_drop = ttk.Combobox(frame,
                                    textvariable=main_var)
        
        mainCat_drop.state(["readonly"])

        program_title_drop.bind("<<ComboboxSelected>>", lambda e : self.update_mainCat_combobox(mainCat_drop, title_var.get()))
            
        # Button
        create_btn   = ttk.Button(frame,
                                  text="Create",
                                  command=lambda : subUtils.InsertPermittedBkt(self.connection, nameIn.get(), main_var.get(), title_var.get()))
        
        # Widget Placement (for create view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))

        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        main_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        name_label.grid(row=3,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        # Entry
        nameIn_entry.grid(row=3,
                          column=2,
                          sticky=(tk.W, tk.E))
        
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))
        
        mainCat_drop.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))

        # Button
        create_btn.grid(row=3,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_title_combobox(program_title_drop) # Preload available values
        

    def edit_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for edit view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: UPDATE EXISTING buckets")
        
        title_label = ttk.Label(frame,
                                text="Program Title:")
        
        main_label  = ttk.Label(frame,
                                text="Main Category:")

        bucket_label  = ttk.Label(frame,
                                  text="Bucket:")
        
        name_label = ttk.Label(frame,
                               text="New name:")

        # Entry
        nameIn = tk.StringVar()
        nameIn_entry = tk.Entry(frame,
                                width=7,
                                textvariable=nameIn)
        # Combobox
        title_var = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)
        
        program_title_drop.state(["readonly"])

        main_var = tk.StringVar()
        mainCat_drop = ttk.Combobox(frame,
                                    textvariable=main_var)
        
        mainCat_drop.state(["readonly"])

        bucket_var = tk.StringVar()
        bucket_drop = ttk.Combobox(frame,
                                   textvariable=bucket_var)
        
        bucket_drop.state(["readonly"])

        program_title_drop.bind("<<ComboboxSelected>>", lambda e : self.update_mainCat_combobox(mainCat_drop, title_var.get()))
        mainCat_drop.bind("<<ComboboxSelected>>", lambda e : self.update_bucket_combobox(bucket_drop, title_var.get(), main_var.get()))

        # Button
        modify_btn = ttk.Button(frame,
                                text="Modify",
                                command=lambda : [subUtils.UpdatePermittedBkt(self.connection, bucket_var.get(), nameIn.get(), main_var.get(), title_var.get()),
                                                  self.update_bucket_combobox(bucket_drop, title_var.get(), main_var.get())])
        
        # Widget Placement (for edit view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        main_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        bucket_label.grid(row=3,
                          column=1,
                          sticky=(tk.W, tk.E))
        
        name_label.grid(row=4,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        # Entry
        nameIn_entry.grid(row=4,
                          column=2,
                          sticky=(tk.W, tk.E))
        
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))
        
        mainCat_drop.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))

        bucket_drop.grid(row=3,
                         column=2,
                         sticky=(tk.W, tk.E))
        # Button
        modify_btn.grid(row=4,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_title_combobox(program_title_drop) # Preload available options
        

    def delete_view(self, frame, info_frame):
        clear_frame(frame)
        # Widget Creation (for delete view)
        # ---------------------------------
        # Label
        info_label   = ttk.Label(info_frame,
                                 text="You are currently: DELETE buckets")
        
        title_label = ttk.Label(frame,
                                text="Program Title:")
        
        main_label  = ttk.Label(frame,
                                text="Main Category:")

        bucket_label = ttk.Label(frame,
                                 text="Bucket:")
        # Combobox
        title_var = tk.StringVar()
        program_title_drop = ttk.Combobox(frame,
                                          textvariable=title_var)
        
        program_title_drop.state(["readonly"])

        main_var = tk.StringVar()
        mainCat_drop = ttk.Combobox(frame,
                                    textvariable=main_var)
        
        mainCat_drop.state(["readonly"])

        bucket_var = tk.StringVar()
        bucket_drop = ttk.Combobox(frame,
                                   textvariable=bucket_var)
        
        bucket_drop.state(["readonly"])

        program_title_drop.bind("<<ComboboxSelected>>", lambda e : self.update_mainCat_combobox(mainCat_drop, title_var.get()))
        mainCat_drop.bind("<<ComboboxSelected>>", lambda e : self.update_bucket_combobox(bucket_drop, title_var.get(), main_var.get()))

        # Button
        delete_btn = ttk.Button(frame,
                                text="Delete",
                                command=lambda : [subUtils.DeletePermittedBkt(self.connection, bucket_var.get(),main_var.get(), title_var.get()),
                                                  self.update_bucket_combobox(bucket_drop, title_var.get(), main_var.get())])
        
        # Widget Placement (for delete view)
        # ----------------------------------
        # Label
        info_label.grid(row=1,
                        column=1,
                        sticky=(tk.W, tk.E))

        title_label.grid(row=1,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        main_label.grid(row=2,
                        column=1,
                        sticky=(tk.W, tk.E))
        
        bucket_label.grid(row=3,
                          column=1,
                          sticky=(tk.W, tk.E))
        
        # Combobox
        program_title_drop.grid(row=1,
                                column=2,
                                sticky=(tk.W, tk.E))
        
        mainCat_drop.grid(row=2,
                          column=2,
                          sticky=(tk.W, tk.E))

        bucket_drop.grid(row=3,
                         column=2,
                         sticky=(tk.W, tk.E))
        
        # Button
        delete_btn.grid(row=3,
                        column=3,
                        sticky=(tk.W, tk.E))
        
        add_padding(frame) # Add padding to the frame containing the view contents
        self.update_title_combobox(program_title_drop) # Preload available options
