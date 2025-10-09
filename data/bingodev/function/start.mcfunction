scoreboard objectives remove bingo_progress
scoreboard objectives add bingo_progress dummy
advancement revoke @a from bingo:bingo/root
advancement grant @a only bingo:bingo/root

tellraw @a [{"text":"L","color":"#fead3f"},{"text":"S","color":"#f18a58"},{"text":"U","color":"#e46771"},{"text":"V","color":"#d7458b"},{"text":"E","color":"#ca22a4"},{"text":"S ","color":"dark_purple"}, {"text":"Bingo >> ","color":"dark_purple"},{"text":"All bingo cards have been reset","color":"white"}]
