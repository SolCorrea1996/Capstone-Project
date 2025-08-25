'''
    Developers: Alex Tamaia, Lucas Robenolt, Truong Pham, Kelly Vera, Nyseem Roberson, Solange Correa

    Description: The methods that exist with in this file are used to open
    separate windows that are connected to the program. This is the main file
    that almost all files interface with. Login calls the main window and main window
    calls all sub windows via utility functions listed in this file.

    Where does this fit: Refer to the software structure in the system
    manager documentation. This file exists as the interface to the other 
    windows to maintain modularity
'''

import panel_admin as admin
import panel_user as user

import subPanel_admin as adminSub
import subPanel_user as userSub
import subPanel_profiles as profile

############################################
# Login/Admin Sub-Window Utility Functions #
############################################

def open_login_page(connection):
    import panel_login as login
    login.LoginPanel(connection)

# ***This function will open the profile page sub window***
def open_profile_page(parent, user_id, connection):
    profile.ShowProfile(parent, user_id, connection)


# ***This function will open the current users sub window***
def open_users_page(parent, connection, user_id):
    user_view = profile.UserView(parent, connection, user_id)  # Create an instance of UserView
    user_view.view_users()  # Call view_users() to actually display users

#################################################
# Admin Window and Sub-Window Utility Functions #
#################################################

# Util function to open "Admin window" main window on button press
def open_admin_page(username, connection):
    admin.AdminPanel(username, connection)

# Util function to open "Manage Titles" sub window on button press
def open_titles_page(parent, connection):
    adminSub.ManageTitlesWindow(parent, connection)

# Util function to open "Manage Main-Categories" sub window on button press
def open_main_page(parent, connection):
    adminSub.ManageMainCatWindow(parent, connection)
    
# Util function to open "Manage Sub-Categories" sub window on button press 
def open_sub_page(parent, connection):
    adminSub.ManageSubCatWindow(parent, connection)

# Util function to open "Manage Buckets" sub window on button press
def open_bucket_page(parent, connection):
    adminSub.ManageBucketWindow(parent, connection)

################################################
# User Window and Sub-Window Utility Functions #
################################################

# Util function to open "User window" main window on button press
def open_user_page(username, connection):
    user.UserPanel(username, connection)

# Util function to open "Manage Titles" sub window on button press
def open_user_titles_page(parent, connection):
    userSub.ManageTitlesWindow(parent, connection)

# Util function to open "Manage Main-Categories" sub window on button press
def open_user_main_page(parent, connection):
    userSub.ManageMainCatWindow(parent, connection)
    
# Util function to open "Manage Sub-Categories" sub window on button press 
def open_user_sub_page(parent, connection):
    userSub.ManageSubCatWindow(parent, connection)

# Util function to open "Manage Buckets" sub window on button press
def open_user_bucket_page(parent, connection):
    userSub.ManageBucketWindow(parent, connection)


################################################
# Data Extraction Sub-Window Utility Functions #
################################################

# ***This function will open the report generation sub window***
def open_report_page(parent, connection):
    from subPanel_generate import GenerateReportWindow
    GenerateReportWindow(parent, connection)  # Call the new class for the report window

# ***This function will open the export data sub window***
def open_export_page(parent, connection):
    from subPanel_export import ExportDataWindow
    ExportDataWindow(parent, connection)  # Call the new class for the report window

