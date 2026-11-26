FEES = {
    "student": 100,
    "faculty": 250,
    "industry": 500,
}


def calculate_fee(category, count):
    return FEES[category.strip().lower()] * count


if __name__ == "__main__":
    print("--- Event Registration Fees ---")
    print("Student: Rs. 100 | Faculty: Rs. 250 | Industry: Rs. 500")

    name = input("\nParticipant name: ")
    category = input("Registration category (Student / Faculty / Industry): ")
    count = int(input("Number of participants: "))

    total = calculate_fee(category, count)

    print("\n--- Registration Summary ---")
    print("Name:", name)
    print("Category:", category)
    print("Participants:", count)
    print("Total Registration Amount: Rs.", total)