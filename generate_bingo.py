import json
import os

# Create directories if they don't exist
os.makedirs("data/bingo/advancement/bingo", exist_ok=True)
os.makedirs("data/bingo/function/bingo", exist_ok=True)

# The list of items to use
try:
    with open('bingo_items.txt', 'r') as f:
        items = [line.strip() for line in f if line.strip()]
except FileNotFoundError:
    print(f"Error: The file was not found. Please create it and list your items.")
    exit()

total_items = len(items)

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
for  item in items:
    item_id = item.split(':')[-1]

    # 1. Generate function file
    function_content = f"""scoreboard players add @s bingo_progress 1
tellraw @a [{{"text":"L","color":"#fead3f"}},{{"text":"S","color":"#f18a58"}},{{"text":"U","color":"#e46771"}},{{"text":"V","color":"#d7458b"}},{{"text":"E","color":"#ca22a4"}},{{"text":"S ","color":"dark_purple"}},{{"text":"Bingo >> ","color":"dark_purple"}},{{"selector":"@s", "color":"white"}},{{"text":" has got ","color":"gold"}},{{"text":"{item_id.replace('_', ' ')}", "color":"yellow", "bold":true}},{{"text":" <","color":"white","bold":true}},{{"score":{{"name":"@s","objective":"bingo_progress"}},"color":"red", "bold":true}},{{"text":"/{total_items}>","color":"white","bold":true}}]
function bingo:check_win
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

# Generate the check_win function
check_win_content = f"""execute as @s[scores={{bingo_progress={total_items}}}] run function bingo:bingo/win
"""
with open(f'data/bingo/function/check_win.mcfunction', 'w') as f:
    f.write(check_win_content)

# Generate the win condition function
win_function_content = """title @a title {"text":"BINGO!","color":"gold"}
title @a subtitle {"text":"You got all the items!","color":"aqua"}
tellraw @a [{"text":"L","color":"#fead3f"},{"text":"S","color":"#f18a58"},{"text":"U","color":"#e46771"},{"text":"V","color":"#d7458b"},{"text":"E","color":"#ca22a4"},{"text":"S ","color":"dark_purple"},{"text":"Bingo >> ","color":"dark_purple"},{"selector":"@s","color":"white"},{"text":" has gotten ","color":"gold"}, {"text":"BINGO!","color":"yellow","bold":true}]
playsound minecraft:entity.villager.celebrate master @a ~ ~ ~ 1 1.5
"""
with open(f'data/bingo/function/bingo/win.mcfunction', 'w') as f:
    f.write(win_function_content)