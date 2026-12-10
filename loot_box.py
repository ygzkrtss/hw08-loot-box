import random

def open_box():
    gold = random.randint(20, 100)
    items = ["Potion", "Scroll", "Gem"]
    item = random.choice(items)
    return (gold, item)

if __name__ == "__main__":
    print("Test kutusu açıldı:", open_box())