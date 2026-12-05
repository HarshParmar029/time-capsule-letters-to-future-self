"""
Mini Project 4: Time Capsule - Letters to Your Future Self
Course : PWP | ICT Sem 3 | Student: Harsh Parmar | Enrollment: 92500133012
Run    : python main.py
"""
from capsule import (create_capsule, find_capsule, next_to_unlock, save_capsules,
                     load_capsules, days_text)


def create(capsules):
    title = input("Enter title:\n>> ")
    message = input("Enter message:\n>> ")
    unlock = input("Enter unlock date (DD-MM-YYYY):\n>> ")
    try:
        create_capsule(capsules, title, message, unlock)
        save_capsules(capsules)                 # saved at once, so nothing is lost
        print("Capsule sealed.")
    except ValueError as error:
        print("Error:", error)


def view_all(capsules):
    if not capsules:
        print("No capsules yet.")
        return
    print(f"{'No':<4}{'Title':<30}{'Unlock date':<14}Status")
    for number, c in enumerate(capsules, 1):
        print(f"{number:<4}{c.title[:28]:<30}{c.date_text():<14}{c.status()}")


def open_capsule(capsules):
    title = input("Enter title:\n>> ")
    capsule = find_capsule(capsules, title)
    if capsule is None:
        print("Error: No capsule found with that title.")
    elif capsule.is_ready():                    # date is checked on every open
        print(f"\n--- {capsule.title} (unlocked {capsule.date_text()}) ---")
        print(capsule.message)
    else:
        print(f"This capsule is locked. Come back in {days_text(capsule.days_remaining())}.")


def show_next(capsules):
    capsule = next_to_unlock(capsules)
    if capsule is None:
        print("No locked capsules. Create one first!")
    else:
        print(f"Next to unlock: {capsule.title}")
        print(f"Unlock date   : {capsule.date_text()}")
        print(f"Days remaining: {capsule.days_remaining()}")


def main():
    capsules, message = load_capsules()
    print(message)
    while True:
        print("\n===== TIME CAPSULE =====")
        print("1. Create a capsule\n2. View all capsules\n3. Open a capsule")
        print("4. Next capsule to unlock\n5. Exit")
        choice = input("Enter your choice:\n>> ").strip()
        if choice == "1":
            create(capsules)
        elif choice == "2":
            view_all(capsules)
        elif choice == "3":
            open_capsule(capsules)
        elif choice == "4":
            show_next(capsules)
        elif choice == "5":
            save_capsules(capsules)
            print("Capsules saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 to 5.")


if __name__ == "__main__":
    main()
