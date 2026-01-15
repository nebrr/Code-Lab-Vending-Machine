import random
import time
 
 
class VendingMachine:
    def __init__(self):
        # Inventory stores all items in the vending machine
        self.inventory = {  
            "1": {"name": "Lays Chips", "price": 4.50, "stock": 3},
            "2": {"name": "Dorritos", "price": 8.00, "stock": 1},
            "3": {"name": "Corn Chips", "price": 2.00, "stock": 10},
            "4": {"name": "Banana Chips", "price": 4.50, "stock": 9},
  
            "5": {"name": "Banana Milk", "price": 4.50, "stock": 9},
            "6": {"name": "Milk", "price": 6.50, "stock": 3},
            "7": {"name": "Chocolate Milk", "price": 3.50, "stock": 9},
            "8": {"name": "Coke", "price": 2.50, "stock": 10},
            "9": {"name": "Strawberry Milk", "price": 2.50, "stock": 9},

            "10": {"name": "Kitkat", "price": 2.50, "stock": 2},
            "11": {"name": "Toblerone", "price": 5.50, "stock": 3},
            "12": {"name": "Mars", "price": 2.50, "stock": 6},
            "13": {"name": "Twix", "price": 2.50, "stock": 9},
            "14": {"name": "Dairy Milk", "price": 4.50, "stock": 8},

            "15": {"name": "Skittles", "price": 2.50, "stock": 6},
            "16": {"name": "Nerds", "price": 2.50, "stock": 7},
            "17": {"name": "M&M's", "price": 2.50, "stock": 8},
            "18": {"name": "Sour Patch Kids", "price": 2.50, "stock": 8},
            "19": {"name": "Airheads", "price": 2.50, "stock": 8},

            "20": {"name": "Egg Sandwich", "price": 5.50, "stock": 2},
            "21": {"name": "Ham Sandwich", "price": 5.50, "stock": 8},
            "22": {"name": "Bacon Sandwich", "price": 5.50, "stock": 1},
            "23": {"name": "Cheese Sandwich", "price": 5.50, "stock": 1},
            "24": {"name": "Chicken Sandwich", "price": 5.50, "stock": 0},

            "25": {"name": "Iced Espresso", "price": 5.50, "stock": 2},
            "26": {"name": "Iced Americano", "price": 5.50, "stock": 5},
            "27": {"name": "Iced Mocha", "price": 4.50, "stock": 1},
            "28": {"name": "Black Coffee", "price": 3.50, "stock": 8},
            "29": {"name": "Iced Cappuccino", "price": 4.50, "stock": 3},
            "30": {"name": "Starbucks Frappuccino", "price": 7.50, "stock": 8},
        }

         # This keeps track of the money the user puts in
        self.balance = 0
         # Name of the vending machine
        self.name = "Vee"
         # This function makes the vending machine talk
    def speak(self, message):
        print(f"[{self.name}]: {message}")
         # Small delay so it looks cool yk yk
        time.sleep(0.8)


         # This function shows all items and their prices
    def display_menu(self):
        print("\n--- The Goods ---")
         # Go through every item in the inventory
        for code, item in self.inventory.items():
           # If item is available, show price
            if item["stock"] > 0:
                print(f"[{code}] {item['name']} - ${item['price']}")
            else:
               # If out of stock, show GONE
                print(f"[{code}] {item['name']} - GONE (RIP)")
        print("-----------------\n")

  # This function runs the vending machine over and over 
    def start(self):
        while True:
            # Show the menu every time
            self.display_menu()
               # Ask the user for their choice
            choice = input("What are we thinking? (Enter code or Q to quit): ").upper()
           
            # If user wants to quit, stop the loop
            if choice == "Q":
                self.speak("Aight, don't cheat on me on some other vending machine .")
                break
            # If the choice does not exist
            if choice not in self.inventory:
                self.speak("yeahhh... Unfortunately buddy I don't have that")
                continue

            item = self.inventory[choice]
             # If item is out of stock
            if item["stock"] <= 0:
                self.speak(f"Ugh, I'm fresh out of {item['name']}. It was popular today. My bad.")
                continue

            try:
                   # Ask user for money
                money = float(input(f"That'll be ${item['price']}. Toss some cash in: "))
            except ValueError:
               # If input is not a number
                self.speak("That's... not money. Try again when you've got actual currency.")
                continue
               # Add money to balance
            self.balance += money

            if self.balance < item["price"]:
                 # If not enough money
                self.speak(
                    f"Oof, you're short by ${item['price'] - self.balance:.2f}. "
                    "I can't do favors, I've got a boss too."
                )
                self.balance = 0
                continue
              # If enough money, dispense item
            self.dispense(choice)
# This function handles giving the item and change
    def dispense(self, code):
        item = self.inventory[code]
        self.speak(f"Dropping your {item['name']} now...")
         # Sound effect for it be cool again heheheheh
        time.sleep(1)
        print("*CLUNK*")

        item["stock"] -= 1
         # Calculate change
        change = self.balance - item["price"]
        self.balance = 0
         # Give change if needed
        if change > 0:
            self.speak(f"And here's your ${change:.2f} back. Don't spend it all in one place.")
          
          # Random fun comment after purchase
        comments = [
            "Finally. Someone with good taste!",
            "hmmm. You tryna be different huh?",
            "Hope that helps you get through the next hour!"
        ]
        self.speak(random.choice(comments))


# Run the vending machine
machine = VendingMachine()
machine.start()
