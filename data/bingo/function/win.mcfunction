title @a title {"text":"BINGO!","color":"gold"}
title @a subtitle [{"selector":"@s", "color":"white"},{"text":" got all the items!","color":"aqua"}]
tellraw @a [{"text":"L","color":"#fead3f"},{"text":"S","color":"#f18a58"},{"text":"U","color":"#e46771"},{"text":"V","color":"#d7458b"},{"text":"E","color":"#ca22a4"},{"text":"S ","color":"dark_purple"},{"text":"Bingo >> ","color":"dark_purple"},{"selector":"@s","color":"white"},{"text":" has gotten ","color":"gold"}, {"text":"BINGO!","color":"yellow","bold":true}]
playsound minecraft:entity.villager.celebrate master @a ~ ~ ~ 1 1.5
