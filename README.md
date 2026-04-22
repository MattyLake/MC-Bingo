# Minecraft Bingo Datapack

## How to use

1. Place the repository in the `datapacks` folder of your Minecraft world.
2. In the `bingo_items.txt` file, list the items you want to include in the bingo game, one per line. You can use item IDs like `minecraft:stone` or `minecraft:diamond_sword`. You can check the [Minecraft Wiki](https://minecraft.fandom.com/wiki/Item) for a list of item IDs.
3. Run the `generate_bingo.py` script to generate the necessary functions and advancements for the bingo game. This script will read the `bingo_items.txt` file and create the required files in the `data/bingo` directory.
4. Start your Minecraft world and use the command `/reload` to load the datapack. If this is being pushed to a minecraft server, there should be no need for a full restart.
5. Use the command `/function bingodev:start` to start the bingo game. This will reset all players' bingo cards.
