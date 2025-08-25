from tkinter import *
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import datetime
import pandas as pd
import mysql.connector
import logging
logging.basicConfig(filename='app.log', level=logging.DEBUG)
from windowSubUtils import (
    SelectProgTitles,
    SelectAllMainCat,
    SelectAllSubCat,
    SelectPermittedBkt,
    SelectTitleId,
    SelectMainIdSafe,
    SelectSubIdSafe
)

#########################################################
#             Generate Report Panel                     #
#     (Enhanced to support flexible filter options)     #
# Authors: Kelly Vera, Solange Correa | Team Avengers   #
#########################################################
class GenerateReportWindow:
    def __init__(self, parent, connection):
        #########################################
        #           Initialize Window           #
        #########################################

        self.connection = connection
        self.window = Toplevel(parent)
        self.window.title("Generate Report")
        self.window.geometry("500x450")
        self.window.configure(bg="#cce7ff")
        self.window.transient(parent)

        #########################################
        #           Define UI Variables         #
        #########################################
        self.title_var = StringVar()
        self.main_var = StringVar()
        self.sub_var = StringVar()
        self.bucket_key_var = StringVar()
        self.start_date_var = StringVar()
        self.end_date_var = StringVar()

        #########################################
        #              Build UI                 #
        #########################################
        Label(self.window, text="Program Title:", bg="#cce7ff").grid(row=0, column=0, padx=10, pady=5, sticky=W)
        self.title_cb = ttk.Combobox(self.window, textvariable=self.title_var, state="readonly")
        self.title_cb.grid(row=0, column=1, padx=10, pady=5)

        Label(self.window, text="Main Category:", bg="#cce7ff").grid(row=1, column=0, padx=10, pady=5, sticky=W)
        self.main_cb = ttk.Combobox(self.window, textvariable=self.main_var, state="readonly")
        self.main_cb.grid(row=1, column=1, padx=10, pady=5)

        Label(self.window, text="Sub Category:", bg="#cce7ff").grid(row=2, column=0, padx=10, pady=5, sticky=W)
        self.sub_cb = ttk.Combobox(self.window, textvariable=self.sub_var, state="readonly")
        self.sub_cb.grid(row=2, column=1, padx=10, pady=5)

        Label(self.window, text="Bucket Key:", bg="#cce7ff").grid(row=3, column=0, padx=10, pady=5, sticky=W)
        self.bucket_cb = ttk.Combobox(self.window, textvariable=self.bucket_key_var, state="readonly")
        self.bucket_cb.grid(row=3, column=1, padx=10, pady=5)

        Label(self.window, text="Start Date:", bg="#cce7ff").grid(row=4, column=0, padx=10, pady=5, sticky=W)
        self.start_date = DateEntry(self.window, textvariable=self.start_date_var)
        self.start_date.grid(row=4, column=1, padx=10, pady=5)

        Label(self.window, text="End Date:", bg="#cce7ff").grid(row=5, column=0, padx=10, pady=5, sticky=W)
        self.end_date = DateEntry(self.window, textvariable=self.end_date_var)
        self.end_date.grid(row=5, column=1, padx=10, pady=5)

        # Add Generate Report button
        Button(self.window, text="Generate Report", bg="#007bff", fg="white", command=self.generate_report).grid(row=6, column=0, columnspan=2, pady=20)

        # Add Clear All button
        Button(self.window, text="Clear All", bg="#007bff", fg="white", command=self.clear_all).grid(row=7, column=0, columnspan=2, pady=5)

        # Bind selection events
        self.title_cb.bind("<<ComboboxSelected>>", self.handle_title_select)
        self.main_cb.bind("<<ComboboxSelected>>", self.handle_main_select)
        self.sub_cb.bind("<<ComboboxSelected>>", self.handle_sub_select)

        # Initial dropdown population
        self.load_initial_data()

    #########################################
    #        Dropdown Loading Functions     #
    #########################################
    def load_initial_data(self):
        self.load_titles()
        self.load_main_categories()
        self.load_sub_categories()

    # Load all program titles
    def load_titles(self):
        self.title_cb['values'] = [""] + SelectProgTitles(self.connection)

    # Load all main categories
    def load_main_categories(self):
        self.main_cb['values'] = [""] + SelectAllMainCat(self.connection)

    # Load all subcategories
    def load_sub_categories(self):
        self.sub_cb['values'] = [""] + SelectAllSubCat(self.connection)

    # On program title selection, clear deeper levels and refresh
    def handle_title_select(self, event):
        self.load_main_categories()
        self.main_var.set("")
        self.sub_var.set("")
        self.bucket_key_var.set("")

    # On main category selection, clear sub/bucket fields and reload buckets
    def handle_main_select(self, event):
        self.load_bucket_keys()
        self.sub_var.set("")
        self.bucket_key_var.set("")

    # On subcategory selection, just clear bucket field
    def handle_sub_select(self, event):
        self.bucket_key_var.set("")

    # Load permitted bucket keys using main and title
    def load_bucket_keys(self):
        main_name = self.main_var.get()
        title = self.title_var.get()
        if not main_name:
            self.bucket_cb['values'] = []
            return
        self.bucket_cb['values'] = [""] + SelectPermittedBkt(self.connection, main_name, title)

    #########################################
    #        Clear Form Function            #
    #########################################
    def clear_all(self):
        self.title_var.set("")
        self.main_var.set("")
        self.sub_var.set("")
        self.bucket_key_var.set("")
        self.start_date.set_date(datetime.now())
        self.end_date.set_date(datetime.now())

    #########################################
    #        Generate & Log Report          #
    #########################################

    def generate_report(self):
        # Retrieve selected values from the dropdowns or default to None if nothing is selected
        title = self.title_var.get() or None
        main = self.main_var.get() or None
        sub = self.sub_var.get() or None
        bucket_key = self.bucket_key_var.get()
        start_date = self.start_date.get_date()
        end_date = self.end_date.get_date()

        # Validate that the start date is not later than the end date
        # This avoids logical errors when querying the database
        if start_date > end_date:
            messagebox.showerror("Date Error", "Start date cannot be after end date")
            return

        try:
            cursor = self.connection.cursor(dictionary=True)

            # -------------------------------
            # Build the dynamic SQL query
            # -------------------------------
            # The base query fetches all records from the bucket values table
            # LEFT JOINs ensure we still get results even if one of the related fields is NULL
            # The WHERE 1=1 trick makes it easier to append optional filters dynamically
            query = """
                SELECT bkt.BktKey, bkt.BktVal, bkt.InputDate
                FROM SUB_CAT_BKT_KEY_VALS bkt
                LEFT JOIN SUB_CATEGORY sc ON bkt.SubId = sc.Id
                LEFT JOIN MAIN_CATEGORY mc ON sc.MainId = mc.Id
                LEFT JOIN PROGRAM_TITLES pt ON mc.TitleId = pt.Id
                WHERE 1=1
            """
            params = []

            # Optional filters: only add to query if the user selected a value
            if title:
                query += " AND pt.Name = %s"
                params.append(title)
            if main:
                query += " AND mc.Name = %s"
                params.append(main)
            if sub:
                query += " AND sc.Name = %s"
                params.append(sub)
            if bucket_key:
                query += " AND bkt.BktKey = %s"
                params.append(bucket_key)

            # Always apply the date filter
            query += " AND bkt.InputDate BETWEEN %s AND %s"
            params.extend([start_date, end_date])

            # Execute the constructed query with parameters
            cursor.execute(query, params)
            data = cursor.fetchall()

            # If no results were found, show an info message and exit early
            if not data:
                messagebox.showinfo("No Data", "No records found with these filters")
                return

            # -------------------------------------------
            # Map user-friendly names to database IDs
            # -------------------------------------------
            # These values are needed for logging the report in the GENERATED_REPORTS table
            prog_id = SelectTitleId(self.connection, title) if title else None
            main_id = SelectMainIdSafe(self.connection, main, title) if main else None
            sub_id = SelectSubIdSafe(self.connection, sub, main_id) if sub else None

            # ----------------------------------------------------------
            # Insert the report metadata into GENERATED_REPORTS table
            # ----------------------------------------------------------
            # We store the last BktVal as the most recent record (sorted DESC in query)
            # "temp_report" is a placeholder for the file name, since it will be entered later
            # Status is initially marked as "Pending" until it's exported
            cursor.execute("""
                INSERT INTO GENERATED_REPORTS (
                    file_name, program_title_id, main_category_id, 
                    sub_category_id, bucket_key, bucket_val, 
                    start_date, end_date, report_status
                ) VALUES (
                    %s, %s, %s, %s, %s, %s, %s, %s, %s
                )
            """, (
                "temp_report", prog_id, main_id, sub_id,
                bucket_key, data[-1]['BktVal'],
                start_date.strftime("%Y-%m-%d"),
                end_date.strftime("%Y-%m-%d"),
                "Pending"
            ))
            self.connection.commit()
            report_id = cursor.lastrowid
            # -----------------------------------------
            # Keep only the latest 20 reports (cleanup)
            # -----------------------------------------
            try:
                cursor.execute("""
                    DELETE FROM GENERATED_REPORTS
                    WHERE id NOT IN (
                        SELECT id FROM (
                            SELECT id FROM GENERATED_REPORTS ORDER BY id DESC LIMIT 20
                        ) AS recent
                    )
                """)
                self.connection.commit()
            except Exception as e:
                logging.error(f"Error cleaning up old reports: {e}")

            # ------------------------
            # Show success message
            # ------------------------
            # Notify the user the report is ready and pass the report_id to the export window
            messagebox.showinfo("Success", "Report generated. Now you can export it.")
            from subPanel_export import ExportDataWindow
            ExportDataWindow(self.window, self.connection, report_id=report_id)

        except Exception as e:
            # If something goes wrong during the process, rollback changes and notify user
            messagebox.showerror("Database Error", f"Error: {str(e)}")
            self.connection.rollback()
        finally:
            cursor.close()
