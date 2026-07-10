from exceptions import OzZooError
from zoo import Zoo
from manager import Manager


def ask_int(prompt: str, min_val: int | None = None, max_val: int | None = None) -> int:
    while True:
        try:
            val = int(input(prompt).strip())
            if min_val is not None and val < min_val:
                print(f"Enter a number >= {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"Enter a number <= {max_val}.")
                continue
            return val
        except ValueError:
            print("Please enter a valid number.")


def main():
    print("Welcome to OzZoo! 🐨🦘🦅")
    manager = Manager(input("Enter manager name: ").strip() or "Manager")
    zoo = Zoo(name="OzZoo", starting_money=200)

    print(f"\n{manager} — your zoo starts with ${zoo.money}.\n")

    while True:
        print("\n" + zoo.status_text())
        print("\n--- MENU ---")
        print("1) Build Enclosure")
        print("2) Buy Animal")
        print("3) Buy Food")
        print("4) Feed Enclosure")
        print("5) Clean Enclosure")
        print("6) Set Ticket Price")
        print("7) End Day")
        print("0) Exit")

        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                name = input("Enclosure name: ").strip() or "Enclosure"
                habitat = input("Habitat type (forest/grassland/aviary): ").strip().lower()
                capacity = ask_int("Capacity (1-10): ", 1, 10)
                zoo.build_enclosure(name, habitat, capacity)
                print("Enclosure built successfully.")

            elif choice == "2":
                if not zoo.enclosures:
                    print("Build an enclosure first.")
                    continue
                idx = ask_int("Enclosure index: ", 0, len(zoo.enclosures) - 1)
                a_type = input("Animal type (koala/kangaroo/eagle): ").strip().lower()
                a_name = input("Animal name: ").strip() or a_type.title()
                zoo.buy_animal(idx, a_type, a_name)
                print("Animal purchased and placed successfully.")

            elif choice == "3":
                food = input("Food (eucalyptus/grass/meat): ").strip().lower()
                qty = ask_int("Quantity: ", 1, 999)
                zoo.buy_food(food, qty)
                print("Food purchased successfully.")

            elif choice == "4":
                if not zoo.enclosures:
                    print("No enclosures to feed.")
                    continue
                idx = ask_int("Enclosure index: ", 0, len(zoo.enclosures) - 1)
                fed = zoo.feed_enclosure(idx)
                print(f"Fed {fed} animals in enclosure.")

            elif choice == "5":
                if not zoo.enclosures:
                    print("No enclosures to clean.")
                    continue
                idx = ask_int("Enclosure index: ", 0, len(zoo.enclosures) - 1)
                zoo.clean_enclosure(idx)
                print("Enclosure cleaned.")

            elif choice == "6":
                new_price = ask_int("New ticket price (1-50): ", 1, 50)
                zoo.ticket_price = new_price
                print("Ticket price updated.")

            elif choice == "7":
                report = zoo.advance_day()
                print("\n--- DAY REPORT ---")
                print(f"Visitors: {report['visitors']}")
                print(f"Income (tickets+donations): ${report['income']}")
                if report["births"]:
                    for b in report["births"]:
                        print("Birth:", b)
                if report["deaths"] > 0:
                    print(f"Deaths: {report['deaths']}")
                if report["event"]:
                    print("Event:", report["event"])
                print("------------------")

            elif choice == "0":
                print("Thanks for playing OzZoo! 👋")
                break

            else:
                print("Invalid option.")

        except OzZooError as e:
            # Custom game errors handled gracefully (no crash)
            print(f"⚠️  Action failed: {e}")
        except Exception as e:
            # Catch-all for safety (still no crash)
            print(f"❌ Unexpected error: {e}")


if __name__ == "__main__":
    main()