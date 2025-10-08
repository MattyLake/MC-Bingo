import json
import os

# Create directories if they don't exist
os.makedirs("data/bingo/advancement/bingo", exist_ok=True)
os.makedirs("data/bingo/function/bingo", exist_ok=True)

# The list of items to use
items = []
with open('bingo_items.txt', 'r') as f:
    for line in f:
        items.append(line.strip())

# Generate root advancement
root_adv_data = {
    "display": {
        "icon": {"id": "minecraft:filled_map", "count": 1},
        "title": "LSUVES Bingo",
        "description": "Collect items to get a bingo!",
        "background": "minecraft:textures/gui/advancements/backgrounds/stone.png",
        "show_toast": False,
        "announce_to_chat": False
    },
    "criteria": {
        "impossible": {
            "trigger": "minecraft:impossible"
        }
    }
}
with open('data/bingo/advancement/bingo/root.json', 'w') as f:
    json.dump(root_adv_data, f, indent=4)

# Generate individual item advancements and functions
for item in items:
    item_id = item.split(':')[-1]
    
    # 1. Generate function file
    function_content = f"""scoreboard players add @s bingo_progress 1
tellraw @a [{{"text":"<","color":"white","bold":true}},{{"selector":"@s","color":"aqua"}},{{"text":">","color":"white","bold":true}},{{"text":" has got {item_id.replace('_', ' ')}.","color":"gold"}},{{"text":" <","color":"white","bold":true}},{{"score":{{"name":"@s","objective":"bingo_progress"}},"color":"red"}},{{"text":"/{len(items)}>","color":"white","bold":true}}]
"""
    with open(f'data/bingo/function/bingo/{item_id}.mcfunction', 'w') as f:
        f.write(function_content)
        
    # 2. Generate advancement JSON
    adv_data = {
        "display": {
            "icon": {"id": item, "count": 1},
            "title": f"Got a {item_id.replace('_', ' ')}",
            "description": f"Collect a {item_id.replace('_', ' ')} for the bingo card.",
            "frame": "task",
            "show_toast": False,
            "announce_to_chat": False,
        },
        "parent": "bingo:bingo/root",
        "criteria": {
            f"obtain_{item_id}": {
                "trigger": "minecraft:inventory_changed",
                "conditions": {
                    "items": [
                        {"items": item}
                    ]
                }
            }
        },
        "rewards": {
            "function": f"bingo:bingo/{item_id}"
        }
    }
    with open(f'data/bingo/advancement/bingo/got_{item_id}.json', 'w') as f:
        json.dump(adv_data, f, indent=4)