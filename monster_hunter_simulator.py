import random

# The holy grail of variables. putting them inside the loop would cause the program to
# not function properly, so they are all out here.
# there are 36 variables here, there might be more
monster_health = 0
player_health = 5000
max_player_health = 5000
attack_modifier = 1.00
defense_modifier = 1.00
health_potion = 5
attack_potion = 5
defense_potion = 5
special_attack = 0
rock_monster_charge = 0
player_level = 1
monster_ramp_up = 1
monster_health_up = 1
health_ramp_up = 1
health_ramp_up2 = 0
# boss variables-----------------------------------------------------------
boss_battle_unlocked = 30
boss_ramp_up = 1
boss_battle = 0 
boss_attack_negation = 1
boss_defense_negation = 1
shadow_boss_active = 0
phoenix_active = 0
living_tree_active = 0
siren_active = 0
earth_elemental_active = 0
phoenix_special_charge_stall = 0
phoenix_special_charge = 0
tree_special_charge_stall = 0
tree_special_charge = 0
siren_special_charge_stall = 0
siren_special_charge = 0
earth_special_charge_stall = 0 
earth_special_charge = 0
shadow_special_charge_stall = 0
shadow_special_charge = 0
shadow_charge_attack = 0
while True:
    # picks a random monster for you to fight, also sets monster health variable
    #also how bosses are picked
    if player_level == boss_battle_unlocked:
        variable = 5
        boss_battle_unlocked += 30
        boss_picker = random.randint(1, 61)
        boss_battle += 1
        if boss_picker <= 15:
            phoenix_active += 1
            boss_attack_negation += 1
            boss_defense_negation += 1
            monster_health += 125000 * boss_ramp_up
            if boss_ramp_up == 1:
                boss_ramp_up += 1
            else:
                boss_ramp_up += 2
            print("_________________________________")
            print("      !!! BOSS BATTLE !!! ")
            print("    You encountered the boss")
            print()
            print("         Fire Phoenix")
            print()
            print(" Health: " + str(int(monster_health)) + " | Atk 500 - 1000")
            print(" Your potion effects are halved")
            print("_________________________________")
        elif boss_picker <= 30:
            living_tree_active += 1
            boss_attack_negation += 1
            boss_defense_negation += 1
            monster_health += 100000 * boss_ramp_up
            if boss_ramp_up == 1:
                boss_ramp_up += 1
            else:
                boss_ramp_up += 2
            print("_________________________________")
            print("      !!! BOSS BATTLE !!! ")
            print("    You encountered the boss")
            print()
            print("        Giant Living Tree")
            print()
            print(" Health: " + str(int(monster_health)) + " | Atk 1000 - 1500")
            print(" Your potion effects are halved")
            print("_________________________________")
        elif boss_picker <= 45:
            siren_active += 1
            boss_attack_negation += 1
            boss_defense_negation += 1
            monster_health += 120000 * boss_ramp_up
            if boss_ramp_up == 1:
                boss_ramp_up += 1
            else:
                boss_ramp_up += 20
            print("_________________________________")
            print("      !!! BOSS BATTLE !!! ")
            print("    You encountered the boss")
            print()
            print("            Siren")
            print()
            print(" Health: " + str(int(monster_health)) + " | Atk 750 - 1250")
            print(" Your potion effects are halved")
            print("_________________________________")
        elif boss_picker <= 60:
            earth_elemental_active += 1 
            boss_attack_negation += 1
            boss_defense_negation += 1
            monster_health += 150000 * boss_ramp_up
            if boss_ramp_up == 1:
                boss_ramp_up += 1
            else:
                boss_ramp_up += 2
            print("_________________________________")
            print("      !!! BOSS BATTLE !!! ")
            print("    You encountered the boss")
            print()
            print("         Earth Elemental")
            print()
            print(" Health: " + str(int(monster_health)) + " | Atk 1333 - 1333")
            print(" Your potion effects are halved")
            print("_________________________________")
        elif boss_picker == 61:
            boss_attack_negation = attack_modifier 
            boss_defense_negation = defense_modifier
            shadow_boss_active += 1
            monster_health += 250000 * boss_ramp_up
            if boss_ramp_up == 1:
                boss_ramp_up += 1
            else:
                boss_ramp_up += 2
            print("_________________________________")
            print("      !!! BOSS BATTLE !!! ")
            print("    You encountered the boss")
            print()
            print("       God of destruction ")
            print()
            print(" Health: " + str(int(monster_health)) + " | Atk 1000 - 2500")
            print(" Your potion effects are voided")
            print("_________________________________")
    elif player_level < boss_battle_unlocked:
        variable = random.randint(1, 4)
        if variable == 1:
            monster_health += 2500 * monster_health_up
            print("_________________________________")
            print()
            print("You encountered a fire monster")
            print("Health: " + str(int(monster_health)) + " | Atk: 100 - 350")
            print("_________________________________")
        elif variable == 2:
            monster_health += 1000 * monster_health_up
            print("________________________________")
            print()
            print("You encountered a grass monster")
            print("Health: " + str(int(monster_health)) + " | Atk: 300 - 500")
            print("________________________________")
        elif variable == 3:
            monster_health += 2000 * monster_health_up
            print("_________________________________")
            print()
            print("You encountered a water monster")
            print("Health: " + str(int(monster_health)) + " | Atk: 100 - 500")
            print("_________________________________")
        elif variable == 4:
            monster_health += 5000 * monster_health_up
            print("________________________________")
            print()
            print("You encountered a rock monster")
            print("Health: " + str(int(monster_health)) + " | Atk: 333 - 333")
            print("________________________________")
    # entire fight sequence stuck into one while loop
    while True:
        #
        if player_health <= 0 and monster_health <= 0:
            player_health = 0
            monster_health = 0
            break
        elif player_health <= 0:
            player_health = 0
            break
        elif monster_health <= 0:
            monster_health = 0
            break
        if boss_battle == 0:
            print("  |The monster has " + str(int(monster_health)) + " health|")
            print("     |You have " + str(int(player_health)) + " health|")
            print("            Level: " + str(player_level))
        elif boss_battle == 1:
            print("   |The Boss has " + str(int(monster_health)) + " health|")
            print("     |You have " + str(int(player_health)) + " health|")
            print("            Level: " + str(player_level))
        print()
        print("You are fighting, what do you want to do?")
        print("1. Attack")
        print("2. Defend") 
        print("3. Item")
        print("4. Special")
        print()
        choice = input()
        print()
        
        
    # i put a loop into another loop, this is how they pick their answer
    # its in a loop so if they pick something thats not listed then it will tell them
    # that thats not an option and it wont move on
        while True:
            if choice == "1" or choice == "Attack" or choice == "attack" or choice == "Atk" or choice == "atk":
                damage = random.randint(1, 250)
                damage_modifier = (attack_modifier / boss_attack_negation)
                if damage_modifier < 1:
                    damage_modifier = 1
                damage *= damage_modifier
                if boss_battle == 1:
                    print("you raise your sword, and deal " + str(damage) + " damage to the boss")
                else:
                    print("you raise your sword, and deal " + str(damage) + " damage to the monster")
                monster_health -= damage
                print()
                break
            elif choice == "2" or choice == "Defend" or choice == "defend" or choice == "Def" or choice == "def":
                print("You raise your shield. You are getting ready to defend yourself")
                defense = random.randint(100, 500)
                defense_modifier_2 = (defense_modifier / boss_defense_negation)
                if defense_modifier_2 < 1:
                    defense_modifier_2 = 1
                defense *= defense_modifier_2
                attack_blocked = defense
                print("you will now negate " + str(attack_blocked) + " points of damage")
                print()
                break
            elif choice == "3" or choice == "Item" or choice == "item":
                print("You reach into your bag, and see what item you can use.")
                break
            elif choice == "4" or choice == "Special" or choice == "special" or choice == "Spec" or choice == "spec":
                print("You charge up your special attack...")
                special_attack += 1
                if special_attack < 3:
                    if variable != 4:
                        if variable == 1:
                            monster_damage = (random.randint(200, 700) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage
                            print("the monster sees you charging up, and attacks, dealing " + str(monster_damage) + " damage")
                            print()
                            break
                        elif variable == 2:
                            monster_damage = (random.randint(600, 1000) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage
                            print("the monster sees you charging up, and attacks, dealing " + str(monster_damage) + " damage")
                            print()
                            break
                        elif variable == 3:
                            monster_damage = (random.randint(200, 1000) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage
                            print("the monster sees you charging up, and attacks, dealing " + str(monster_damage) + " damage")
                            print()
                            break
        # The bosses have special attacks like the player
                        elif variable == 5:
                            if phoenix_special_charge_stall == 5:
                                if phoenix_special_charge == 3:
                                    phoenix_special_attack = random.randint(1, 4)
                                    phoenix_special_damage = random.randint(2500, 5000)
                                    if phoenix_special_attack == 1:
                                        print("The Boss unleashes its special attack Wall of Fire dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    elif phoenix_special_attack == 2:
                                        print("The Boss unleashes its special attack Fire Beam dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    elif phoenix_special_attack == 3:
                                        print("The Boss unleashes its special attack Fire Storm dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    elif phoenix_special_attack == 4:
                                        print("The Boss unleashes its special attack Volcano dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    print()
                                else:    
                                    print("The Boss charges its special attack...")
                                    print()
                                    phoenix_special_charge += 1
                            elif tree_special_charge_stall == 5:
                                if tree_special_charge == 3:
                                    tree_special_attack = random.randint(1, 4)
                                    tree_special_damage = random.randint(2500, 5000)
                                    if tree_special_attack == 1:
                                        print("The Boss unleashes its special attack Poison Bomb dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    elif tree_special_attack == 2:
                                        print("The Boss unleashes its special attack Root Stab dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    elif tree_special_attack == 3:
                                        print("The Boss unleashes its special attack Amber Trap dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    elif tree_special_attack == 4:
                                        print("The Boss unleashes its special attack Razor Leaf Barrage dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    print()
                                else:
                                    print("The Boss charges its special attack...")
                                    print()
                                    tree_special_charge += 1
                            elif siren_special_charge_stall == 5:
                                if siren_special_charge == 3:
                                    siren_special_attack = random.randint(1, 4)
                                    siren_special_damage = random.randint(2500, 5000)
                                    if siren_special_attack == 1:
                                        print("The Boss unleashes its special attack Tsunami dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    elif siren_special_attack == 2:
                                        print("The Boss unleashes its special attack Water Beam dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    elif siren_special_attack == 3:
                                        print("The Boss unleashes its special attack Song of Death dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    elif siren_special_attack == 4:
                                        print("The Boss unleashes its special attack Hurricane dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    print()
                                else:
                                    print("The Boss charges its special attack...")
                                    print()
                                    siren_special_charge += 1
                            elif earth_special_charge_stall == 5:
                                if earth_special_charge == 3:
                                    earth_special_attack = random.randint(1, 4)
                                    earth_special_damage = random.randint(2500, 5000)
                                    if earth_special_attack == 1:
                                        print("The Boss unleashes its special attack Shockwave dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    elif earth_special_attack == 2:
                                        print("The Boss unleashes its special attack Rock Beam dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    elif earth_special_attack == 3:
                                        print("The Boss unleashes its special attack Spike Storm dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    elif earth_special_attack == 4:
                                        print("The Boss unleashes its special attack Earthquake dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    print()
                                else:
                                    print("The Boss charges its special attack...")
                                    print()
                                    earth_special_charge += 1
                            elif shadow_special_charge_stall == 5:
                                if shadow_special_charge == 5:
                                    shadow_special_attack = random.randint(1, 4)
                                    shadow_special_damage = random.randint(5000, 10000)
                                    if shadow_special_attack == 1:
                                        print("The Boss unleashes its special attack Beam of Destruction dealing " + str(shadow_special_damage) + " damage")
                                        player_health -= shadow_special_damage
                                        shadow_special_charge = 0
                                        shadow_special_charge_stall = 0
                                    elif shadow_special_attack == 2:
                                        print("The Boss unleashes its special attack Black Hole dealing " + str(shadow_special_damage) + " damage")
                                        player_health -= shadow_special_damage
                                        shadow_special_charge = 0
                                        shadow_special_charge_stall = 0
                                    elif shadow_special_attack == 3:
                                        print("The Boss unleashes its special attack Blade of Destruction dealing " + str(shadow_special_damage) + " damage")
                                        player_health -= shadow_special_damage
                                        shadow_special_charge = 0
                                        shadow_special_charge_stall = 0
                                    elif shadow_special_attack == 4:
                                        print("The Boss unleashes its special attack Destruction Bomb dealing " + str(shadow_special_damage) + " damage")
                                        player_health -= shadow_special_damage
                                        shadow_special_charge = 0
                                        shadow_special_charge_stall = 0
                                    print()
                                else:    
                                    print("The Boss charges its special attack...")
                                    print()
                                    shadow_special_charge += 1
                            else: 
                                if phoenix_active == 1:
                                    boss_damage = random.randint(500, 1000) * 2
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print("the boss sees you charging your special " + str(boss_damage) + " damage")
                                    print()
                                    phoenix_special_charge_stall += 1
                                    player_health -= boss_damage
                                elif living_tree_active == 1:
                                    boss_damage = random.randint(1000, 1500) * 2
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print("the boss sees you charging your special " + str(boss_damage) + " damage")
                                    print()
                                    tree_special_charge_stall += 1
                                    player_health -= boss_damage
                                elif siren_active == 1:
                                    boss_damage = random.randint(750, 1250) * 2
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print("the boss sees you charging your special " + str(boss_damage) + " damage")
                                    print()
                                    siren_special_charge_stall += 1
                                    player_health -= boss_damage
                                elif earth_elemental_active == 1:
                                    boss_damage = random.randint(1333, 1333) * 2
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print("the boss sees you charging your special " + str(boss_damage) + " damage")
                                    print()
                                    earth_special_charge_stall += 1
                                    player_health -= boss_damage
                                elif shadow_boss_active == 1:
                                    if shadow_charge_attack < 2:
                                        shadow_charge_attack += 1
                                        print("The boss charges up its attack")
                                        print()
                                    elif shadow_charge_attack >= 2:
                                        boss_damage = random.randint(1000, 2500)
                                        print("the boss unleashes its attack, dealing " + str(boss_damage) + " damage")
                                        print()
                                        shadow_special_charge_stall += 1
                                        player_health -= boss_damage
                                        shadow_charge_attack = 0
                    elif variable == 4:
                        if rock_monster_charge < 1:  
                            rock_monster_charge += 1
                            print("The rock monster charges up its attack")
                            print()
                            break
                        elif rock_monster_charge >= 1:
                            monster_damage = (random.randint(666, 666) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage 
                            print("the monster unleashes his attack, dealing " + str(monster_damage) + " damage")
                            rock_monster_charge -= rock_monster_charge
                            print()
                            break
            # i cant remove this break below the comment or it can cause the program to break(haha)
            # i have no idea why it does this. maybe its a problem with exiting the loop
                break
            else:
                print()
                print("That is not a valid choice. Please try again")
                print()
                break
    # how the monster does damage to you
        if choice == "1" or choice == "Attack" or choice == "attack" or choice == "Atk" or choice == "atk":
            if variable == 1:
                monster_damage = (random.randint(100, 350) / defense_modifier) * monster_ramp_up
                player_health -= monster_damage
                print("the monster fights back, dealing " + str(monster_damage) + " damage")
                print()
            elif variable == 2:
                monster_damage = (random.randint(300, 500) / defense_modifier) * monster_ramp_up
                player_health -= monster_damage
                print("the monster fights back, dealing " + str(monster_damage) + " damage")
                print()
            elif variable == 3:
                monster_damage = (random.randint(100, 500) / defense_modifier) * monster_ramp_up
                player_health -= monster_damage
                print("the monster fights back, dealing " + str(monster_damage) + " damage")
                print()
            elif variable == 4:
                if rock_monster_charge < 1:  
                    rock_monster_charge += 1
                    print("The rock monster charges up its attack")
                    print()
                elif rock_monster_charge >= 1:
                    monster_damage = (random.randint(333, 333) / defense_modifier) * monster_ramp_up
                    player_health -= monster_damage 
                    print("the monster unleashes his attack, dealing " + str(monster_damage) + " damage")
                    rock_monster_charge -= rock_monster_charge
                    print()
            elif variable == 5:
                if phoenix_special_charge_stall == 5:
                    if phoenix_special_charge == 3:
                        phoenix_special_attack = random.randint(1, 4)
                        phoenix_special_damage = random.randint(2500, 5000)
                        if phoenix_special_attack == 1:
                            print("The Boss unleashes its special attack Wall of Fire dealing " + str(phoenix_special_damage) + " damage")
                            player_health -= phoenix_special_damage
                            phoenix_special_charge = 0
                            phoenix_special_charge_stall = 0
                        elif phoenix_special_attack == 2:
                            print("The Boss unleashes its special attack Fire Beam dealing " + str(phoenix_special_damage) + " damage")
                            player_health -= phoenix_special_damage
                            phoenix_special_charge = 0
                            phoenix_special_charge_stall = 0
                        elif phoenix_special_attack == 3:
                            print("The Boss unleashes its special attack Fire Storm dealing " + str(phoenix_special_damage) + " damage")
                            player_health -= phoenix_special_damage
                            phoenix_special_charge = 0
                            phoenix_special_charge_stall = 0
                        elif phoenix_special_attack == 4:
                            print("The Boss unleashes its special attack Volcano dealing " + str(phoenix_special_damage) + " damage")
                            player_health -= phoenix_special_damage
                            phoenix_special_charge = 0
                            phoenix_special_charge_stall = 0
                        print()
                    else:    
                        print("The Boss charges its special attack...")
                        print()
                        phoenix_special_charge += 1
                elif tree_special_charge_stall == 5:
                    if tree_special_charge == 3:
                        tree_special_attack = random.randint(1, 4)
                        tree_special_damage = random.randint(2500, 5000)
                        if tree_special_attack == 1:
                            print("The Boss unleashes its special attack Poison Bomb dealing " + str(tree_special_damage) + " damage")
                            player_health -= tree_special_damage
                            tree_special_charge = 0
                            tree_special_charge_stall = 0
                        elif tree_special_attack == 2:
                            print("The Boss unleashes its special attack Root Stab dealing " + str(tree_special_damage) + " damage")
                            player_health -= tree_special_damage
                            tree_special_charge = 0
                            tree_special_charge_stall = 0
                        elif tree_special_attack == 3:
                            print("The Boss unleashes its special attack Amber Trap dealing " + str(tree_special_damage) + " damage")
                            player_health -= tree_special_damage
                            tree_special_charge = 0
                            tree_special_charge_stall = 0
                        elif tree_special_attack == 4:
                            print("The Boss unleashes its special attack Razor Leaf Barrage dealing " + str(tree_special_damage) + " damage")
                            player_health -= tree_special_damage
                            tree_special_charge = 0
                            tree_special_charge_stall = 0
                        print()
                    else:
                        print("The Boss charges its special attack...")
                        print()
                        tree_special_charge += 1
                elif siren_special_charge_stall == 5:
                    if siren_special_charge == 3:
                        siren_special_attack = random.randint(1, 4)
                        siren_special_damage = random.randint(2500, 5000)
                        if siren_special_attack == 1:
                            print("The Boss unleashes its special attack Tsunami dealing " + str(siren_special_damage) + " damage")
                            player_health -= siren_special_damage
                            siren_special_charge = 0
                            siren_special_charge_stall = 0
                        elif siren_special_attack == 2:
                            print("The Boss unleashes its special attack Water Beam dealing " + str(siren_special_damage) + " damage")
                            player_health -= siren_special_damage
                            siren_special_charge = 0
                            siren_special_charge_stall = 0
                        elif siren_special_attack == 3:
                            print("The Boss unleashes its special attack Song of Death dealing " + str(siren_special_damage) + " damage")
                            player_health -= siren_special_damage
                            siren_special_charge = 0
                            siren_special_charge_stall = 0
                        elif siren_special_attack == 4:
                            print("The Boss unleashes its special attack Hurricane dealing " + str(siren_special_damage) + " damage")
                            player_health -= siren_special_damage
                            siren_special_charge = 0
                            siren_special_charge_stall = 0
                        print()
                    else:
                        print("The Boss charges its special attack...")
                        print()
                        siren_special_charge += 1
                elif earth_special_charge_stall == 5:
                    if earth_special_charge == 3:
                        earth_special_attack = random.randint(1, 4)
                        earth_special_damage = random.randint(2500, 5000)
                        if earth_special_attack == 1:
                            print("The Boss unleashes its special attack Shockwave dealing " + str(earth_special_damage) + " damage")
                            player_health -= earth_special_damage
                            earth_special_charge = 0
                            earth_special_charge_stall = 0
                        elif earth_special_attack == 2:
                            print("The Boss unleashes its special attack Rock Beam dealing " + str(earth_special_damage) + " damage")
                            player_health -= earth_special_damage
                            earth_special_charge = 0
                            earth_special_charge_stall = 0
                        elif earth_special_attack == 3:
                            print("The Boss unleashes its special attack Spike Storm dealing " + str(earth_special_damage) + " damage")
                            player_health -= earth_special_damage
                            earth_special_charge = 0
                            earth_special_charge_stall = 0
                        elif earth_special_attack == 4:
                            print("The Boss unleashes its special attack Earthquake dealing " + str(earth_special_damage) + " damage")
                            player_health -= earth_special_damage
                            earth_special_charge = 0
                            earth_special_charge_stall = 0
                        print()
                    else:
                        print("The Boss charges its special attack...")
                        print()
                        earth_special_charge += 1
                elif shadow_special_charge_stall == 5:
                    if shadow_special_charge == 5:
                        shadow_special_attack = random.randint(1, 4)
                        shadow_special_damage = random.randint(5000, 10000)
                        if shadow_special_attack == 1:
                            print("The Boss unleashes its special attack Beam of Destruction dealing " + str(shadow_special_damage) + " damage")
                            player_health -= shadow_special_damage
                            shadow_special_charge = 0
                            shadow_special_charge_stall = 0
                        elif shadow_special_attack == 2:
                            print("The Boss unleashes its special attack Black Hole dealing " + str(shadow_special_damage) + " damage")
                            player_health -= shadow_special_damage
                            shadow_special_charge = 0
                            shadow_special_charge_stall = 0
                        elif shadow_special_attack == 3:
                            print("The Boss unleashes its special attack Blade of Destruction dealing " + str(shadow_special_damage) + " damage")
                            player_health -= shadow_special_damage
                            shadow_special_charge = 0
                            shadow_special_charge_stall = 0
                        elif shadow_special_attack == 4:
                            print("The Boss unleashes its special attack Destruction Bomb dealing " + str(shadow_special_damage) + " damage")
                            player_health -= shadow_special_damage
                            shadow_special_charge = 0
                            shadow_special_charge_stall = 0
                        print()
                    else:    
                        print("The Boss charges its special attack...")
                        print()
                        shadow_special_charge += 1
                #how the boss does damage to you
                else:
                    if phoenix_active == 1:
                        boss_damage = random.randint(500, 1000)
                        boss_modifiers = defense_modifier / boss_defense_negation
                        if boss_modifiers < 1:
                            boss_modifiers = 1
                        boss_damage /= boss_modifiers
                        print("the boss fights back, dealing " + str(boss_damage) + " damage")
                        print()
                        phoenix_special_charge_stall += 1
                        player_health -= boss_damage
                    elif living_tree_active == 1:
                        boss_damage = random.randint(1000, 1500)
                        boss_modifiers = defense_modifier / boss_defense_negation
                        if boss_modifiers < 1:
                            boss_modifiers = 1
                        boss_damage /= boss_modifiers
                        print("the boss fights back, dealing " + str(boss_damage) + " damage")
                        print()
                        tree_special_charge_stall += 1
                        player_health -= boss_damage
                    elif siren_active == 1:
                        boss_damage = random.randint(750, 1250)
                        boss_modifiers = defense_modifier / boss_defense_negation
                        if boss_modifiers < 1:
                            boss_modifiers = 1
                        boss_damage /= boss_modifiers
                        print("the boss fights back, dealing " + str(boss_damage) + " damage")
                        print()
                        siren_special_charge_stall += 1
                        player_health -= boss_damage
                    elif earth_elemental_active == 1:
                        boss_damage = random.randint(1333, 1333)
                        boss_modifiers = defense_modifier / boss_defense_negation
                        if boss_modifiers < 1:
                            boss_modifiers = 1
                        boss_damage /= boss_modifiers
                        print("the boss fights back, dealing " + str(boss_damage) + " damage")
                        print()
                        earth_special_charge_stall += 1
                        player_health -= boss_damage
                    elif shadow_boss_active == 1:
                        if shadow_charge_attack < 2:
                            shadow_charge_attack += 1
                            print("The boss charges up its attack")
                            print()
                        elif shadow_charge_attack >= 2:
                            boss_damage = random.randint(1000, 2500)
                            print("the boss unleashes its attack, dealing " + str(boss_damage) + " damage")
                            print()
                            shadow_special_charge_stall += 1
                            player_health -= boss_damage
                            shadow_charge_attack = 0
    # how you defend damage from the monster, it looks somewhat similar to the attack block
        if choice == "2" or choice == "Defend" or choice == "defend" or choice == "Def" or choice == "def":
            if variable == 1:
                monster_damage = (random.randint(100, 350) / defense_modifier) * monster_ramp_up
                print("The monster readies his attack, dealing " + str(monster_damage) + " damage")
                if monster_damage <= attack_blocked:
    #--------------parry function
                    print("You successfully defended the attack from the monster, taking no damage")
                    reflected_damage = monster_damage / 5 * defense_modifier * defense_modifier
                    print("You also reflected " + str(reflected_damage) + " points of the damage back to the monster")
                    monster_health -= reflected_damage
                    print()
                    monster_damage = 0
                elif monster_damage > attack_blocked:
                    monster_damage -= attack_blocked
                    print("Your shield holds up. You take " + str(monster_damage) + " damage from the monster")
                    print()
                player_health -= monster_damage
            elif variable == 2:
                monster_damage = (random.randint(300, 500) / defense_modifier) * monster_ramp_up
                print("The monster readies his attack, dealing " + str(monster_damage) + " damage")
                if monster_damage <= attack_blocked:
                    print("You successfully defended the attack from the monster, taking no damage")
                    reflected_damage = monster_damage / 5 * defense_modifier * defense_modifier
                    print("You also reflected " + str(reflected_damage) + " points of the damage back to the monster")
                    monster_health -= reflected_damage
                    print()
                    monster_damage = 0
                elif monster_damage > attack_blocked:
                    monster_damage -= attack_blocked
                    print("Your shield holds up. You take " + str(monster_damage) + " damage from the monster")
                    print()
                player_health -= monster_damage
            elif variable == 3:
                monster_damage = (random.randint(100, 500) / defense_modifier) * monster_ramp_up
                print("The monster readies his attack, dealing " + str(monster_damage) + " damage")
                if monster_damage <= attack_blocked:
                    print("You successfully defended the attack from the monster, taking no damage")
                    reflected_damage = monster_damage / 5 * defense_modifier * defense_modifier
                    print("You also reflected " + str(reflected_damage) + " points of the damage back to the monster")
                    monster_health -= reflected_damage
                    print()
                    monster_damage = 0
                elif monster_damage > attack_blocked:
                    monster_damage -= attack_blocked
                    print("Your shield holds up. You take " + str(monster_damage) + " damage from the monster")
                    print()
                player_health -= monster_damage
            elif variable == 4:
                if rock_monster_charge < 1:
                    rock_monster_charge += 1
                    print("The rock monster charges up its attack")
                    print()
                elif rock_monster_charge >= 1:
                    monster_damage = (random.randint(333, 333) / defense_modifier) * monster_ramp_up
                    print("The monster unleashes his attack, dealing " + str(monster_damage) + " damage")
                    if monster_damage <= attack_blocked:
                        print("You successfully defended the attack from the monster, taking no damage")
                        reflected_damage = monster_damage / 5 * defense_modifier * defense_modifier
                        print("You also reflected " + str(reflected_damage) + " points of the damage back to the monster")
                        monster_health -= reflected_damage
                        rock_monster_charge -= rock_monster_charge
                        print()
                        monster_damage = 0
                    elif monster_damage > attack_blocked:
                        monster_damage -= attack_blocked
                        print("Your shield holds up. You take " + str(monster_damage) + " damage from the monster")
                        print()
                        player_health -= monster_damage
                        rock_monster_charge -= rock_monster_charge
            elif variable == 5:
                if phoenix_special_charge_stall == 5:
                    if phoenix_special_charge == 3:
                        phoenix_special_attack = random.randint(1, 4)
                        phoenix_special_damage = random.randint(2500, 5000)
                        if phoenix_special_attack == 1:
                            print("The Boss unleashes its special attack Wall of Fire dealing " + str(phoenix_special_damage) + " damage")
                            print()
                            if phoenix_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (phoenix_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                phoenix_special_damage = 0
                            elif phoenix_special_damage > attack_blocked:
                                phoenix_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(phoenix_special_damage) + " damage from the boss")
                            print()
                            player_health -= phoenix_special_damage
                            phoenix_special_charge = 0
                            phoenix_special_charge_stall = 0
                        elif phoenix_special_attack == 2:
                            print("The Boss unleashes its special attack Fire Beam dealing " + str(phoenix_special_damage) + " damage")
                            print()
                            if phoenix_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (phoenix_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                phoenix_special_damage = 0
                            elif phoenix_special_damage > attack_blocked:
                                phoenix_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(phoenix_special_damage) + " damage from the boss")
                            player_health -= phoenix_special_damage
                            phoenix_special_charge = 0
                            phoenix_special_charge_stall = 0
                        elif phoenix_special_attack == 3:
                            print("The Boss unleashes its special attack Fire Storm dealing " + str(phoenix_special_damage) + " damage")
                            print()
                            if phoenix_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (phoenix_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                phoenix_special_damage = 0
                            elif phoenix_special_damage > attack_blocked:
                                phoenix_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(phoenix_special_damage) + " damage from the boss")
                            player_health -= phoenix_special_damage
                            phoenix_special_charge = 0
                            phoenix_special_charge_stall = 0
                        elif phoenix_special_attack == 4:
                            print("The Boss unleashes its special attack Volcano dealing " + str(phoenix_special_damage) + " damage")
                            print()
                            if phoenix_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (phoenix_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                phoenix_special_damage = 0
                            elif phoenix_special_damage > attack_blocked:
                                phoenix_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(phoenix_special_damage) + " damage from the boss")
                            player_health -= phoenix_special_damage
                            phoenix_special_charge = 0
                            phoenix_special_charge_stall = 0
                        print()
                    else:    
                        print("The Boss charges its special attack...")
                        print()
                        phoenix_special_charge += 1
                elif tree_special_charge_stall == 5:
                    if tree_special_charge == 3:
                        tree_special_attack = random.randint(1, 4)
                        tree_special_damage = random.randint(2500, 5000)
                        if tree_special_attack == 1:
                            print("The Boss unleashes its special attack Poison Bomb dealing " + str(tree_special_damage) + " damage")
                            print()
                            if tree_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (tree_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                tree_special_damage = 0
                            elif tree_special_damage > attack_blocked:
                                tree_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(tree_special_damage) + " damage from the boss")
                            player_health -= tree_special_damage
                            tree_special_charge = 0
                            tree_special_charge_stall = 0
                        elif tree_special_attack == 2:
                            print("The Boss unleashes its special attack Root Stab dealing " + str(tree_special_damage) + " damage")
                            print()
                            if tree_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (tree_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                tree_special_damage = 0
                            elif tree_special_damage > attack_blocked:
                                tree_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(tree_special_damage) + " damage from the boss")
                            player_health -= tree_special_damage
                            tree_special_charge = 0
                            tree_special_charge_stall = 0
                        elif tree_special_attack == 3:
                            print("The Boss unleashes its special attack Amber Trap dealing " + str(tree_special_damage) + " damage")
                            print()
                            if tree_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (tree_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                tree_special_damage = 0
                            elif tree_special_damage > attack_blocked:
                                tree_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(tree_special_damage) + " damage from the boss")
                            player_health -= tree_special_damage
                            tree_special_charge = 0
                            tree_special_charge_stall = 0
                        elif tree_special_attack == 4:
                            print("The Boss unleashes its special attack Razor Leaf Barrage dealing " + str(tree_special_damage) + " damage")
                            print()
                            if tree_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (tree_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                tree_special_damage = 0
                            elif tree_special_damage > attack_blocked:
                                tree_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(tree_special_damage) + " damage from the boss")
                            player_health -= tree_special_damage
                            tree_special_charge = 0
                            tree_special_charge_stall = 0
                        print()
                    else:
                        print("The Boss charges its special attack...")
                        print()
                        tree_special_charge += 1
                elif siren_special_charge_stall == 5:
                    if siren_special_charge == 3:
                        siren_special_attack = random.randint(1, 4)
                        siren_special_damage = random.randint(2500, 5000)
                        if siren_special_attack == 1:
                            print("The Boss unleashes its special attack Tsunami dealing " + str(siren_special_damage) + " damage")
                            print()
                            if siren_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (siren_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                siren_special_damage = 0
                            elif siren_special_damage > attack_blocked:
                                siren_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(siren_special_damage) + " damage from the boss")
                            player_health -= siren_special_damage
                            siren_special_charge = 0
                            siren_special_charge_stall = 0
                        elif siren_special_attack == 2:
                            print("The Boss unleashes its special attack Water Beam dealing " + str(siren_special_damage) + " damage")
                            print()
                            if siren_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (siren_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                siren_special_damage = 0
                            elif siren_special_damage > attack_blocked:
                                siren_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(siren_special_damage) + " damage from the boss")
                            player_health -= siren_special_damage
                            siren_special_charge = 0
                            siren_special_charge_stall = 0
                        elif siren_special_attack == 3:
                            print("The Boss unleashes its special attack Song of Death dealing " + str(siren_special_damage) + " damage")
                            print()
                            if siren_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (siren_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                siren_special_damage = 0
                            elif siren_special_damage > attack_blocked:
                                siren_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(siren_special_damage) + " damage from the boss")
                            player_health -= siren_special_damage
                            siren_special_charge = 0
                            siren_special_charge_stall = 0
                        elif siren_special_attack == 4:
                            print("The Boss unleashes its special attack Hurricane dealing " + str(siren_special_damage) + " damage")
                            print()
                            if siren_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (siren_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                siren_special_damage = 0
                            elif siren_special_damage > attack_blocked:
                                siren_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(siren_special_damage) + " damage from the boss")
                            player_health -= siren_special_damage
                            siren_special_charge = 0
                            siren_special_charge_stall = 0
                        print()
                    else:
                        print("The Boss charges its special attack...")
                        print()
                        siren_special_charge += 1
                elif earth_special_charge_stall == 5:
                    if earth_special_charge == 3:
                        earth_special_attack = random.randint(1, 4)
                        earth_special_damage = random.randint(2500, 5000)
                        if earth_special_attack == 1:
                            print("The Boss unleashes its special attack Shockwave dealing " + str(earth_special_damage) + " damage")
                            print()
                            if earth_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (siren_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                earth_special_damage = 0
                            elif earth_special_damage > attack_blocked:
                                earth_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(earth_special_damage) + " damage from the boss")
                            player_health -= earth_special_damage
                            earth_special_charge = 0
                            earth_special_charge_stall = 0
                        elif earth_special_attack == 2:
                            print("The Boss unleashes its special attack Rock Beam dealing " + str(earth_special_damage) + " damage")
                            print()
                            if earth_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (siren_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                earth_special_damage = 0
                            elif earth_special_damage > attack_blocked:
                                earth_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(earth_special_damage) + " damage from the boss")
                            player_health -= earth_special_damage
                            earth_special_charge = 0
                            earth_special_charge_stall = 0
                        elif earth_special_attack == 3:
                            print("The Boss unleashes its special attack Spike Storm dealing " + str(earth_special_damage) + " damage")
                            print()
                            if earth_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (siren_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                earth_special_damage = 0
                            elif earth_special_damage > attack_blocked:
                                earth_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(earth_special_damage) + " damage from the boss")
                            player_health -= earth_special_damage
                            earth_special_charge = 0
                            earth_special_charge_stall = 0
                        elif earth_special_attack == 4:
                            print("The Boss unleashes its special attack Earthquake dealing " + str(earth_special_damage) + " damage")
                            print()
                            if earth_special_damage <= attack_blocked:
                                boss_defense_modifier = defense_modifier / boss_defense_negation
                                if boss_defense_modifier < 1:
                                    boss_defense_modifier = 1
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = (siren_special_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                earth_special_damage = 0
                            elif earth_special_damage > attack_blocked:
                                earth_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(earth_special_damage) + " damage from the boss")
                            player_health -= earth_special_damage
                            earth_special_charge = 0
                            earth_special_charge_stall = 0
                        print()
                    else:
                        print("The Boss charges its special attack...")
                        print()
                        earth_special_charge += 1
                elif shadow_special_charge_stall == 5:
                    if shadow_special_charge == 5:
                        shadow_special_attack = random.randint(1, 4)
                        shadow_special_damage = random.randint(5000, 10000)
                        if shadow_special_attack == 1:
                            print("The Boss unleashes its special attack Beam of Destruction dealing " + str(shadow_special_damage) + " damage")
                            print()
                            if shadow_special_damage <= attack_blocked:
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = shadow_special_damage / 5
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                shadow_special_damage = 0
                            elif shadow_special_damage > attack_blocked:
                                shadow_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(shadow_special_damage) + " damage from the boss")
                            player_health -= shadow_special_damage
                            shadow_special_charge = 0
                            shadow_special_charge_stall = 0
                        elif shadow_special_attack == 2:
                            print("The Boss unleashes its special attack Black Hole dealing " + str(shadow_special_damage) + " damage")
                            print()
                            if shadow_special_damage <= attack_blocked:
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = shadow_special_damage / 5
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                shadow_special_damage = 0
                            elif shadow_special_damage > attack_blocked:
                                shadow_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(shadow_special_damage) + " damage from the boss")
                            player_health -= shadow_special_damage
                            shadow_special_charge = 0
                            shadow_special_charge_stall = 0
                        elif shadow_special_attack == 3:
                            print("The Boss unleashes its special attack Blade of Destruction dealing " + str(shadow_special_damage) + " damage")
                            print()
                            if shadow_special_damage <= attack_blocked:
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = shadow_special_damage / 5
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                shadow_special_damage = 0
                            elif shadow_special_damage > attack_blocked:
                                shadow_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(shadow_special_damage) + " damage from the boss")
                            player_health -= shadow_special_damage
                            shadow_special_charge = 0
                            shadow_special_charge_stall = 0
                        elif shadow_special_attack == 4:
                            print("The Boss unleashes its special attack Destruction Bomb dealing " + str(shadow_special_damage) + " damage")
                            print()
                            if shadow_special_damage <= attack_blocked:
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = shadow_special_damage / 5
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                print()
                                shadow_special_damage = 0
                            elif shadow_special_damage > attack_blocked:
                                shadow_special_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(shadow_special_damage) + " damage from the boss")
                            player_health -= shadow_special_damage
                            shadow_special_charge = 0
                            shadow_special_charge_stall = 0
                        print()
                    else:
                        print("The Boss charges its special attack...")
                        print()
                        shadow_special_charge += 1
                else:
                    if phoenix_active == 1:
                        monster_damage = random.randint(500, 1000)
                        boss_defense_modifier = defense_modifier / boss_defense_negation
                        if boss_defense_modifier < 1:
                            boss_defense_modifier = 1
                        print("The boss readies his attack, dealing " + str(monster_damage) + " damage")
                        if monster_damage <= attack_blocked:
                            print("You successfully defended the attack from the boss, taking no damage")
                            reflected_damage = (monster_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                            print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                            monster_health -= reflected_damage
                            print()
                            monster_damage = 0
                        elif monster_damage > attack_blocked:
                            monster_damage -= attack_blocked
                            print("Your shield holds up. You take " + str(monster_damage) + " damage from the boss")
                            print()
                        player_health -= monster_damage
                        phoenix_special_charge_stall += 1
                    elif living_tree_active == 1:
                        monster_damage = random.randint(1000, 1500)
                        boss_defense_modifier = defense_modifier / boss_defense_negation
                        if boss_defense_modifier < 1:
                            boss_defense_modifier = 1
                        print("The boss readies his attack, dealing " + str(monster_damage) + " damage")
                        if monster_damage <= attack_blocked:
                            print("You successfully defended the attack from the boss, taking no damage")
                            reflected_damage = (monster_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                            print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                            monster_health -= reflected_damage
                            print()
                            monster_damage = 0
                        elif monster_damage > attack_blocked:
                            monster_damage -= attack_blocked
                            print("Your shield holds up. You take " + str(monster_damage) + " damage from the boss")
                            print()
                        player_health -= monster_damage
                        tree_special_charge_stall += 1
                    elif siren_active == 1:
                        monster_damage = random.randint(750, 1250)
                        boss_defense_modifier = defense_modifier / boss_defense_negation
                        if boss_defense_modifier < 1:
                            boss_defense_modifier = 1
                        print("The boss readies his attack, dealing " + str(monster_damage) + " damage")
                        if monster_damage <= attack_blocked:
                            print("You successfully defended the attack from the boss, taking no damage")
                            reflected_damage = (monster_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                            print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                            monster_health -= reflected_damage
                            print()
                            monster_damage = 0
                        elif monster_damage > attack_blocked:
                            monster_damage -= attack_blocked
                            print("Your shield holds up. You take " + str(monster_damage) + " damage from the boss")
                            print()
                        player_health -= monster_damage
                        siren_special_charge_stall += 1
                    elif earth_elemental_active == 1:
                        monster_damage = random.randint(1333, 1333)
                        boss_defense_modifier = defense_modifier / boss_defense_negation
                        if boss_defense_modifier < 1:
                            boss_defense_modifier = 1
                        print("The boss readies his attack, dealing " + str(monster_damage) + " damage")
                        if monster_damage <= attack_blocked:
                            print("You successfully defended the attack from the boss, taking no damage")
                            reflected_damage = (monster_damage / 5) * (boss_defense_modifier * defense_modifier / 4)
                            print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                            monster_health -= reflected_damage
                            print()
                            monster_damage = 0
                        elif monster_damage > attack_blocked:
                            monster_damage -= attack_blocked
                            print("Your shield holds up. You take " + str(monster_damage) + " damage from the boss")
                            print()
                        player_health -= monster_damage
                        earth_special_charge_stall += 1
                    elif shadow_boss_active == 1:
                        if shadow_charge_attack < 2:
                            shadow_charge_attack += 1
                            print("The boss charges up its attack")
                            print()
                        elif shadow_charge_attack >= 2:
                            monster_damage = random.randint(1000, 2500)
                            print("The boss unleashes his attack, dealing " + str(monster_damage) + " damage")
                            if monster_damage <= attack_blocked:
                                print("You successfully defended the attack from the boss, taking no damage")
                                reflected_damage = monster_damage / 5
                                print("You also reflected " + str(reflected_damage) + " points of the damage back to the boss")
                                monster_health -= reflected_damage
                                shadow_charge_attack = 0
                                print()
                                monster_damage = 0
                            elif monster_damage > attack_blocked:
                                monster_damage -= attack_blocked
                                print("Your shield holds up. You take " + str(monster_damage) + " damage from the boss")
                                print()
                                player_health -= monster_damage
                                shadow_charge_attack = 0
                                shadow_special_charge_stall += 1
    # the playes bag and how they choose potions
        if choice == "3" or choice == "Item" or choice == "item":
            print("________________________________________________________")
            print("                    Player's Bag")
            print()
            print("1. Health Potion                            Amount: " + str(health_potion))
            print("2. Attack Potion                            Amount: "  + str(attack_potion))
            print("3. Defense Potion                           Amount: " + str(defense_potion))
            print()
            print("What do you want to grab from your bag?")
            potion_choice = input()
    # potion choice, if you pick something thats not listed, it will send you back to the menu.
            while True:
                if shadow_boss_active == 1:
                    print("You are not allowed to drink potions")
                    print()
                    break
                elif potion_choice == "1" or potion_choice == "Health Potion" or potion_choice == "Health potion" or potion_choice == "health potion" or potion_choice == "Health" or potion_choice == "health":
                    if health_potion <= 0:
                        print("You dont have any health potions")
                        print("________________________________________________________")
                        break
                    player_health += 250
                    print("You drank a health potion, healing yourself for 250 health")
                    print("________________________________________________________")
                    health_potion -= 1
                    if player_health > max_player_health:
                        player_health = max_player_health
                    break
                if potion_choice == "2" or potion_choice == "Attack Potion" or potion_choice == "Attack potion" or potion_choice == "attack potion" or potion_choice == "Attack" or potion_choice == "attack":
                    if attack_potion <= 0:
                        print("You dont have any attack potions")
                        print("________________________________________________________")
                        break
                    attack_modifier += 0.20
                    attack_potion -= 1
                    print("You drank the attack potion")
                    print("You will now do 0.20x more damage")
                    print("________________________________________________________")
                    if variable != 4:
                        if variable == 1:
                            monster_damage = (random.randint(100, 350) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage
                            print()
                            print("the monster sees you drinking a potion, and attacks, dealing " + str(monster_damage) + " damage")
                            print()
                            break
                        elif variable == 2:
                            monster_damage = (random.randint(300, 500) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage
                            print()
                            print("the monster sees you drinking a potion, and attacks, dealing " + str(monster_damage) + " damage")
                            print()
                            break
                        elif variable == 3:
                            monster_damage = (random.randint(100, 500) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage
                            print()
                            print("the monster sees you drinking a potion, and attacks, dealing " + str(monster_damage) + " damage")
                            print()
                            break
                        elif variable == 5:
                            if phoenix_special_charge_stall == 5:
                                if phoenix_special_charge == 3:
                                    phoenix_special_attack = random.randint(1, 4)
                                    phoenix_special_damage = random.randint(2500, 5000)
                                    if phoenix_special_attack == 1:
                                        print("The Boss unleashes its special attack Wall of Fire dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    elif phoenix_special_attack == 2:
                                        print("The Boss unleashes its special attack Fire Beam dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    elif phoenix_special_attack == 3:
                                        print("The Boss unleashes its special attack Fire Storm dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    elif phoenix_special_attack == 4:
                                        print("The Boss unleashes its special attack Volcano dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    print()
                                else:    
                                    print("The Boss charges its special attack...")
                                    print()
                                    phoenix_special_charge += 1
                            elif tree_special_charge_stall == 5:
                                if tree_special_charge == 3:
                                    tree_special_attack = random.randint(1, 4)
                                    tree_special_damage = random.randint(2500, 5000)
                                    if tree_special_attack == 1:
                                        print("The Boss unleashes its special attack Poison Bomb dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    elif tree_special_attack == 2:
                                        print("The Boss unleashes its special attack Root Stab dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    elif tree_special_attack == 3:
                                        print("The Boss unleashes its special attack Amber Trap dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    elif tree_special_attack == 4:
                                        print("The Boss unleashes its special attack Razor Leaf Barrage dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    print()
                                else:
                                    print("The Boss charges its special attack...")
                                    print()
                                    tree_special_charge += 1
                            elif siren_special_charge_stall == 5:
                                if siren_special_charge == 3:
                                    siren_special_attack = random.randint(1, 4)
                                    siren_special_damage = random.randint(2500, 5000)
                                    if siren_special_attack == 1:
                                        print("The Boss unleashes its special attack Tsunami dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    elif siren_special_attack == 2:
                                        print("The Boss unleashes its special attack Water Beam dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    elif siren_special_attack == 3:
                                        print("The Boss unleashes its special attack Song of Death dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    elif siren_special_attack == 4:
                                        print("The Boss unleashes its special attack Hurricane dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    print()
                                else:
                                    print("The Boss charges its special attack...")
                                    print()
                                    siren_special_charge += 1
                            elif earth_special_charge_stall == 5:
                                if earth_special_charge == 3:
                                    earth_special_attack = random.randint(1, 4)
                                    earth_special_damage = random.randint(2500, 5000)
                                    if earth_special_attack == 1:
                                        print("The Boss unleashes its special attack Shockwave dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    elif earth_special_attack == 2:
                                        print("The Boss unleashes its special attack Rock Beam dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    elif earth_special_attack == 3:
                                        print("The Boss unleashes its special attack Spike Storm dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    elif earth_special_attack == 4:
                                        print("The Boss unleashes its special attack Earthquake dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    print()
                                else:
                                    print("The Boss charges its special attack...")
                                    print()
                                    siren_special_charge += 1
                            elif shadow_special_charge_stall == 5:
                                if shadow_special_charge == 5:
                                    shadow_special_attack = random.randint(1, 4)
                                    shadow_special_damage = random.randint(5000, 10000)
                                    if shadow_special_attack == 1:
                                        print("The Boss unleashes its special attack Beam of Destruction dealing " + str(shadow_special_damage) + " damage")
                                        player_health -= shadow_special_damage
                                        shadow_special_charge = 0
                                        shadow_special_charge_stall = 0
                                    elif shadow_special_attack == 2:
                                        print("The Boss unleashes its special attack Black Hole dealing " + str(shadow_special_damage) + " damage")
                                        player_health -= shadow_special_damage
                                        shadow_special_charge = 0
                                        shadow_special_charge_stall = 0
                                    elif shadow_special_attack == 3:
                                        print("The Boss unleashes its special attack Blade of Destruction dealing " + str(shadow_special_damage) + " damage")
                                        player_health -= shadow_special_damage
                                        shadow_special_charge = 0
                                        shadow_special_charge_stall = 0
                                    elif shadow_special_attack == 4:
                                        print("The Boss unleashes its special attack Destruction Bomb dealing " + str(shadow_special_damage) + " damage")
                                        player_health -= shadow_special_damage
                                        shadow_special_charge = 0
                                        shadow_special_charge_stall = 0
                                    print()
                                else:    
                                    print("The Boss charges its special attack...")
                                    print()
                                    shadow_special_charge += 1
                            else: 
                                if phoenix_active == 1:
                                    boss_damage = random.randint(500, 1000)
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print()
                                    print("the boss sees you drinking a potion and attacks, dealing " + str(boss_damage) + " damage")
                                    print()
                                    phoenix_special_charge_stall += 1
                                    player_health -= boss_damage
                                    break
                                elif living_tree_active == 1:
                                    boss_damage = random.randint(1000, 1500)
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print()
                                    print("the boss sees you drinking a potion and attacks, dealing " + str(boss_damage) + " damage")
                                    print()
                                    tree_special_charge_stall += 1
                                    player_health -= boss_damage
                                    break
                                elif siren_active == 1:
                                    boss_damage = random.randint(750, 1250)
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print()
                                    print("the boss sees you drinking a potion and attacks, dealing " + str(boss_damage) + " damage")
                                    print()
                                    siren_special_charge_stall += 1
                                    player_health -= boss_damage
                                    break
                                elif earth_elemental_active == 1:
                                    boss_damage = random.randint(1333, 1333)
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print()
                                    print("the boss sees you drinking a potion and attacks, dealing " + str(boss_damage) + " damage")
                                    print()
                                    earth_special_charge_stall += 1
                                    player_health -= boss_damage
                                    break
                    elif variable == 4:
                        if rock_monster_charge < 1:  
                            rock_monster_charge += 1
                            print()
                            print("The rock monster charges up its attack")
                            print()
                            break
                        elif rock_monster_charge >= 1:
                            monster_damage = (random.randint(333, 333) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage 
                            print()
                            print("the monster unleashes his attack, dealing " + str(monster_damage) + " damage")
                            rock_monster_charge -= rock_monster_charge
                            print()
                            break
                    break
                if potion_choice == "3" or potion_choice == "Defense Potion" or potion_choice == "Defense potion" or potion_choice == "defense poiton" or potion_choice == "Defense" or potion_choice == "defense":
                    if defense_potion <= 0:
                        print("You dont have any defense potions")
                        print("________________________________________________________")
                        break
                    defense_modifier += 0.20
                    defense_potion -= 1
                    print("You drank the defense potion")
                    print("Your defense was increased by 0.20x")
                    print("________________________________________________________")
                    if variable != 4:
                        if variable == 1:
                            monster_damage = (random.randint(100, 350) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage
                            print()
                            print("the monster sees you drinking a potion, and attacks, dealing " + str(monster_damage) + " damage")
                            print()
                            break
                        elif variable == 2:
                            monster_damage = (random.randint(300, 500) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage
                            print()
                            print("the monster sees you drinking a potion, and attacks, dealing " + str(monster_damage) + " damage")
                            print()
                            break
                        elif variable == 3:
                            monster_damage = (random.randint(100, 500) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage
                            print()
                            print("the monster sees you drinking a potion, and attacks, dealing " + str(monster_damage) + " damage")
                            print()
                            break
                        elif variable == 5:
                            if phoenix_special_charge_stall == 5:
                                if phoenix_special_charge == 3:
                                    phoenix_special_attack = random.randint(1, 4)
                                    phoenix_special_damage = random.randint(2500, 5000)
                                    if phoenix_special_attack == 1:
                                        print("The Boss unleashes its special attack Wall of Fire dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    elif phoenix_special_attack == 2:
                                        print("The Boss unleashes its special attack Fire Beam dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    elif phoenix_special_attack == 3:
                                        print("The Boss unleashes its special attack Fire Storm dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    elif phoenix_special_attack == 4:
                                        print("The Boss unleashes its special attack Volcano dealing " + str(phoenix_special_damage) + " damage")
                                        player_health -= phoenix_special_damage
                                        phoenix_special_charge = 0
                                        phoenix_special_charge_stall = 0
                                    print()
                                else:    
                                    print("The Boss charges its special attack...")
                                    print()
                                    phoenix_special_charge += 1
                            elif tree_special_charge_stall == 5:
                                if tree_special_charge == 3:
                                    tree_special_attack = random.randint(1, 4)
                                    tree_special_damage = random.randint(2500, 5000)
                                    if tree_special_attack == 1:
                                        print("The Boss unleashes its special attack Poison Bomb dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    elif tree_special_attack == 2:
                                        print("The Boss unleashes its special attack Root Stab dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    elif tree_special_attack == 3:
                                        print("The Boss unleashes its special attack Amber Trap dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    elif tree_special_attack == 4:
                                        print("The Boss unleashes its special attack Razor Leaf Barrage dealing " + str(tree_special_damage) + " damage")
                                        player_health -= tree_special_damage
                                        tree_special_charge = 0
                                        tree_special_charge_stall = 0
                                    print()
                                else:
                                    print("The Boss charges its special attack...")
                                    print()
                                    tree_special_charge += 1
                            elif siren_special_charge_stall == 5:
                                if siren_special_charge == 3:
                                    siren_special_attack = random.randint(1, 4)
                                    siren_special_damage = random.randint(2500, 5000)
                                    if siren_special_attack == 1:
                                        print("The Boss unleashes its special attack Tsunami dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    elif siren_special_attack == 2:
                                        print("The Boss unleashes its special attack Water Beam dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    elif siren_special_attack == 3:
                                        print("The Boss unleashes its special attack Song of Death dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    elif siren_special_attack == 4:
                                        print("The Boss unleashes its special attack Hurricane dealing " + str(siren_special_damage) + " damage")
                                        player_health -= siren_special_damage
                                        siren_special_charge = 0
                                        siren_special_charge_stall = 0
                                    print()
                                else:
                                    print("The Boss charges its special attack...")
                                    print()
                                    siren_special_charge += 1
                            elif earth_special_charge_stall == 5:
                                if earth_special_charge == 3:
                                    earth_special_attack = random.randint(1, 4)
                                    earth_special_damage = random.randint(2500, 5000)
                                    if earth_special_attack == 1:
                                        print("The Boss unleashes its special attack Shockwave dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    elif earth_special_attack == 2:
                                        print("The Boss unleashes its special attack Rock Beam dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    elif earth_special_attack == 3:
                                        print("The Boss unleashes its special attack Spike Storm dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    elif earth_special_attack == 4:
                                        print("The Boss unleashes its special attack Earthquake dealing " + str(earth_special_damage) + " damage")
                                        player_health -= earth_special_damage
                                        earth_special_charge = 0
                                        earth_special_charge_stall = 0
                                    print()
                                else:
                                    print("The Boss charges its special attack...")
                                    print()
                                    siren_special_charge += 1
                            else:
                                if phoenix_active == 1:
                                    boss_damage = random.randint(500, 1000)
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print()
                                    print("the boss sees you drinking a potion and attacks, dealing " + str(boss_damage) + " damage")
                                    print()
                                    phoenix_special_charge_stall += 1
                                    player_health -= boss_damage
                                    break
                                elif living_tree_active == 1:
                                    boss_damage = random.randint(1000, 1500)
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print()
                                    print("the boss sees you drinking a potion and attacks, dealing " + str(boss_damage) + " damage")
                                    print()
                                    tree_special_charge_stall += 1
                                    player_health -= boss_damage
                                    break
                                elif siren_active == 1:
                                    boss_damage = random.randint(750, 1250)
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print()
                                    print("the boss sees you drinking a potion and attacks, dealing " + str(boss_damage) + " damage")
                                    print()
                                    siren_special_charge_stall += 1
                                    player_health -= boss_damage
                                    break
                                elif earth_elemental_active == 1:
                                    boss_damage = random.randint(1333, 1333)
                                    boss_modifiers = defense_modifier / boss_defense_negation
                                    if boss_modifiers < 1:
                                        boss_modifiers = 1
                                    boss_damage /= boss_modifiers
                                    print()
                                    print("the boss sees you drinking a potion and attacks, dealing " + str(boss_damage) + " damage")
                                    print()
                                    earth_special_charge_stall += 1
                                    player_health -= boss_damage
                                    break
                    elif variable == 4:
                        if rock_monster_charge < 1:  
                            rock_monster_charge += 1
                            print()
                            print("The rock monster charges up its attack")
                            print()
                            break
                        elif rock_monster_charge >= 1:
                            monster_damage = (random.randint(333, 333) / defense_modifier) * monster_ramp_up
                            player_health -= monster_damage 
                            print()
                            print("the monster unleashes his attack, dealing " + str(monster_damage) + " damage")
                            rock_monster_charge -= rock_monster_charge
                            print()
                            break
                    break
                else:
                    print("thats not an item in your bag")
                    print()
                    break
        if choice == "4" or choice == "Special" or choice == "special" or choice == "Spec" or choice == "spec":
            if special_attack >= 3:
                special_picker = random.randint(1, 4)
                if special_picker == 1:
                    special_attack_fire = random.randint(1000, 2500) * attack_modifier
                    print("You've charged up enough power and have used your fire special, Wall of Fire. You have dealt " + str(special_attack_fire) + " damage to the momnster")
                    monster_health -= special_attack_fire
                    print()
                    special_attack -= special_attack
                elif special_picker == 2:
                    special_attack_grass = random.randint(1000, 2500) * attack_modifier
                    print("You've charged up enough power and have used your grass special, Poison Bomb. You have dealt " + str(special_attack_grass) + " damage to the monster")
                    monster_health -= special_attack_grass
                    print()
                    special_attack -= special_attack
                elif special_picker == 3:
                    special_attack_water = random.randint(1000, 2500) * attack_modifier
                    print("You've charged up enough power and have used your water special, Tsunami. You have dealt " + str(special_attack_water) + " damage to the monster")
                    monster_health -= special_attack_water
                    print()
                    special_attack -= special_attack
                elif special_picker == 4:
                    special_attack_earth = random.randint(2333, 2333) * attack_modifier
                    print("You've charged up enough power and have used you earth special, Earthquake. You have dealt " + str(special_attack_earth) + " damage to the monster")
                    monster_health -= special_attack_earth
                    print()
                    special_attack -= special_attack
    if boss_battle == 1:
        print("_________________________________________________________")
        print()
        print("               |The boss has " + str(int(monster_health)) + " health|")
        print("                  |You have " + str(int(player_health)) + " health|")
        print()
        if monster_health == player_health == 0:
            print("          Well... thats one way to tie a fight")
            print("_________________________________________________________")
            break
        elif monster_health == 0:
            print("           You defeated the boss. Goodjob")
            print("_________________________________________________________")
        elif player_health == 0:
            print(" Oh no. looks like the boss got you before you got it")
            print("_________________________________________________________")
            break
    if boss_battle != 1:
        print("_________________________________________________________")
        print()
        print("               |The monster has " + str(int(monster_health)) + " health|")
        print("                  |You have " + str(int(player_health)) + " health|")
        print()
        if monster_health == player_health == 0:
            print("          Well... thats one way to tie a fight")
            print("_________________________________________________________")
            break
        elif monster_health == 0:
            print("           You defeated the monster. Goodjob")
            print("_________________________________________________________")
        elif player_health == 0:
            print(" Oh no. looks like the monster got you before you got it")
            print("_________________________________________________________")
            break
    print()
    print("Your max health has been increased by 2500")
    max_player_health += 2500
    player_health_gained = random.randint(500, 2500) * health_ramp_up
    health_ramp_up2 += 1
    if health_ramp_up2 == 3:
        health_ramp_up += 0.2
        health_ramp_up2 = 0
    if boss_battle == 1:
        player_health_gained += 10000
    print("You have gained " + str(player_health_gained) + " health")
    player_health += player_health_gained
    if boss_battle == 1:
        health_potions_gained = random.randint(10, 30)
        attack_potions_gained = random.randint(10, 30)
        defense_potions_gained = random.randint(10, 30)
    else:
        health_potions_gained = random.randint(1, 5)
        attack_potions_gained = random.randint(1, 5)
        defense_potions_gained = random.randint(1, 5)
    special_attack = 0
    print("You have gained " + str(health_potions_gained) + " health potions")
    print("You have gained " + str(attack_potions_gained) + " attack potions")
    print("You have gained " + str(defense_potions_gained) + " defense potions")
    health_potion += health_potions_gained
    attack_potion += attack_potions_gained
    defense_potion += defense_potions_gained
    rock_monster_charge = 0
    print("Your level has increased")
    player_level += 1
    print("Monsters are now harder")
    monster_ramp_up += 0.15
    monster_health_up += 0.15
    boss_battle = 0
    boss_attack_negation = 1
    boss_defense_negation = 1
    shadow_boss_active = 0
    phoenix_active = 0
    living_tree_active = 0
    siren_active = 0
    earth_elemental_active = 0
    phoenix_special_charge_stall = 0
    phoenix_special_charge = 0
    tree_special_charge_stall = 0
    tree_special_charge = 0
    siren_special_charge_stall = 0
    siren_special_charge = 0
    earth_special_charge_stall = 0 
    earth_special_charge = 0
    shadow_special_charge_stall = 0
    shadow_special_charge = 0
    shadow_charge_attack = 0
    print()
    print("wanna fight again? yes/no")
    print()
    play_again = input()
    print()
    if play_again == "no":
        break
    elif play_again == "No":
        break
    elif play_again == "nO":
        break
    elif play_again == "NO":
        break
    elif play_again == "n":
        break
    elif play_again == "N":
        break
    else:
        pass
    
