from models import Owners, session

#Need the Users model to create and search for users
#need the sesssion to add users to our db

#Create Login function
#get email and password from user
#check database for owner with the given email
#if you find an owner, check if the found owners password is the same as the given password
#if so return user

def login():
    print("\n------ Login ------")
    email_in = input("Enter your email: ")
    user_check = session.query(Owners).filter_by(email=email_in).first()

    if not user_check:
        print("Email not found.")
        return None
    
    password = input("Enter your password: ")

    if user_check.password != password:
        print("Incorrect password.")
        return None

    print(f"Welcome back {user_check.name}!")
    print(f"User ID: {user_check.id}")
    return user_check

#Create Register function
#get all info required to create an owner from the user
#try and create an Owner from the info (will fail if email is already in user)
#if you succeed return user
#except error and print message

def register():
    print("\n------ Register ------")
    email_in = input(str("Enter your email(Max 100 characters): "))
    pw_in = input(str("Enter your password(Max 100 characters): "))
    name_in = input(str("Enter your name(Max 100 characters): "))
    phone_in = input(str("Enter your phone number(Max 20 digits): "))
    new_user = Owners(name=name_in, phone=phone_in, email=email_in, password=pw_in)
    try:
        session.add(new_user)
        session.commit()
        print(f"Welcome to our clinic {new_user.name}!")
        return new_user
    except Exception as e:
        print(f"An error occurred: {e}")
        return None