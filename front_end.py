#DONT FORGET TO IMPORT FUNCTIONS AFTER YOU MAKE THEM
from bp_auth import login, register
from bp_owner import view_profile, update_profile, delete_profile
from bp_appointments import create_appt, reschedule_appt, view_appt, complete_appt
from bp_pets import create_pet, view_pets, delete_pet, update_pet

def welcome_menu():
    current_user = None
    while True:
        print("""
--------- Welcome to Pet Clinic --------
        1.) Login
        2.) Register
""")
        choice = input("select (1 or 2) or quit: ")
        if choice == '1':
            current_user = login()
            return current_user
            #login function
            #should set the current user on successful login

        elif choice == '2':
            current_user = register()
            return current_user
            #register function
            #should set the current user on successful register

        elif choice == 'quit':
            return
        else:
            print("Invalid response please try again.")

def owner_menu(current_user):
    while True:
        print("""
    1.) View Profile
    2.) Update Profile
    3.) Delete Profile
    4.) Back
              """)
        
        choice = input("choose 1-4: ")
        if choice == '1':
            view_profile(current_user)
            #view profile funtion should display the current users info
        elif choice == '2':
            current_user = update_profile(current_user)
            #update profile function, and returns the updated user
            #on success, should set current_user to the user that is returned
        elif choice == '3':
            if delete_profile(current_user) == True:
                main()
            else:
                owner_menu(current_user)
            #delete the current users account
        elif choice == '4':
            return #Goes back to main menu
        else:
            print("Invalid Selection.")

def pets_menu(current_user):
    while True:
        print("""
1.) View my Pets
2.) Create Pet
3.) Update Pet
4.) Delete Pet
5.) Back""")
        choice = input("choose 1-5: ")
        if choice == '1':
            view_pets(current_user)
            #function that displays the current user's pets
            pass
        elif choice == '2':
            create_pet(current_user)
            #function to create a new pet linked to the current user, add to db
            pass
        elif choice == '3':
            update_pet(current_user)
            #function to update a particular pet 
            pass
        elif choice == '4':
            delete_pet(current_user)
            #function to delete a particuler pet
            pass
        elif choice == '5':
            return
        else:
            print("Invalid Selection.")

def appointments_menu(current_user):
    while True:
        print("""
1.) schedule appointment
2.) view appointments
3.) reschdule appointment
4.) Complete appointment
5.) Back
""")
        choice = input("choose 1-5: ")
        if choice == '1':
            create_appt(current_user)
            #Function to create a new appointment between one of the user's pets
            #and one of the vets
            pass
        elif choice == '2':
            view_appt(current_user)
            #View current user's appointments
            pass
        elif choice == '3':
            reschedule_appt(current_user)
            #Reschedule appointment (change the date)
            pass
        elif choice == '4':
            complete_appt(current_user)
            #Complete appointment (change status to complete)
            pass
        elif choice =='5':
            return


def main():
    
    current_user = welcome_menu()

    #After you test you login and register functions, it might be more efficient
    #to set current_user to a user in your db so you don't have to log in everytime
    #you want to test something.
    
    if current_user:
        while True:
            print("""
        --------- Pet Clinic --------
        1.) Manage Profile
        2.) My Pets
        3.) My Appointments
        """)
            choice = input("choose 1-3: ")
            if choice == '1':
                owner_menu(current_user)
            elif choice == '2':
                pets_menu(current_user)
            elif choice == '3':
                appointments_menu(current_user)
            else:
                print("Invalid Selection.")
    

main()
    
