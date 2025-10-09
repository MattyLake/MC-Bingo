tellraw @a [{"text":"Minecraft >> ","color":"dark_aqua"},{"text":"LSUVES Bingo Datapack loaded","color":"white"}]
tellraw @a [{"text":"© Copyright MattyLake 2025","color":"blue"}]

scoreboard objectives remove bingo_progress
scoreboard objectives add bingo_progress dummy
advancement revoke @a from bingo:bingo/root
advancement grant @a only bingo:bingo/root
