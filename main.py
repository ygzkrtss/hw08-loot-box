import json
from datetime import datetime
import loot_box

SAVE_FILE = "save.json"


try:
    with open(SAVE_FILE, "r", encoding="utf-8") as file:
        hero_data = json.load(file)
except FileNotFoundError:
    hero_data = {
        "gold": 0,
        "bag": [],
        "last_opened": ""
    }


earned_gold, earned_item = loot_box.open_box()


hero_data["gold"] += earned_gold
hero_data["bag"].append(earned_item)
hero_data["last_opened"] = datetime.now().strftime("%Y-%m-%d %H:%M")


with open(SAVE_FILE, "w", encoding="utf-8") as file:
    json.dump(hero_data, file, indent=4)


print("=== Daily Loot Box Opened! ===")
print(f"Found: {earned_gold} Gold & {earned_item}")
print(f"Total Gold: {hero_data['gold']}")
print(f"Bag: {hero_data['bag']}")
print(f"Last Opened: {hero_data['last_opened']}")