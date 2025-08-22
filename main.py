def check_age():
    try:
        age_input = input("Enter your age: ")
        age = int(age_input)

        if age <= 0 or age > 120:
            print("❌ That doesn't seem like a valid age. Please enter a number between 1 and 120.")
        else:
            print(f"✅ Age entered: {age}")
            if age % 2 == 0:
                print("🔢 Your age is even.")
            else:
                print("🔢 Your age is odd.")
    except ValueError:
        print("⚠️ Invalid input. Please enter a numeric value for age.")

check_age()
