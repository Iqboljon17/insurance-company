import insurance


def save_customer(car, price):
    file = open("customers.txt", "a")
    file.write(
        car.customer_name + "|" +
        car.phone + "|" +
        str(car.car_year) + "|" +
        str(car.engine) + "|" +
        car.brand + "|" +
        str(car.experience) + "|" +
        str(price)
    )
    file.close()
    print("Customer information saved successfully.")


def show_customers():
    try:
        file = open("customers.txt", "r")
        print("CUSTOMER RECORDS")
        print(file.read())
        file.close()
    except FileNotFoundError:
        print("No customer records found yet.")


def new_insurance():
    print("NEW INSURANCE")

    try:
        name = input("Customer name: ")
        phone = input("Phone number: ")
        year = int(input("Car year: "))
        engine = float(input("Engine size (example: 1.6): "))
        brand = input("Car brand (Hyundai, Kia, BMW, Mercedes): ")
        experience = int(input("Driving experience (years): "))

        if year < 1980 or year > 2026:
            print("Please enter a valid car year.")
            return

        if engine <= 0 or experience < 0:
            print("Engine and experience must be positive values.")
            return

        car = insurance.CarInsurance(
            name, phone, year, engine, brand, experience
        )

        price = car.calculate_price()

        print("Insurance price:", price, "KRW")
        answer = input("Does the customer accept? (yes/no): ")

        if answer.lower() == "yes":
            save_customer(car, price)
        else:
            print("Customer did not accept. Information was not saved.")

    except ValueError:
        print("Invalid input. Please enter numbers correctly.")


def main():
    while True:
        print("\\n===== CAR INSURANCE ADMIN =====")
        print("1. Create insurance offer")
        print("2. Show customers")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            new_insurance()
        elif choice == "2":
            show_customers()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2 or 3.")


main()
