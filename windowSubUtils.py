'''
    Developers: Alex Tamaia, Lucas Robenolt, Truong Pham

    Description: The methods that exist with in this file are used to
    functionality to all the interactable objects within windows. Functions
    to create/update/delete for program titles/main categories/sub categories/buckets
    exist in here. Functions to add values to the database also exist.
    Error checking and data selection functions also exist.

    Where does this fit: Refer to the software structure in the system
    manager documentation. This file exists outside the main program to
    facilitate all functionality for window components.
'''


from mysql.connector import Error
from tkinter import messagebox
import hashlib

'''
-------------------------------
    Program Title Functions
-------------------------------
'''

"""
Retrieves all program titles from the database.

@param connection: MySQL database connection object

@return: List of program title names
"""
def SelectProgTitles(connection):
    try:
        cursor = connection.cursor()

        command = f"SELECT Name FROM PROGRAM_TITLES"

        cursor.execute(command)

        result = cursor.fetchall()

        print(cursor.rowcount, "entries found")

        options = []
        for tuple in result:
            for name in tuple:
                options.append(name)

        return options
    
    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Inserts a new program title into the database.

@param connection: MySQL database connection object
@param newProgTitle: Name of the new program title to be inserted
"""
def InsertProgTitle(connection, newProgTitle):
    try:
        cursor = connection.cursor()

        command = f"INSERT INTO PROGRAM_TITLES (Name) VALUES (%s)"

        vals = (newProgTitle,)

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry inserted successfully.")
    
    except Error as e:
       
        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Updates the name of an existing program title in the database.

@param connection: MySQL database connection object
@param oldProgTitle: Name of the program title to be updated
@param newProgTitle: New name for the program title
"""
def UpdateProgTitle(connection, oldProgTitle, newProgTitle):
    try:
        cursor = connection.cursor()

        titleId = SelectTitleId(connection, oldProgTitle)

        command = f"UPDATE PROGRAM_TITLES SET Name = %s WHERE Id = %s "

        vals = (newProgTitle, titleId,)

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry updated successfully.")

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Deletes a program title from the database.

@param connection: MySQL database connection object
@param progTitle: Name of the program title to be deleted
"""
def DeleteProgTitle(connection, progTitle):
    try:
        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        command = f"DELETE FROM PROGRAM_TITLES WHERE Id = %s"

        vals = (titleId,)

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry deleted successfully.")

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

'''
-------------------------------
    Main Category Functions
-------------------------------
'''

"""
Retrieves all main categories for a given program title.

@param connection: MySQL database connection object
@param progTitle: Name of the program title

@return: List of main category names for the specified program title
"""
def SelectMainCat(connection, progTitle):
    try:
        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        command = f"SELECT Name FROM MAIN_CATEGORY WHERE TitleId = %s"

        vals = (titleId, )

        cursor.execute(command, vals)

        result = cursor.fetchall()

        print(cursor.rowcount, "entries found")

        options = []
        for tuple in result:
            for name in tuple:
                options.append(name)

        return options
    
    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Inserts a new main category for a given program title into the database.

@param connection: MySQL database connection object
@param newMainCat: Name of the new main category to be inserted
@param progTitle: Name of the program title
"""
def InsertMainCat(connection, newMainCat, progTitle):
    try:

        titleId = SelectTitleId(connection, progTitle)

        cursor = connection.cursor()

        command = f"INSERT INTO MAIN_CATEGORY (Name, TitleId) VALUES (%s, %s)"

        vals = (newMainCat, titleId, )

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry inserted successfully.")
    
    except Error as e:
       
        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Updates the name of an existing main category for a given program title.

@param connection: MySQL database connection object
@param oldMainCat: Name of the main category to be updated
@param newMainCat: New name for the main category
@param progTitle: Name of the program title
"""
def UpdateMainCat(connection, oldMainCat, newMainCat, progTitle):
    try:
        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, oldMainCat)

        command = f"UPDATE MAIN_CATEGORY SET Name = %s WHERE Id = %s"

        vals = (newMainCat, mainId,)

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry updated successfully.")

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Deletes a main category for a given program title from the database.

@param connection: MySQL database connection object
@param mainCat: Name of the main category to be deleted
@param progTitle: Name of the program title
"""
def DeleteMainCat(connection, mainCat, progTitle):
    try:

        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        command = f"DELETE FROM MAIN_CATEGORY WHERE Id = %s"

        vals = (mainId, )

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry deleted successfully.")
    
    except Error as e:
       
        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

'''
-------------------------------
    Sub Category Functions
-------------------------------
'''

"""
Retrieves all subcategories for a given main category and program title.

@param connection: MySQL database connection object
@param mainCat: Name of the main category
@param progTitle: Name of the program title

@return: List of subcategory names for the specified main category and program title
"""
def SelectSubCat(connection, mainCat, progTitle):
    try:
        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        command = f"""SELECT SUB_CATEGORY.Name \
                      FROM SUB_CATEGORY \
                      JOIN MAIN_CATEGORY ON SUB_CATEGORY.MainId = MAIN_CATEGORY.Id \
                      JOIN PROGRAM_TITLES ON MAIN_CATEGORY.TitleId = PROGRAM_TITLES.Id \
                      WHERE TitleId = %s AND MainId = %s;"""

        vals = (titleId, mainId )

        cursor.execute(command, vals)

        result = cursor.fetchall()

        print(cursor.rowcount, "entries found")

        options = []
        for tuple in result:
            for name in tuple:
                options.append(name)

        return options
    
    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Inserts a new subcategory into the database for the given main category and program title.

@param connection: MySQL database connection object
@param newSubCat: Name of the new subcategory to be inserted
@param mainCat: Name of the main category
@param progTitle: Name of the program title
"""
def InsertSubCat(connection, newSubCat, mainCat, progTitle):
    try:

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        cursor = connection.cursor()

        command = f"INSERT INTO SUB_CATEGORY (Name, MainId) VALUES (%s, %s)"

        vals = (newSubCat, mainId, )

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry inserted successfully.")
    
    except Error as e:
       
        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Updates the name of an existing subcategory in the database.

@param connection: MySQL database connection object
@param oldSubCat: Name of the subcategory to be updated
@param newSubCat: New name for the subcategory
@param mainCat: Name of the main category
@param progTitle: Name of the program title
"""
def UpdateSubCat(connection, oldSubCat, newSubCat, mainCat, progTitle):
    try:
        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        subId = SelectSubId(connection, titleId, mainId, oldSubCat)

        command = f"UPDATE SUB_CATEGORY SET Name = %s WHERE Id = %s "

        vals = (newSubCat, subId, )

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry updated successfully.")

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Deletes a subcategory from the database for the given main category and program title.

@param connection: MySQL database connection object
@param subCat: Name of the subcategory to be deleted
@param mainCat: Name of the main category
@param progTitle: Name of the program title
"""
def DeleteSubCat(connection, subCat, mainCat, progTitle):
    try:

        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        subId = SelectSubId(connection, titleId, mainId, subCat)

        command = f"DELETE FROM SUB_CATEGORY WHERE Id = %s"

        vals = (subId,)

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry deleted successfully.")
    
    except Error as e:
       
        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

'''
-------------------------
    Bucket Functions
-------------------------
'''


"""
Retrieves all permitted bucket keys for a given main category and program title.

@param connection: MySQL database connection object
@param mainCat: Name of the main category
@param progTitle: Name of the program title

@return: List of permitted bucket keys
"""
def SelectPermittedBkt(connection, mainCat, progTitle):
    try:
        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        command = f"""SELECT PERMITTED_BKT_KEY.BktKey \
                      FROM PERMITTED_BKT_KEY \
                      JOIN MAIN_CATEGORY ON PERMITTED_BKT_KEY.MainId = MAIN_CATEGORY.Id \
                      JOIN PROGRAM_TITLES ON MAIN_CATEGORY.TitleId = PROGRAM_TITLES.Id \
                      WHERE TitleId = %s AND MainId = %s;"""

        vals = (titleId, mainId )

        cursor.execute(command, vals)

        result = cursor.fetchall()

        print(cursor.rowcount, "entries found")

        options = []
        for tuple in result:
            for name in tuple:
                options.append(name)

        return options
    
    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Inserts a new permitted bucket key into the PERMITTED_BKT_KEY table for a given main category and program title.

@param connection: MySQL database connection object
@param bktKey: Bucket key to insert
@param mainCat: Name of the main category
@param progTitle: Name of the program title
"""
def InsertPermittedBkt(connection, bktKey, mainCat, progTitle):
    try:

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        cursor = connection.cursor()

        command = f"INSERT INTO PERMITTED_BKT_KEY (MainId, BktKey) VALUES (%s, %s)"

        vals = (mainId, bktKey, )

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry inserted successfully.")

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Updates a permitted bucket key to a new value in the PERMITTED_BKT_KEY table, including cascading update to all associated values.

@param connection: MySQL database connection object
@param oldBktKey: Existing bucket key to update
@param newBktKey: New bucket key to use
@param mainCat: Name of the main category
@param progTitle: Name of the program title
"""
def UpdatePermittedBkt(connection, oldBktKey, newBktKey, mainCat, progTitle):
    try:

        titleId = SelectTitleId(connection, progTitle)
        
        mainId = SelectMainId(connection, titleId, mainCat)

        cursor = connection.cursor()

        command = f"UPDATE PERMITTED_BKT_KEY SET BktKey = %s WHERE BktKey = %s AND MainId = %s"

        vals = (newBktKey, oldBktKey, mainId, )

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry updated successfully.")

        UpdateCascadeBktValues(connection, mainId, oldBktKey, newBktKey)
    
    except Error as e:
       
        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Deletes a permitted bucket key from the PERMITTED_BKT_KEY table and cascades deletion in related values.

@param connection: MySQL database connection object
@param bktKey: Bucket key to delete
@param mainCat: Name of the main category
@param progTitle: Name of the program title
"""
def DeletePermittedBkt(connection, bktKey, mainCat, progTitle):
    try:

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        cursor = connection.cursor()

        command = f"DELETE FROM PERMITTED_BKT_KEY WHERE BktKey = %s AND MainId = %s"

        vals = (bktKey, mainId, )

        cursor.execute(command, vals)

        connection.commit()

        messagebox.showinfo("Database Info", "Entry deleted successfully.")

        DeleteCascadeBktValues(connection, mainId, bktKey)
    
    except Error as e:
       
        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Selects the most recent bucket values for each subcategory under a given main category and program title.

@param connection: MySQL database connection object
@param progTitle: Name of the program title
@param mainCat: Name of the main category
@return: Nested dictionary mapping subcategories to {bucketKey: bucketValue}
"""
def SelectBktValues(connection, progTitle, mainCat):
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT sc.Name AS subCat, skv.BktKey, skv.BktVal
        FROM SUB_CAT_BKT_KEY_VALS skv
        JOIN SUB_CATEGORY sc ON sc.Id = skv.SubId
        JOIN MAIN_CATEGORY mc ON mc.Id = sc.MainId
        JOIN PROGRAM_TITLES pt ON pt.Id = mc.TitleId
        WHERE pt.Name = %s AND mc.Name = %s
        AND skv.inputDate = (
            SELECT MAX(inner_skv.inputDate)
            FROM SUB_CAT_BKT_KEY_VALS inner_skv
            WHERE inner_skv.SubId = skv.SubId AND inner_skv.BktKey = skv.BktKey
        )
    """

    cursor.execute(query, (progTitle, mainCat))
    rows = cursor.fetchall()

    # Build a nested dictionary like: { subCat: { bucket: value } }
    results = {}
    for row in rows:
        subCat = row["subCat"]
        bktKey = row["BktKey"]
        bktVal = row["BktVal"]
        if subCat not in results:
            results[subCat] = {}
        results[subCat][bktKey] = bktVal

    cursor.close()
    return results


"""
Inserts a bucket key-value pair for a specific subcategory, under a main category and program title.

@param connection: MySQL database connection object
@param progTitle: Name of the program title
@param mainCat: Name of the main category
@param subCat: Name of the subcategory
@param inputDate: Date of the entry
@param bktKey: Bucket key to insert
@param value: Value associated with the bucket key
@param sessionId: Session ID of the user
@param uid: User ID of the person making the insert
"""
def InsertBktValue(connection, progTitle, mainCat, subCat, inputDate, bktKey, value, sessionId, uid):
    try:

        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        subId = SelectSubId(connection, titleId, mainId, subCat)

        if not CheckPermittedBkt(connection, mainId, titleId, bktKey):

            if not bktKey:
                print("Error: The desired bucket to insert into cannot be nothing (cannot be NULL)")
            else:
                print("Error: Insert into " + bktKey + " is not permitted for this main category")

        else:

            command = f"INSERT INTO SUB_CAT_BKT_KEY_VALS (SubId, BktKey, inputDate, BktVal, SessionId, Uid) VALUES (%s, %s, %s, %s, %s, %s)"

            vals = (subId, bktKey, inputDate, value, sessionId, uid)

            cursor.execute(command, vals)

            connection.commit()

            messagebox.showinfo("Database Info", "Entry inserted successfully.")

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Updates a bucket value for a specific subcategory, verifying user permission based on session ID.

@param connection: MySQL database connection object
@param progTitle: Name of the program title
@param mainCat: Name of the main category
@param subCat: Name of the subcategory
@param inputDate: Date of the entry to update
@param bktKey: Bucket key to update
@param newVal: New value to assign to the bucket key
@param sessionId: Session ID of the user
@param uid: User ID of the person making the update
"""
def UpdateBktValue(connection, progTitle, mainCat, subCat, inputDate, bktKey, newVal, sessionId, uid):
    try:

        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        subId = SelectSubId(connection, titleId, mainId, subCat)

        role = SelectRole(connection, uid)

        if role == "User":

            oldSessionId = SelectSessionId(connection, subId, inputDate, bktKey)

            if not (sessionId == oldSessionId):

                messagebox.showerror("Permission Denied", "You do not have permission to edit this entry")

                raise Exception("Cannot edit this entry")
            
        if not CheckPermittedBkt(connection, mainId, titleId, bktKey):

            if not bktKey:
                print("Error: The desired bucket to insert into cannot be nothing (cannot be NULL)")
            else:
                print("Error: Insert into " + bktKey + " is not permitted for this main category")

        else:

            command = f"UPDATE SUB_CAT_BKT_KEY_VALS SET BktVal = %s, Uid = %s WHERE SubId = %s AND BktKey = %s AND inputDate = %s"

            vals = (newVal, uid, subId, bktKey, inputDate, )

            cursor.execute(command, vals)

            connection.commit()

            messagebox.showinfo("Database Info", "Entry updated successfully.")

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    except Exception as e:

        print(e)

    finally:
        cursor.close()

"""
Deletes a bucket key-value pair from a subcategory, verifying user permission based on session ID.

@param connection: MySQL database connection object
@param progTitle: Name of the program title
@param mainCat: Name of the main category
@param subCat: Name of the subcategory
@param inputDate: Date of the entry to delete
@param bktKey: Bucket key to delete
@param sessionId: Session ID of the user
@param uid: User ID of the person making the deletion
"""
def DeleteBktValue(connection, progTitle, mainCat, subCat, inputDate, bktKey, sessionId, uid):
    try:

        cursor = connection.cursor()

        titleId = SelectTitleId(connection, progTitle)

        mainId = SelectMainId(connection, titleId, mainCat)

        subId = SelectSubId(connection, titleId, mainId, subCat)

        role = SelectRole(connection, uid)

        if role == "User":

            oldSessionId = SelectSessionId(connection, subId, inputDate, bktKey)

            if not (sessionId == oldSessionId):

                messagebox.showerror("Permission Denied", "You do not have permission to delete this entry")

                raise Exception("Cannot delete this entry")
            

        if not CheckPermittedBkt(connection, mainId, titleId, bktKey):

            if not bktKey:
                print("Error: The desired bucket to insert into cannot be nothing (cannot be NULL)")
            else:
                print("Error: Insert into " + bktKey + " is not permitted for this main category")

        else:

            command = f"DELETE FROM SUB_CAT_BKT_KEY_VALS WHERE SubId = %s AND BktKey = %s AND inputDate = %s"

            vals = (subId, bktKey, inputDate, )

            cursor.execute(command, vals)

            connection.commit()

            messagebox.showinfo("Database Info", "Entry deleted successfully.")

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    except Exception as e:

        print(e)

    finally:
        cursor.close()

"""
Updates all bucket key references from oldBktKey to newBktKey for subcategories under a given main category.

@param connection: MySQL database connection object
@param mainId: ID of the main category
@param oldBktKey: Old bucket key to replace
@param newBktKey: New bucket key to use
"""
def UpdateCascadeBktValues(connection, mainId, oldBktKey, newBktKey):
    try:

        cursor = connection.cursor()

        command = f"SELECT SUB_CATEGORY.ID FROM MAIN_CATEGORY JOIN SUB_CATEGORY ON SUB_CATEGORY.MainId = %s"

        vals = (mainId,)

        cursor.execute(command, vals)

        result = cursor.fetchall()

        cursor.close()

        cursor = connection.cursor()

        for match in result:
            for val in match:
                command = f"UPDATE SUB_CAT_BKT_KEY_VALS SET BktKey = %s WHERE BktKey = %s AND SubId = %s"
                vals = (newBktKey, oldBktKey, val,)
                cursor.execute(command, vals)
                connection.commit()

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

"""
Deletes all bucket key values in SUB_CAT_BKT_KEY_VALS related to subcategories under a given main category.

@param connection: MySQL database connection object
@param mainId: ID of the main category
@param bktKey: The bucket key to delete
"""
def DeleteCascadeBktValues(connection, mainId, bktKey):
    try:

        cursor = connection.cursor()

        command = f"SELECT SUB_CATEGORY.ID FROM MAIN_CATEGORY JOIN SUB_CATEGORY ON SUB_CATEGORY.MainId = %s"

        vals = (mainId,)

        cursor.execute(command, vals)

        result = cursor.fetchall()

        cursor.close()

        cursor = connection.cursor()

        for match in result:
            for val in match:
                command = f"DELETE FROM SUB_CAT_BKT_KEY_VALS WHERE SubId = %s AND BktKey = %s"
                vals = (val, bktKey)
                cursor.execute(command, vals)
                connection.commit()

    except Error as e:

        CheckErrors(e)

        connection.rollback()

    finally:
        cursor.close()

'''
--------------------------
    Display Functions
--------------------------
'''

"""
Displays all table names in the current MySQL database.

@param connection: MySQL database connection object
"""
def ShowTables(connection):
    try:
        cursor = connection.cursor()

        command = "SHOW TABLES"

        cursor.execute(command)

        for column in cursor:
            for row in column:
                print(row)

    except Error as e:
        CheckErrors(e)
    
    finally:
        cursor.close()

"""
Displays all records from a given table.

@param connection: MySQL database connection object
@param table: Name of the table
"""
def SelectAll(connection, table):
    try:
        cursor = connection.cursor()

        command = f"SELECT * FROM {table}"

        cursor.execute(command)

        output = cursor.fetchall()

        if not output:
            print(f"{table} is empty")
        else:
            for out in output:
                print(out)

    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Fetches the ID of a program title.

@param connection: MySQL database connection object
@param progTitle: Name of the program title
@return int: ID of the program title, or -1 if not found
"""
def SelectTitleId(connection, progTitle):
    try:
        cursor = connection.cursor()

        command = f"SELECT Id FROM PROGRAM_TITLES WHERE Name = %s"

        vals = (progTitle,)

        cursor.execute(command, vals)

        output = cursor.fetchone()

        result = 0
        if not output:
            result = -1
        else:
            result = output[0]

        return result

    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Fetches the ID of a main category under a given program title.

@param connection: MySQL database connection object
@param progTitleId: ID of the program title
@param mainCat: Name of the main category

@return int: ID of the main category, or -1 if not found
"""
def SelectMainId(connection, progTitleId, mainCat):
    try:
        cursor = connection.cursor()

        command = f"SELECT Id FROM MAIN_CATEGORY WHERE Name = %s AND TitleId = %s"

        vals = (mainCat, progTitleId,)

        cursor.execute(command, vals)

        output = cursor.fetchone()

        result = 0
        if not output:
            result = -1
        else:
            result = output[0]

        return result

    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Fetches the ID of a subcategory under a given main category and program title.

@param connection: MySQL database connection object
@param progTitleId: ID of the program title
@param mainCatId: ID of the main category
@param subCat: Name of the subcategory

@return int: ID of the subcategory, or -1 if not found
"""
def SelectSubId(connection, progTitleId, mainCatId, subCat):
    try:
        cursor = connection.cursor()

        command = f"""SELECT SUB_CATEGORY.Id \
                      FROM SUB_CATEGORY \
                      JOIN MAIN_CATEGORY ON SUB_CATEGORY.MainId = MAIN_CATEGORY.Id \
                      JOIN PROGRAM_TITLES ON MAIN_CATEGORY.TitleId = PROGRAM_TITLES.Id \
                      WHERE SUB_CATEGORY.Name = %s AND TitleId = %s AND MainId = %s;"""

        vals = (subCat, progTitleId, mainCatId,)

        cursor.execute(command, vals)

        output = cursor.fetchone()

        result = 0
        if not output:
            result = -1
        else:
            result = output[0]

        return result

    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Fetches the role of a user by ID.

@param connection: MySQL database connection object
@param Uid: User ID

@return int or str: Role of the user, or -1 if not found
"""
def SelectRole(connection, Uid):
    try:
        cursor = connection.cursor()

        command = f"SELECT role FROM USERS WHERE Id = %s"

        vals = (Uid,)

        cursor.execute(command, vals)

        output = cursor.fetchone()

        result = 0
        if not output:
            result = -1
        else:
            result = output[0]

        return result

    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Fetches the session ID based on subcategory, input date, and bucket key.

@param connection: MySQL database connection object
@param subId: ID of the subcategory
@param inputDate: Date of input
@param bktKey: Bucket key

@return int or str: Session ID, or -1 if not found
"""
def SelectSessionId(connection, subId, inputDate, bktKey):
    try:
        cursor = connection.cursor()

        command = f"SELECT SessionId FROM SUB_CAT_BKT_KEY_VALS WHERE SubId = %s AND inputDate = %s AND BktKey = %s"

        vals = (subId, inputDate, bktKey,)

        cursor.execute(command, vals)

        output = cursor.fetchone()

        result = 0
        if not output:
            result = -1
        else:
            result = output[0]

        return result

    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Selects all data associated with a given program title, joining all related categories and bucket values.

@param connection: MySQL connection object
@param ProgTitle: name of the program title to filter by

@return: list of tuples containing name, main category, subcategory, bucket key, date, and value
"""
def SelectAllFromTitle(connection, ProgTitle):

    cursor = connection.cursor()

    command = '''SELECT PROGRAM_TITLES.Name, MAIN_CATEGORY.Name, SUB_CATEGORY.Name, BktKey, inputDate, BktVal \
                 FROM PROGRAM_TITLES \
                 JOIN MAIN_CATEGORY ON PROGRAM_TITLES.Id = MAIN_CATEGORY.TitleId \
                 JOIN SUB_CATEGORY ON MAIN_CATEGORY.Id = SUB_CATEGORY.MainId \
                 JOIN SUB_CAT_BKT_KEY_VALS ON SUB_CATEGORY.Id = SUB_CAT_BKT_KEY_VALS.SubId \
                 WHERE PROGRAM_TITLES.Name = %s'''
    
    vals = (ProgTitle, )

    cursor.execute(command, vals)

    result = cursor.fetchall()

    return result

"""
Retrieves all distinct main category names from the database.

@param connection: MySQL connection object

@return: list of distinct main category names
"""
def SelectAllMainCat(connection):
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT DISTINCT Name FROM MAIN_CATEGORY")
        return [row[0] for row in cursor.fetchall()]
    except Error as e:
        CheckErrors(e)
        return []
    finally:
        cursor.close()



"""
Retrieves all distinct subcategory names from the database.

@param connection: MySQL connection object

@return: list of distinct subcategory names
"""
def SelectAllSubCat(connection):
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT DISTINCT Name FROM SUB_CATEGORY")
        return [row[0] for row in cursor.fetchall()]
    except Error as e:
        CheckErrors(e)
        return []
    finally:
        cursor.close()



"""
Retrieves permitted bucket keys based on the main category, and optionally the program title.

@param connection: MySQL connection object
@param main_name: name of the main category
@param prog_title: (optional) name of the program title

@return: list of permitted bucket keys
"""
def SelectPermittedBkt(connection, main_name, prog_title=None):
    try:
        cursor = connection.cursor()
        if prog_title:
            cursor.execute("""
                SELECT pbk.BktKey
                FROM PERMITTED_BKT_KEY pbk
                JOIN MAIN_CATEGORY mc ON pbk.MainId = mc.Id
                JOIN PROGRAM_TITLES pt ON mc.TitleId = pt.Id
                WHERE mc.Name = %s AND pt.Name = %s
            """, (main_name, prog_title))
        else:
            cursor.execute("""
                SELECT pbk.BktKey
                FROM PERMITTED_BKT_KEY pbk
                JOIN MAIN_CATEGORY mc ON pbk.MainId = mc.Id
                WHERE mc.Name = %s
            """, (main_name,))
        return [row[0] for row in cursor.fetchall()]
    except Error as e:
        CheckErrors(e)
        return []
    finally:
        cursor.close()




"""
Retrieves the ID of a program title by name.

@param connection: MySQL connection object
@param title_name: name of the program title

@return: ID of the program title or None if not found
"""
def SelectTitleId(connection, title_name):
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT Id FROM PROGRAM_TITLES WHERE Name = %s LIMIT 1", (title_name,))
        result = cursor.fetchone()
        return result[0] if result else None
    except Error as e:
        CheckErrors(e)
        return None
    finally:
        cursor.close()


"""
Retrieves the ID of a main category by name, optionally filtered by program title.

@param connection: MySQL connection object
@param main_name: name of the main category
@param prog_title: (optional) name of the program title

@return: ID of the main category or None if not found
"""
def SelectMainIdSafe(connection, main_name, prog_title=None):
    try:
        cursor = connection.cursor()
        if prog_title:
            cursor.execute("""
                SELECT mc.Id 
                FROM MAIN_CATEGORY mc
                JOIN PROGRAM_TITLES pt ON mc.TitleId = pt.Id
                WHERE mc.Name = %s AND pt.Name = %s
                LIMIT 1
            """, (main_name, prog_title))
        else:
            cursor.execute("SELECT Id FROM MAIN_CATEGORY WHERE Name = %s LIMIT 1", (main_name,))
        result = cursor.fetchone()
        return result[0] if result else None
    except Error as e:
        CheckErrors(e)
        return None
    finally:
        cursor.close()


"""
Retrieves the ID of a subcategory by name, optionally filtered by main category ID.

@param connection: MySQL connection object
@param sub_name: name of the subcategory
@param main_id: (optional) ID of the main category

@return: ID of the subcategory or None if not found
"""
def SelectSubIdSafe(connection, sub_name, main_id=None):
    try:
        cursor = connection.cursor()
        if main_id:
            cursor.execute("""
                SELECT Id FROM SUB_CATEGORY 
                WHERE Name = %s AND MainId = %s
                LIMIT 1
            """, (sub_name, main_id))
        else:
            cursor.execute("SELECT Id FROM SUB_CATEGORY WHERE Name = %s LIMIT 1", (sub_name,))
        result = cursor.fetchone()
        return result[0] if result else None
    except Error as e:
        CheckErrors(e)
        return None
    finally:
        cursor.close()

"""
Utility function to print all records from each key table.

@param connection: MySQL connection object
"""
def PrintAllTables(connection):

    SelectAll(connection, "PROGRAM_TITLES")

    SelectAll(connection, "MAIN_CATEGORY")

    SelectAll(connection, "SUB_CATEGORY")

    SelectAll(connection, "PERMITTED_BKT_KEY")

    SelectAll(connection, "SUB_CAT_BKT_KEY_VALS")

'''
--------------------------------
    Error/Checking Functions
--------------------------------
'''

"""
Hashes a timestamp or string using SHA256 (typically for session management).

@param time: string to hash

@return: SHA256 hash of the input string
"""
def hash_session(time):
        """Hashes the password using SHA256"""
        h = hashlib.sha256()
        h.update(time.encode())
        return h.hexdigest()

"""
Retrieves the current date from the MySQL server.

@param connection: MySQL connection object

@return: current date from the database
"""
def GetCurrentDate(connection):
    try:
        cursor = connection.cursor()

        command = f"SELECT current_date()"

        cursor.execute(command)

        result = cursor.fetchall()

        outputDate = None
        for val in result:
            for date in val:
                outputDate = date

        return outputDate



    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Checks if a bucket key is permitted under a given main category and title.

@param connection: MySQL connection object
@param mainId: ID of the main category
@param titleId: ID of the program title
@param bktKey: bucket key to validate

@return: True if the key is permitted, False otherwise
"""
def CheckPermittedBkt(connection, mainId, titleId, bktKey):
    try:
        isPermitted = False

        cursor = connection.cursor()

        command = f"""SELECT BktKey \
                      FROM PERMITTED_BKT_KEY \
                      JOIN MAIN_CATEGORY ON PERMITTED_BKT_KEY.MainId = MAIN_CATEGORY.Id
                      JOIN PROGRAM_TITLES ON MAIN_CATEGORY.TitleId = PROGRAM_TITLES.Id
                      WHERE TitleId = %s AND MainId = %s"""

        vals = (titleId, mainId,)

        cursor.execute(command, vals)

        output = cursor.fetchall()

        for out in output:
            for x in out:
                if (x == bktKey):
                    isPermitted = True

        return isPermitted
    
    except Error as e:
        CheckErrors(e)

    finally:
        cursor.close()

"""
Handles MySQL errors and provides custom responses for known issues.
"""
def CheckErrors(err):
    if err.errno == 1146:
        messagebox.showerror("Database Error", "Error: table does not exist")
    elif err.errno == 1452:
        messagebox.showerror("Database Error", "Error: Parent table does not exist (create the table you are inserting into first)")
    elif err.errno == 1048:
        messagebox.showerror("Database Error", "Error: Column must contain a value (cannot contain a NULL)")
    elif err.errno == 1062:
        messagebox.showerror("Database Error", "Error: Duplicate entry for value in table.")
    elif err.errno == 1054:
        messagebox.showerror("Database Error", "Error: The column does not exist in this table")
    elif err.errno == 1366:
        messagebox.showerror("Database Error", "Error: The value does not match the column's acceptable data type")
    else:
        messagebox.showerror("Database Error", f"Error: {err}")
