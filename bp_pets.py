from models import Pets, session

#view pets function
#Takes in current user
#Loops over all of the current users pets (use the .pets relationship attribute to get list of pets)
#prints the pets info
def view_pets(current_user):
    print("\n------ My Pets ------")
    pets = current_user.pets
    if not pets:
        print("You have no pets added.")
        return

    for pet in pets:
        print(F"""
Name: {pet.name}
Species: {pet.species}
Breed: {pet.breed}
Age: {pet.age}
""")
        
#Create pets function
#gets pets info from user
#create Pets() from the info
#print new pet
def create_pet(current_user):
    print("\n------ Create New Pet ------")
    name  = input("Pet name: ")
    species  = input("Pet species: ")
    breed  = input("Pet breed: ")
    age  = input("Pet age: ")

    new_pet = Pets(
        name = name,
        species = species,
        breed = breed,
        age = age,
        owner_id = current_user.id
    )

    session.add(new_pet)
    session.commit()
    print(f"{new_pet.name} has been added to your pets.")

#Update pets function
#display current users pets
#allow them to select a pet BY NAME
#query that pet from the database
#get updated info from the user
#set that pets info to the new info
#commit changes
#print new pet info
def update_pet(current_user):
    pets = current_user.pets
    if not pets:
        print("\nYou have no pets to update.")
        return
    
    print("\n------ My Pets ------")
    for pet in pets:
        print(f"{pet.name}")

    pet_name = input("Enter the name of the pet you want to update: ")
    pet = session.query(Pets).filter_by(name=pet_name, owner_id=current_user.id).first()

    if not pet:
        print(f"{pet_name} not found.")
        return
    
    print("1. Name | 2. Species | 3. Breed | 4. Age")
    choice = input("Choose what you would like to edit (1-4): ")
    if choice == "1":
        new_name = input("Enter new pet name: ")
        pet.name = new_name
        session.commit()
        print(f"Name updated to {new_name}.")
    elif choice == "2":
        new_spec = input("Enter new pet species: ")
        pet.species = new_spec
        session.commit()
        print(f"Name updated to {new_spec}.")
    elif choice == "3":
        new_breed = input("Enter new pet breed: ")
        pet.breed = new_breed
        session.commit()
        print(f"Name updated to {new_breed}.") 
    elif choice == "4":
        new_age = input("Enter new pet age: ")
        pet.age = new_age
        session.commit()
        print(f"Name updated to {new_age}.") 
    else:
        print("Invalid option choose 1-4.")


#Delete pets function
#display current users pets
#allow them to select a pet BY NAME
#query that pet from the database
#Ask user if they are sure they want to delete this pet
#delete pet from the session
#commit changes
def delete_pet(current_user):
    pets = current_user.pets
    if not pets:
        print("You have no pets to delete.")
        return
    
    print("\n------ My Pets ------")
    for pet in pets:
        print(f"{pet.name}")

    pet_name = input("Enter the name of the pet you want to delete: ")
    pet = session.query(Pets).filter_by(name=pet_name, owner_id=current_user.id).first()

    if not pet:
        print(f"{pet_name} not found.")
        return
    
    confirm = input(f"Are you sure you want to delete {pet.name}? (Y/N): ").upper()
    if confirm == "Y":
        session.delete(pet)
        session.commit()
        print(f"{pet.name} has been deleted.")
    else:
        print("Deletion cancelled.")