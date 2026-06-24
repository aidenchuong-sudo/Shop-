class Shop:
    def __init__(self):
        self.inventory = {
            "sword": "20 gold",
            "jar": "5 gold",
            "bow and 20 arrows": "15 gold",
            "food": "10 gold"
        }



    def greet(self):
        print("welcome, tell me what you whould like to buy")


    def list_items(self):
        print("/n---In stock---")
        for item,price in self.invetory.items():
            print(f"-{item}: {price}")
        print("--------------")    



my_shop = Shop()

my_shop.greet()
my_shop.list_goods()