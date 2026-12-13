
from logic import check_password, suggest_fix
from errors import InvalidPasswordError, InvalidChoiceError


def main():

    print("================================")
    print("     PASSWORD STRENGTH CHECKER")
    print("================================")

    while True:

        print("\n1. check password")
        print("2. Exit")

        try:
            choice = input("\nEnter your choice: ")

            if choice == "1":

                password = input("Enter your password: ")

                score, strength, missing = check_password(password)

                print("\n----- PASSWORD REPORT -----")
                print("Score:", score, "/ 5")
                print("Strength:", strength)

                if missing:
                    print("\nMissing Rules:")
                    for rule in missing:
                        print("-", rule)
                else:
                    print("\nAll password rules are satisfied!")

                suggest_fix(missing)

            elif choice == "2":
                print("\nThank you for using Password Strength Checker!")
                break

            else:
                raise InvalidChoiceError(
                    "Invalid choice! Please enter 1 or 2."
                )

        except InvalidPasswordError as e:
            print("Password Error:", e)

        except InvalidChoiceError as e:
            print("Input Error:", e)

        except (EOFError, KeyboardInterrupt):
            print("\nProgram stopped safely.")
            break

        except Exception as e:
            print("Unexpected error:", e)
00
if __name__ == "__main__":hyhh
    main()
