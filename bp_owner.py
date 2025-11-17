from models import Owners, session

#View profile function
#displays the current users info
def view_profile(current_user):
    profile = session.get(Owners, current_user.id)
    print("\n------ Profile ------")
    print(f"ID: {profile.id}")
    print(f"Name: {profile.name}")
    print(f"Phone: {profile.phone}")
    print(f"Email: {profile.email}")
    print(f"PW: {profile.password}")
        

#Update profile function
#dsiplays current user info
#allows user to update any of the fields
#commits changes 
#shows changes and returns update current_user
def update_profile(current_user):
    while True:
        print("What would you like to update? 1.Name | 2.Phone | 3.Email | 4.Password | 5.Back: ")
        choice = input("Choose 1-5: ")

        if choice == '1':
            new_name = input("Enter the new name you would like to use: ")
            current_user.name = new_name
            print(f"Name has been updated to {new_name}")
            session.commit()
            return current_user
        elif choice == '2':
            new_phone = input("Enter the new phone number you would like to use: ")
            current_user.phone = new_phone
            print(f"Phone number has been updated to {new_phone}")
            session.commit()
            return current_user
        elif choice == '3':
            new_email = input("Enter the new email you would like to use: ")
            current_user.email = new_email
            print(f"Email has been updated to {new_email}")
            session.commit()
            return current_user
        elif choice == '4':
            new_pw = input("Enter the new password you would like to use: ")
            current_user.password = new_pw
            print("Password has been updated")
            session.commit()
            return current_user
        elif choice == '5':
            print("Back to last menu")
            return current_user
        else:
            print("Invalid option please choose 1-4.")

#Delete profile function
#Ask user to confirm they want to delete
#if so delete the current user from the session
#commits changes 
#call main() to start the program over
def delete_profile(current_user):
    while True:
        choice = input("Are you sure you want to delete your profile? Y/N: ").upper()
        if choice == 'Y':
            print(f"User {current_user.name} has been deleted.")
            session.delete(current_user)
            session.commit()
            return True
        elif choice == 'N':
            print("Deletion cancelled")
            return False
        ## Entered N then it looped to choice, hit N again it returns to owners menu
        ## But why did it ask again if I wanted to delete when it was already cancelled?
        else:
            print("Please enter Y or N")
        ## Used while loop to repeat this if user keeps entering anything other than Y or N 