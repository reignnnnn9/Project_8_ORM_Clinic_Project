from models import Owners, Pets, Vets, session, Appointments
from datetime import datetime

#IMPORTANT when creating an appointment, it is required to convert the date string
# "YYYY-MM-DD" int a python date object

date_format = "%Y-%m-%d" #This will be used to format your date

#Syntax for date conversion

# new_date = datetime.strptime("Date String", date_format)
#example
# today = datetime.strptime("2025-08-08", date_format)


#Create new appointment
#display pets
#Choose the pet you wish to create an appointment for
#query them out of the db using their name
#display vets
#Choose the vet you with to create an appointment with
#Query them out of the db
#Gather the rest of the info for the appointment
#Convert the date string to python date object
#Create the Appointment() (remind you'll need the pet id and the vet id)
def create_appt(current_user):
    print("\n------ Your Pets ------")
    if not current_user.pets:
        print("You have no pets added.")
        return
    for pet in current_user.pets:
        print(f"Pet: {pet.name}")

    pet_name = input("Enter your pet's name: ")
    pet = session.query(Pets).filter_by(name=pet_name, owner_id=current_user.id).first()

    if not pet:
        print("Pet not found.")
        return
    
    print("\n------ All Vets ------")
    vets = session.query(Vets).all()
    for vet in vets:
        print(f"Vet: {vet.name} ({vet.specialization})")

    vet_name = input("Enter the name of the vet you would like to schedule with: ")
    vet = session.query(Vets).filter_by(name=vet_name).first()

    if not vet:
        print("Vet not found.")
        return
    
    date = input("\nEnter appointment date(YYYY-MM-DD): ")
    try:
        appt_date = datetime.strptime(date, date_format)
    except ValueError:
        print("Invalid date format.")
        return
    
    notes = input("Enter notes (Optional): ")
    
    new_appt = Appointments(
        pet_id = pet.id,
        veterinarian_id = vet.id,
        appointment_date = appt_date,
        notes = notes,
        status = "Scheduled"
    )

    session.add(new_appt)
    session.commit()

    print(f"\nAppointment created for {pet.name} on {appt_date} with {vet.name}")

def view_appt(current_user):
    print("\n------ Appointments ------")

    for pet in current_user.pets:
        for appt in pet.appointments:
            print(f"""
Appointment ID: {appt.id}
Pet: {pet.name}
Vet: {appt.vet.name}
Date: {appt.appointment_date}
Status: {appt.status}
Notes: {appt.notes}
""")

#Reschedule appointments
#Show appointments with ids (Loop over current user pets, loop over each pets appointments e.g nested loop)
#Select an appointment by id
#ask user for new date
#convert date
#update the appointment date
def reschedule_appt(current_user):
    print("\n------ Appointments ------")

    for pet in current_user.pets:
        for appt in pet.appointments:
            print(f"""
ID: {appt.id}
Pet: {pet.name}
Vet: {appt.vet.name}
Date: {appt.appointment_date}
Status: {appt.status}
Notes: {appt.notes}
""")
    
    appt_id = input("Enter the appt ID you want to reschedule: ")
    appt = session.get(Appointments, appt_id)

    if not appt:
        print("Appointment not found.")
        return
    
    new_date_in = input("Enter new date (YYYY-MM-DD): ")
    try:
        new_date = datetime.strptime(new_date_in, date_format)
    except ValueError:
        print("Invalid date format.")
        return
    
    appt.appointment_date = new_date
    session.commit()
    print(f"Appointment rescheduled to {new_date}.")
        

#Complete appointments
#Show appointments with ids (Loop over current user pets, loop over each pets appointments e.g nested loop)
#query the appointment by id
#change appointment.status to 'complete"
#print success message
def complete_appt(current_user):
    print("\n------ Appointments ------")

    for pet in current_user.pets:
        for appt in pet.appointments:
            print(f"""
ID: {appt.id}
Pet: {pet.name}
Vet: {appt.vet.name}
Date: {appt.appointment_date}
Status: {appt.status}
Notes: {appt.notes}
""")
    
    appt_id = input("Enter the appt ID you want to mark complete: ")
    appt = session.get(Appointments, appt_id)

    if not appt:
        print("Appointment not found.")
        return
    
    appt.status = "Completed"
    session.commit()
    print(f"Appointment {appt.id} marked Completed.")