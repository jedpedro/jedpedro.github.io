import os
from datetime import date

# ============================================================
#              PEDRO CLOVER HOSPITAL SYSTEM
# ============================================================

# Desktop save setup
desktop = os.path.join(os.path.expanduser("~"), "Desktop")
file_path = os.path.join(desktop, "patients.txt")

patients = []

# ============================================================
#                   SAVE & LOAD FUNCTIONS
# ============================================================

def save_patients():
    with open(file_path, "w") as f:
        for patient in patients:
            f.write("=" * 40 + "\n")
            f.write(f"Name    : {patient['name']}\n")
            f.write(f"Age     : {patient['age']}\n")
            f.write(f"Gender  : {patient['gender']}\n")
            f.write(f"Illness : {patient['illness']}\n")
            f.write(f"Date    : {patient['date']}\n")
    print("Patient data saved to Desktop!")

def load_patients():
    if not os.path.exists(file_path):
        return
    with open(file_path, "r") as f:
        lines = f.readlines()
    patient = {}
    for line in lines:
        line = line.strip()
        if line.startswith("Name"):
            patient["name"] = line.split(": ")[1]
        elif line.startswith("Age"):
            patient["age"] = line.split(": ")[1]
        elif line.startswith("Gender"):
            patient["gender"] = line.split(": ")[1]
        elif line.startswith("Illness"):
            patient["illness"] = line.split(": ")[1]
        elif line.startswith("Date"):
            patient["date"] = line.split(": ")[1]
            patients.append(patient)
            patient = {}

# ============================================================
#                     STARTUP
# ============================================================

print("\n PEDRO CLOVER HOSPITAL")
print("=" * 70)
print("                         MENU SYSTEM")
print("=" * 70)

load_patients()

staff_name = input("Enter your name to begin: ").title()
print(f"\nWelcome, {staff_name}! Loading system...")
print("=" * 70)

# ============================================================
#                      MAIN LOOP
# ============================================================

running = True
while running == True:
    print(f"\n Welcome to ~PEDRO CLOVER HOSPITAL~")
    print(f" Staff on duty: {staff_name}")
    print(" 1 - Add a new patient")
    print(" 2 - Remove a patient")
    print(" 3 - Find a patient")
    print(" 4 - View all patients")
    print(" 5 - Quit")
    user_choice = input("\n Input a choice=> ")

    # ============================================================
    #                   1. ADD A NEW PATIENT
    # ============================================================

    if user_choice == "1":
        print("\n(C)ONSULTATION OR (T)REATMENT")
        print("---------------------------")
        user_answer = input(" SO WHICH IS IT=> ").upper()
        print("---------------------------")

        if user_answer == "CONSULTATION" or user_answer == "C":
            print("\nDo you have a suspected case? YES or NO")
            answer = input("Which is it=> ").lower()
            if answer == "yes":
                print("OK YOU WILL SEE A DOCTOR QUITE SHORTLY")
            elif answer == "no":
                print("OK THE DOCTOR WILL BE WITH YOU SHORTLY")
            else:
                print("Please type YES or NO")

        elif user_answer == "TREATMENT" or user_answer == "T":
            print("\nAre you a (N)EW or (O)LD patient?")
            print("---------------------------")
            answer = input(" SO WHICH IS IT=> ").upper()
            print("---------------------------")

            if answer == "NEW" or answer == "N":
                print("-------------------------------------")
                print("    PEDRO CLOVER HOSPITAL")
                print("    PATIENT REGISTRATION FORM")
                print("-------------------------------------")

                patient_name   = input("Full Name        => ").title()
                patient_age    = input("Age              => ")
                patient_gender = input("Gender (Male/Female/Other) => ").title()
                patient_illness = input("Illness/Complaint => ").title()
                patient_date   = str(date.today())

                patient = {
                    "name"    : patient_name,
                    "age"     : patient_age,
                    "gender"  : patient_gender,
                    "illness" : patient_illness,
                    "date"    : patient_date,
                }

                patients.append(patient)
                save_patients()

                print("-------------------------------------")
                print(f" Thank you {patient_name}! You have been registered.")
                print(f" Date recorded: {patient_date}")
                print("-------------------------------------")

            elif answer == "OLD" or answer == "O":
                print("\nWelcome back! Please take a seat.")
                search_name = input("Enter your name so we can find you=> ").title()
                found = False
                for p in patients:
                    if p["name"] == search_name:
                        print("\n--- YOUR DETAILS ON FILE ---")
                        print(f"  Name    : {p['name']}")
                        print(f"  Age     : {p['age']}")
                        print(f"  Gender  : {p['gender']}")
                        print(f"  Illness : {p['illness']}")
                        print(f"  Date    : {p['date']}")
                        print("----------------------------")
                        found = True
                        break
                if not found:
                    print(f"No record found for {search_name}. Please register as a new patient.")

            else:
                print("Invalid choice, please type N or O")

        else:
            print("Invalid choice, please type C or T")

    # ============================================================
    #                   2. REMOVE A PATIENT
    # ============================================================

    elif user_choice == "2":
        if len(patients) == 0:
            print("No patients in the system yet.")
        else:
            remove_name = input("Enter patient name to remove=> ").title()
            found = False
            for patient in patients:
                if patient["name"] == remove_name:
                    patients.remove(patient)
                    save_patients()
                    print(f"{remove_name} has been removed from the system.")
                    found = True
                    break
            if not found:
                print(f"No patient named {remove_name} was found.")

    # ============================================================
    #                   3. FIND A PATIENT
    # ============================================================

    elif user_choice == "3":
        if len(patients) == 0:
            print("No patients in the system yet.")
        else:
            print("\nSEARCH BY:")
            print(" 1 - Name")
            print(" 2 - Age")
            print(" 3 - Gender")
            print(" 4 - Illness")
            print(" 5 - Date")
            search_choice = input("Choose 1-5=> ")
            search_term = input("Enter search value=> ").lower()

            results = []
            for patient in patients:
                if search_choice == "1" and search_term in patient["name"].lower():
                    results.append(patient)
                elif search_choice == "2" and search_term == patient["age"].lower():
                    results.append(patient)
                elif search_choice == "3" and search_term in patient["gender"].lower():
                    results.append(patient)
                elif search_choice == "4" and search_term in patient["illness"].lower():
                    results.append(patient)
                elif search_choice == "5" and search_term in patient["date"].lower():
                    results.append(patient)

            if results:
                print(f"\n{len(results)} patient(s) found:")
                print("=" * 40)
                for p in results:
                    print(f"  Name    : {p['name']}")
                    print(f"  Age     : {p['age']}")
                    print(f"  Gender  : {p['gender']}")
                    print(f"  Illness : {p['illness']}")
                    print(f"  Date    : {p['date']}")
                    print("-" * 40)
            else:
                print("No patients found matching that search.")

    # ============================================================
    #                   4. VIEW ALL PATIENTS
    # ============================================================

    elif user_choice == "4":
        if len(patients) == 0:
            print("No patients in the system yet.")
        else:
            print(f"\nTotal patients: {len(patients)}")
            print("=" * 40)
            for p in patients:
                print(f"  Name    : {p['name']}")
                print(f"  Age     : {p['age']}")
                print(f"  Gender  : {p['gender']}")
                print(f"  Illness : {p['illness']}")
                print(f"  Date    : {p['date']}")
                print("-" * 40)

    # ============================================================
    #                        5. QUIT
    # ============================================================

    elif user_choice == "5":
        running = False
        print(f"\nGoodbye {staff_name}! Stay safe.")
        print("PEDRO CLOVER HOSPITAL - System closed.")

    else:
        print("Invalid choice, please choose 1-5")
