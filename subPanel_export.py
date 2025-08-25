from tkinter import *
from tkinter import filedialog, messagebox, ttk
from fpdf import FPDF
from datetime import datetime
from docx import Document
import pandas as pd
import os
import logging

#########################################
#           Export Report Panel         #
#   (Allows Export to Excel, Word, PDF) #
# Authors: Kelly Vera, Solange Correa | Team Avengers   #
#########################################

# Enable logging to track any unexpected export errors
logging.basicConfig(filename='app.log', level=logging.DEBUG)

class ExportDataWindow:
    def __init__(self, parent, connection, report_id=None):
        #########################################
        #        Initialize Export Window       #
        #########################################
        self.connection = connection              # Use existing DB connection
        self.report_id = report_id if report_id else self.get_latest_report_id() # Auto-load most recent report if none passed

        self.export_window = Toplevel(parent)     # Create a child window
        self.export_window.title("Export Data")   # Title for export popup
        self.export_window.geometry("400x350")    # Set window dimensions
        self.export_window.configure(bg="#cce7ff")# Theme background
        self.export_window.transient(parent)      # Attach to parent window

        #########################################
        #          UI Variables & Fields        #
        #########################################
        self.file_name_var = StringVar()                  # File name input
        self.export_path_var = StringVar(value="Select location")  # Output folder
        self.export_format_var = StringVar(value="Excel") # Default export format

        # File name field
        Label(self.export_window, text="File Name:", bg="#cce7ff").grid(row=0, column=0, padx=10, pady=5)
        Entry(self.export_window, textvariable=self.file_name_var).grid(row=0, column=1, padx=10, pady=5)

        # Format dropdown
        Label(self.export_window, text="Format:", bg="#cce7ff").grid(row=1, column=0, padx=10, pady=5)
        self.format_dropdown = ttk.Combobox(self.export_window, textvariable=self.export_format_var,
                                            values=["Excel", "Word", "PDF"], state="readonly")
        self.format_dropdown.grid(row=1, column=1, padx=10, pady=5)
        self.format_dropdown.current(0)

        # Location input and browse button
        Label(self.export_window, text="Save Location:", bg="#cce7ff").grid(row=2, column=0, padx=10, pady=5)
        Entry(self.export_window, textvariable=self.export_path_var, state="readonly").grid(row=2, column=1, padx=10, pady=5)
        Button(self.export_window, text="Browse", command=self.browse_location).grid(row=2, column=2, padx=5, pady=5)

        # Export and close buttons
        Button(self.export_window, text="Export", bg="#007bff", fg="white", command=self.export_report).grid(row=3, column=0, columnspan=2, pady=20)
        Button(self.export_window, text="Close", command=self.export_window.destroy).grid(row=4, column=1, pady=10)

        # Dropdown to select previous reports
        Label(self.export_window, text="Select Report:", bg="#cce7ff").grid(row=5, column=0, padx=10, pady=5)
        self.report_selector = ttk.Combobox(self.export_window, state="readonly", width=40)
        self.report_selector.grid(row=5, column=1, columnspan=2, padx=10, pady=5)
        self.report_selector.bind("<<ComboboxSelected>>", self.set_report_id)
        self.load_previous_reports()


    #########################################
    #     Browse Folder for Save Location   #
    #########################################
    def browse_location(self):
        location = filedialog.askdirectory(parent=self.export_window)
        if location:
            self.export_path_var.set(location)

    #########################################
    #     Get Most Recent Report ID         #
    #########################################
    def get_latest_report_id(self):
        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT id FROM GENERATED_REPORTS ORDER BY id DESC LIMIT 1")
            result = cursor.fetchone()
            return result[0] if result else None
        except Exception as e:
            logging.error(f"Failed to fetch latest report ID: {e}")
            return None

    #########################################
    #   Load All Previous Generated Reports #
    #########################################
    def load_previous_reports(self):
        try:
            cursor = self.connection.cursor()
            cursor.execute("""
                SELECT gr.id, CONCAT(
                    'ID:', gr.id,
                    ' | Title:', IFNULL(pt.Name, 'N/A'),
                    ' | Main:', IFNULL(mc.Name, 'N/A'),
                    ' | Sub:', IFNULL(sc.Name, 'N/A')
                ) AS label
                FROM GENERATED_REPORTS gr
                LEFT JOIN PROGRAM_TITLES pt ON gr.program_title_id = pt.Id
                LEFT JOIN MAIN_CATEGORY mc ON gr.main_category_id = mc.Id
                LEFT JOIN SUB_CATEGORY sc ON gr.sub_category_id = sc.Id
                ORDER BY gr.id DESC
                LIMIT 20
            """)
            results = cursor.fetchall()
            self.report_options = {row[1]: row[0] for row in results}
            self.report_selector['values'] = list(self.report_options.keys())

            # Pre-select current report if it matches one from the list
            for label, rid in self.report_options.items():
                if rid == self.report_id:
                    self.report_selector.set(label)
                    break

        except Exception as e:
            logging.error(f"Failed to load reports: {e}")



    #########################################
    #        Main Export Logic Handler      #
    #########################################
    def export_report(self):
        # Capture user input
        file_name = self.file_name_var.get().strip()
        export_path = self.export_path_var.get().strip()
        export_format = self.export_format_var.get().strip()

        # Validate inputs
        if not file_name:
            messagebox.showerror("Missing File Name", "Please enter a file name.")
            return
        if not export_path or export_path == "Select location":
            messagebox.showerror("Missing Location", "Please select a valid save location.")
            return
        if not self.report_id:
            messagebox.showerror("Error", "No report ID provided for export.")
            return

        try:
            cursor = self.connection.cursor(dictionary=True)

            #########################################
            #       Fetch Report Metadata           #
            #########################################
            # Gets metadata for this report from the GENERATED_REPORTS table
            cursor.execute("""
                SELECT
                    COALESCE(pt.Name, 'General') AS ProgramTitle,
                    COALESCE(mc.Name, 'Uncategorized') AS MainCategory,
                    COALESCE(sc.Name, 'No Subcategory') AS SubCategory,
                    gr.bucket_key,
                    gr.start_date AS start_date,
                    gr.end_date AS end_date
                FROM GENERATED_REPORTS gr
                LEFT JOIN PROGRAM_TITLES pt ON pt.Id = gr.program_title_id
                LEFT JOIN MAIN_CATEGORY mc ON mc.Id = gr.main_category_id
                LEFT JOIN SUB_CATEGORY sc ON sc.Id = gr.sub_category_id
                WHERE gr.id = %s
            """, (self.report_id,))
            meta = cursor.fetchone()

            if not meta:
                messagebox.showerror("Error", "Invalid report configuration.")
                return

            #########################################
            #         Fetch Matching Data           #
            #########################################
            query = """
                SELECT
                    COALESCE(pt.Name, 'General') AS ProgramTitle,
                    COALESCE(mc.Name, 'Uncategorized') AS MainCategory,
                    COALESCE(sc.Name, 'No Subcategory') AS SubCategory,
                    bkt.BktKey,
                    bkt.BktVal,
                    bkt.InputDate
                FROM SUB_CAT_BKT_KEY_VALS bkt
                LEFT JOIN SUB_CATEGORY sc ON bkt.SubId = sc.Id
                LEFT JOIN MAIN_CATEGORY mc ON sc.MainId = mc.Id
                LEFT JOIN PROGRAM_TITLES pt ON mc.TitleId = pt.Id
                WHERE bkt.InputDate BETWEEN %s AND %s
            """
            params = [meta['start_date'], meta['end_date']]

            # Add filters if values were present during report generation
            if meta['ProgramTitle'] != 'General':
                query += " AND pt.Name = %s"
                params.append(meta['ProgramTitle'])
            if meta['MainCategory'] != 'Uncategorized':
                query += " AND mc.Name = %s"
                params.append(meta['MainCategory'])
            if meta['SubCategory'] != 'No Subcategory':
                query += " AND sc.Name = %s"
                params.append(meta['SubCategory'])
            if meta['bucket_key']:
                query += " AND bkt.BktKey = %s"
                params.append(meta['bucket_key'])

            query += " ORDER BY bkt.InputDate DESC"
            cursor.execute(query, params)
            data = cursor.fetchall()

            if not data:
                messagebox.showinfo("No Data", "No records found to export.")
                return

            #########################################
            #           Save the File               #
            #########################################
            file_ext = {"Excel": ".xlsx", "Word": ".docx", "PDF": ".pdf"}[export_format]
            file_path = os.path.join(export_path, f"{file_name}{file_ext}")

            if export_format == "Excel":
                self.export_excel(file_path, data, meta)
            elif export_format == "Word":
                self.export_word(file_path, data, meta)
            elif export_format == "PDF":
                self.export_pdf(file_path, data, meta)

            # Save export to EXPORTED_REPORTS
            cursor.execute("""
                INSERT INTO EXPORTED_REPORTS (report_id, export_format, export_path)
                VALUES (%s, %s, %s)
            """, (self.report_id, export_format, file_path))
            self.connection.commit()

            messagebox.showinfo("Success", f"Report exported successfully as {export_format}!")

        except Exception as e:
            logging.error(f"Export Error: {str(e)}")
            messagebox.showerror("Export Error", f"Failed to export report: {str(e)}")
            self.connection.rollback()
        finally:
            cursor.close()

    #########################################
    #           Excel Export Logic          #
    #########################################
    def export_excel(self, file_path, data, meta):
        df = pd.DataFrame(data)
        df.sort_values(by=["InputDate"], inplace=True)

        total_value = df['BktVal'].sum()
        bucket_totals = df.groupby("BktKey")["BktVal"].sum().to_dict()

        with pd.ExcelWriter(file_path, engine='xlsxwriter') as writer:
            # Start table after summary (row 12 to give it space)
            df.to_excel(writer, index=False, sheet_name='Report', startrow=12)

            worksheet = writer.sheets['Report']
            worksheet.set_column('A:F', 20)

            # Header block
            worksheet.write('A1', f"Impact Report as of {datetime.now().strftime('%m/%d/%Y')}")
            worksheet.write('A3', "Program Title:")
            worksheet.write('B3', meta['ProgramTitle'])
            worksheet.write('A4', "Main Category:")
            worksheet.write('B4', meta['MainCategory'])
            worksheet.write('A5', "Sub Category:")
            worksheet.write('B5', meta['SubCategory'])
            worksheet.write('A6', "Bucket Key:")
            worksheet.write('B6', meta['bucket_key'])
            worksheet.write('A7', "Date Range:")
            worksheet.write('B7', f"{meta['start_date']} to {meta['end_date']}")
            worksheet.write('A8', "Total in Range:")
            worksheet.write('B8', total_value)

            # Bucket key breakdown
            row = 9
            for key, total in bucket_totals.items():
                worksheet.write(row, 0, f"- Total {key}:")
                worksheet.write(row, 1, total)
                row += 1



    #########################################
    #            Word Export Logic          #
    #########################################
    def export_word(self, file_path, data, meta):
        data.sort(key=lambda x: x["InputDate"])
        doc = Document()

        doc.add_heading(f"Impact Report as of {datetime.now().strftime('%m/%d/%Y')}", level=1)
        doc.add_paragraph(f"Program Title: {meta['ProgramTitle']}")
        doc.add_paragraph(f"Main Category: {meta['MainCategory']}")
        doc.add_paragraph(f"Sub Category: {meta['SubCategory']}")
        doc.add_paragraph(f"Bucket Key: {meta['bucket_key']}")
        doc.add_paragraph(f"Date Range: {meta['start_date']} to {meta['end_date']}")

        total_value = sum(row['BktVal'] for row in data)
        bucket_totals = {}
        for row in data:
            bucket_totals[row["BktKey"]] = bucket_totals.get(row["BktKey"], 0) + row["BktVal"]

        doc.add_paragraph(f"Total in Range: {total_value}")
        for key, total in bucket_totals.items():
            doc.add_paragraph(f"- Total {key}: {total}")

        doc.add_heading("Detailed Records", level=2)
        table = doc.add_table(rows=1, cols=6)
        table.style = 'Table Grid'
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = 'ProgramTitle'
        hdr_cells[1].text = 'MainCategory'
        hdr_cells[2].text = 'SubCategory'
        hdr_cells[3].text = 'BktKey'
        hdr_cells[4].text = 'BktVal'
        hdr_cells[5].text = 'InputDate'

        for row in data:
            row_cells = table.add_row().cells
            row_cells[0].text = row['ProgramTitle']
            row_cells[1].text = row['MainCategory']
            row_cells[2].text = row['SubCategory']
            row_cells[3].text = row['BktKey']
            row_cells[4].text = str(row['BktVal'])
            row_cells[5].text = str(row['InputDate'])

        doc.save(file_path)




    #########################################
    #            PDF Export Logic           #
    #########################################
    def export_pdf(self, file_path, data, meta):
        data.sort(key=lambda x: x["InputDate"])
        pdf = FPDF()
        pdf.add_page()

        pdf.set_font("Arial", 'B', 14)
        pdf.cell(200, 10, txt=f"Impact Report as of {datetime.now().strftime('%m/%d/%Y')}", ln=True)

        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, txt=f"Program Title: {meta['ProgramTitle']}", ln=True)
        pdf.cell(200, 10, txt=f"Main Category: {meta['MainCategory']}", ln=True)
        pdf.cell(200, 10, txt=f"Sub Category: {meta['SubCategory']}", ln=True)
        pdf.cell(200, 10, txt=f"Bucket Key: {meta['bucket_key']}", ln=True)
        pdf.cell(200, 10, txt=f"Date Range: {meta['start_date']} to {meta['end_date']}", ln=True)

        total_value = sum(row['BktVal'] for row in data)
        bucket_totals = {}
        for row in data:
            bucket_totals[row["BktKey"]] = bucket_totals.get(row["BktKey"], 0) + row["BktVal"]

        pdf.cell(200, 10, txt=f"Total in Range: {total_value}", ln=True)
        for key, total in bucket_totals.items():
            pdf.cell(200, 10, txt=f"- Total {key}: {total}", ln=True)

        pdf.ln(10)
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(35, 10, "ProgramTitle", border=1)
        pdf.cell(35, 10, "MainCategory", border=1)
        pdf.cell(35, 10, "SubCategory", border=1)
        pdf.cell(30, 10, "BktKey", border=1)
        pdf.cell(25, 10, "BktVal", border=1)
        pdf.cell(30, 10, "InputDate", border=1)
        pdf.ln()

        pdf.set_font("Arial", size=10)
        for row in data:
            pdf.cell(35, 10, row['ProgramTitle'], border=1)
            pdf.cell(35, 10, row['MainCategory'], border=1)
            pdf.cell(35, 10, row['SubCategory'], border=1)
            pdf.cell(30, 10, row['BktKey'], border=1)
            pdf.cell(25, 10, str(row['BktVal']), border=1)
            pdf.cell(30, 10, str(row['InputDate']), border=1)
            pdf.ln()

        pdf.output(file_path)




    #########################################
    #   Set Report ID from Dropdown Change  #
    #########################################
    def set_report_id(self, event=None):
        selected_label = self.report_selector.get()
        self.report_id = self.report_options.get(selected_label)
