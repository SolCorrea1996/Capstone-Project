'''
    Developers: Alex Tamaia and Lucas Robenolt

    Description: This is the main panel that the admin will see.
    It is a class that is called by windowUtils.py. It holds all
    functionality and styling for the window, buttons, dropdowns,
    data view, etc. Methods from windowSubUtils.py are called when
    creating/deleting/updating data. Methods from windowUtils.py 
    are called when opening a sub window.

    Where does this fit: Refer to the software structure in the system
    manager documentation. This is a standalone module that is called to
    separate all the code within this window from other modules.
'''


import windowUtils as winUtils
import windowSubUtils as subUtils
import tkinter as tk # Renaming tkinter library to tk for clarity sake; functions, etc. will require this prefix
from tkcalendar import DateEntry
from tkinter import ttk # Importing ttk for 8.5 "themed" components
from tkinter import messagebox



##################################
# Set up main window application #
##################################
class AdminPanel:

    options = None
    connection = None
    user_id = None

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

    def update_bucket_combobox(self, combobox, progTitle, mainCat):
        combobox.set('')
        self.options = subUtils.SelectPermittedBkt(self.connection, mainCat, progTitle)
        combobox['values'] = self.options

    def refresh_table(self, progTitle, treeView):
        treeView.delete(*treeView.get_children())
        result = subUtils.SelectAllFromTitle(self.connection, progTitle)
        for row in result:
            treeView.insert("", tk.END, values=row)

    def confirm_update(self, progTitle, mainCat, subCat, inputDate, bucket, data, progTitleTable, treeView):
        confirm = messagebox.askyesno("Update Entry", "Are you sure you want to update this entry?")

        if confirm:
            subUtils.UpdateBktValue(self.connection, progTitle, mainCat, subCat, inputDate, bucket, data, None, self.user_id)
            self.refresh_table(progTitleTable, treeView)

    def confirm_delete(self, progTitle, mainCat, subCat, inputDate, bucket, progTitleTable, treeView):
        confirm = messagebox.askyesno("Delete Entry", "Are you sure you want to delete this entry?")

        if confirm:
            subUtils.DeleteBktValue(self.connection, progTitle, mainCat, subCat, inputDate, bucket, None, self.user_id)
            self.refresh_table(progTitleTable, treeView)

    def refresh_comboboxes(self, progCombobox, mainCombobox, subCombobox, bktCombobox):
        progCombobox.set('')
        mainCombobox.set('')
        subCombobox.set('')
        bktCombobox.set('')
        self.update_title_combobox(progCombobox)

    def sort_by_column(self, col, tree, reverse=False):
        # Grab the data from the column
        data = [(tree.set(k, col), k) for k in tree.get_children('')]

        # Try converting to number if it's the "Value" or numeric column
        if col == "#6":  # Assuming "#6" is the 'Value' column
            data.sort(key=lambda t: float(t[0]), reverse=reverse)
        elif col == "#5":  # Optional: sort 'Date Input' as actual date
            from datetime import datetime
            data.sort(key=lambda t: datetime.strptime(t[0], "%Y-%m-%d"), reverse=reverse)
        else:
            data.sort(key=lambda t: t[0], reverse=reverse)

        # Reorder the rows in Treeview
        for index, (val, k) in enumerate(data):
            tree.move(k, '', index)

        # Reverse sort next time
        tree.heading(col, command=lambda: self.sort_by_column(col, tree, not reverse))

    def logout(self, root, connection):
        confirm = messagebox.askyesno("Logout", "Are you sure you want to logout?")
        if confirm:
            root.destroy()
            winUtils.open_login_page(connection)
            
    def __init__(self, user_id, connection):

        self.connection = connection
        self.user_id   = user_id

        windowName = "Administrator Panel"

        root = tk.Tk()
        root.title(windowName)

        root.columnconfigure(0, weight=1) # Expand with window
        root.rowconfigure(0, weight=1)

        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()

        root.geometry(f'{screen_width}x{screen_height}')

        root.columnconfigure(0, weight=1, minsize=int(screen_width * 0.25))
        root.columnconfigure(1, weight=3, minsize=int(screen_width * 0.75))

        #################################################
        # Creating Content Frame (Holds contents of UI) #
        #################################################
        # Main Frame creation
        main_frame = ttk.Frame(root,
                               width= screen_width * .25,
                               height = screen_height,
                               padding=("3 3 12 20"))
        
        main_frame.grid(column=0, 
                        row=0,
                        sticky=(tk.N, tk.W, tk.E, tk.S)) # Place fram at 0, 0; Sticky allows for the grid to stretch with window

        # Table Frame creation
        table_frame = ttk.Frame(root,
                                width= screen_width * .75,
                                height = screen_height,
                                padding=("3 3 12 20"))
        
        table_frame.grid(column=1, 
                         row=0, 
                         sticky=(tk.N, tk.W, tk.E, tk.S))

        # Frame personalization
        # ---------------------
        main_frame['borderwidth'] = 5
        main_frame['relief'] = 'sunken'

        ###################
        # Widget Creation #
        ###################                              

        # Labels
        # ------
        bucket_name_label   = ttk.Label(main_frame, 
                                        text="Data Input: ")

        program_title_label = ttk.Label(main_frame, 
                                        text="Program Title: ")  

        main_category_label = ttk.Label(main_frame, 
                                        text="Main Category: ")  

        sub_category_label  = ttk.Label(main_frame, 
                                        text="Sub Category: ")   

        bucket_drop_label   = ttk.Label(main_frame,
                                        text="Bucket: ")
        
        date_label          = ttk.Label(main_frame,
                                        text="Date: ")

        # Entry boxes
        # -----------
        dataIn = tk.StringVar()
        dataIn_entry = ttk.Entry(main_frame, 
                                 width=7, 
                                 textvariable=dataIn)
        
        dateIn = tk.StringVar()
        dateIn_entry = DateEntry(main_frame,
                                 textvariable=dateIn,
                                 date_pattern='YYYY-MM-DD')

        # Combo boxes
        # -----------
        title_var   = tk.StringVar()
        table_var   = tk.StringVar()
        mainCat_var = tk.StringVar()
        subCat_var  = tk.StringVar()
        bucket_var  = tk.StringVar()

        program_title_drop = ttk.Combobox(main_frame,
                                          textvariable=title_var)  
        
        program_title_drop.state(["readonly"])

        program_title_drop_table = ttk.Combobox(table_frame,
                                                textvariable=table_var)
        
        program_title_drop_table.state(["readonly"])

        main_category_drop = ttk.Combobox(main_frame,
                                          textvariable=mainCat_var)
        
        main_category_drop.state(["readonly"])

        sub_category_drop  = ttk.Combobox(main_frame,
                                          textvariable=subCat_var)
        
        sub_category_drop.state(["readonly"])

        bucket_drop        = ttk.Combobox(main_frame,
                                          textvariable=bucket_var)
        
        bucket_drop.state(["readonly"])

        program_title_drop.bind("<<ComboboxSelected>>", 
                                lambda e : self.update_mainCat_combobox(main_category_drop, title_var.get()))
        
        main_category_drop.bind("<<ComboboxSelected>>", 
                                lambda e: [self.update_subCat_combobox(sub_category_drop, title_var.get(), mainCat_var.get()),
                                           self.update_bucket_combobox(bucket_drop, title_var.get(), mainCat_var.get())])
        
        program_title_drop_table.bind("<<ComboboxSelected>>",
                                      lambda e : self.refresh_table(table_var.get(), tree))

        # Buttons
        # -------
        # IMPORTANT NOTICE! For all commands that require args, you need "lambda: function(args)"
        profile_btn = ttk.Button(main_frame,
                                text="Profile",
                                command=lambda : winUtils.open_profile_page(root, self.user_id, connection))     

        users_btn   = ttk.Button(main_frame,
                                text="Current Users",
                                command=lambda : winUtils.open_users_page(root, self.connection, self.user_id))     

        titles_btn  = ttk.Button(main_frame,
                                text="Manage Program Titles",
                                command=lambda : winUtils.open_titles_page(root, self.connection))  

        main_btn    = ttk.Button(main_frame,
                                text="Manage Main-Categories",
                                command=lambda : winUtils.open_main_page(root, self.connection)) 

        sub_btn     = ttk.Button(main_frame,
                                text="Manage Sub-Categories",
                                command=lambda : winUtils.open_sub_page(root, self.connection))   

        bucket_btn  = ttk.Button(main_frame,
                                text="Manage Buckets",
                                command=lambda : winUtils.open_bucket_page(root, self.connection)) 

        report_btn  = ttk.Button(main_frame,
                                text="Generate Report",
                                command=lambda: winUtils.open_report_page(root, self.connection))  

        export_btn  = ttk.Button(main_frame,
                                text="Export Data",
                                command=lambda: winUtils.open_export_page(root, self.connection))

        enter_btn   = ttk.Button(main_frame,
                                text="Enter",
                                width=10,
                                command=lambda: [subUtils.InsertBktValue(self.connection, title_var.get(), mainCat_var.get(), subCat_var.get(), dateIn.get(), bucket_var.get(), dataIn.get(), None, self.user_id),
                                                 self.refresh_table(table_var.get(), tree)])  # Refresh after insert           

        update_btn  = ttk.Button(main_frame,
                                 text="Update",
                                 width=10,
                                 command=lambda: self.confirm_update(title_var.get(), mainCat_var.get(), subCat_var.get(), dateIn.get(), bucket_var.get(), dataIn.get(), table_var.get(), tree))  # Refresh after update
       
        delete_btn  = ttk.Button(main_frame,
                                 text="Delete",
                                 width=10,
                                 command=lambda: self.confirm_delete(title_var.get(), mainCat_var.get(), subCat_var.get(), dateIn.get(), bucket_var.get(), table_var.get(), tree))  # Refresh after delete

        refresh_btn = ttk.Button(main_frame,
                                 text="Refresh",
                                 width=10,
                                 command=lambda: self.refresh_comboboxes(program_title_drop, main_category_drop, sub_category_drop, bucket_drop))

        refresh_btn2 = ttk.Button(table_frame,
                                 text="Refresh",
                                 width=10,
                                 command=lambda: [self.update_title_combobox(program_title_drop_table), 
                                                  self.refresh_table("", tree), 
                                                  program_title_drop_table.set('Select Program Title')])
        logout_btn   = ttk.Button(main_frame,
                                 text="Logout",
                                 command=lambda: self.logout(root, connection))

        # Table
        # -----

        tree = ttk.Treeview(table_frame, 
                            height= 20,
                            column=("c1", "c2", "c3", "c4", "c5", "c6"), 
                            show='headings')
        
        # Columns
        table_frame_width  = table_frame.winfo_width()

        tree.column("#1", width= int(table_frame_width * .16667), anchor=tk.CENTER)
        tree.heading("#1", text="Program Title", command=lambda: self.sort_by_column("#1", tree))

        tree.column("#2", width= int(table_frame_width * .16667), anchor=tk.CENTER)
        tree.heading("#2", text="Main Category", command=lambda: self.sort_by_column("#2", tree))

        tree.column("#3", width= int(table_frame_width * .16667), anchor=tk.CENTER)
        tree.heading("#3", text="Sub Category", command=lambda: self.sort_by_column("#3", tree))

        tree.column("#4", width= int(table_frame_width * .16667), anchor=tk.CENTER)
        tree.heading("#4", text="Bucket", command=lambda: self.sort_by_column("#4", tree))

        tree.column("#5", width= int(table_frame_width * .16667), anchor=tk.CENTER)
        tree.heading("#5", text="Date Input", command=lambda: self.sort_by_column("#5", tree))

        tree.column("#6", width= int(table_frame_width * .16667), anchor=tk.CENTER)
        tree.heading("#6", text="Value", command=lambda: self.sort_by_column("#6", tree))

        # Vertical scrollbar
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)

        ####################
        # Widget Placement #
        ####################

        # Buttons
        # -------
        profile_btn.grid(row=1, 
                        column=1, 
                        sticky=(tk.W,tk.E))

        users_btn.grid(row=1, 
                       column=2, 
                       sticky=(tk.W,tk.E))

        titles_btn.grid(row=2,
                        column=1,
                        sticky=(tk.W,tk.E))

        main_btn.grid(row=2,
                      column=2,
                      sticky=(tk.W,tk.E))

        sub_btn.grid(row=3,
                     column=1,
                     sticky=(tk.W,tk.E))

        bucket_btn.grid(row=3,
                        column=2,
                        sticky=(tk.W,tk.E))

        report_btn.grid(row=4,
                        column=1,
                        sticky=(tk.W,tk.E))

        export_btn.grid(row=4,
                        column=2,
                        sticky=(tk.W,tk.E))

        enter_btn.grid(row=13, 
                       column=2,
                       sticky=(tk.W, tk.E))
        
        update_btn.grid(row=14,
                        column=2,
                        sticky=(tk.W, tk.E))
        
        delete_btn.grid(row=15,
                        column=2,
                        sticky=(tk.W, tk.E))
        
        refresh_btn.grid(row=13,
                         column=1,
                         sticky=(tk.W, tk.E))
        
        refresh_btn2.grid(row=3,
                          column=0,
                          sticky=(tk.W, tk.E))
        
        logout_btn.grid(column=1,
                        row=16,
                        sticky=tk.W, 
                        pady=(10, 0))


        # Labels
        # ------
        bucket_name_label.grid(row=12, 
                               column=1, 
                               sticky=(tk.W, tk.E))

        program_title_label.grid(row=7, 
                                column=1, 
                                sticky=(tk.W, tk.E))

        main_category_label.grid(row=8, 
                                column=1, 
                                sticky=(tk.W, tk.E))

        sub_category_label.grid(row=9,
                                column=1,
                                sticky=(tk.W, tk.E))

        bucket_drop_label.grid(row=10,
                               column=1,
                               sticky=(tk.W, tk.E))
        
        date_label.grid(row=11,
                        column=1,
                        sticky=(tk.W, tk.E))

        # Entry boxes
        # -----------
        dataIn_entry.grid(row=12, 
                          column=2, 
                          sticky=(tk.W, tk.E))
        
        dateIn_entry.grid(row=11,
                          column=2,
                          sticky=(tk.W, tk.E))

        # Combo boxes
        # -----------
        program_title_drop.grid(row=7, 
                                column=2, 
                                sticky=(tk.W, tk.E))
        
        program_title_drop_table.grid(row=1,
                                      column=0,
                                      sticky=(tk.W, tk.E))

        main_category_drop.grid(row=8, 
                                column=2, 
                                sticky=(tk.W, tk.E))

        sub_category_drop.grid(row=9,
                               column=2,
                               sticky=(tk.W, tk.E))

        bucket_drop.grid(row=10,
                        column=2,
                        sticky=(tk.W, tk.E))

        # Table
        # -----
        tree.grid(row=2,
                  column=0,
                  sticky=(tk.N, tk.W, tk.E, tk.S))
        
        vsb.grid(row=2, column=1, sticky="ns")

        ###############
        # Some Polish #
        ###############
        for widget in main_frame.winfo_children(): # For all widgets, add some  padding
            widget.grid_configure(padx=5, pady=5)

        dataIn_entry.focus() # Automatically select text box
        self.update_title_combobox(program_title_drop)
        self.update_title_combobox(program_title_drop_table)
        program_title_drop_table.set('Select Program Title')


        ###############
        # Render loop #
        ###############
        root.mainloop()

