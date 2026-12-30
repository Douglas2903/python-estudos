# Chapter 5

# Exercício 1
# def total_xp(level, xp_to_add):
#     base_xp = level * 100
#     total = base_xp + xp_to_add
#     return total

# Exercício 2
# def take_magic_damage(health, resist, amp, spell_power):
#     total_dmg = spell_power * amp
#     actual_dmg_dealt = total_dmg - resist
#     new_health = health - actual_dmg_dealt
#     return new_health

# Exercício 3
# def unlock_achievment(before_xp, ach_xp, ach_name):
#     after_xp = before_xp + ach_xp

#     alert = f"Achievement Unlocked: {ach_name}"
#     return after_xp, alert

# Exercício 4
# def create_stats_message(strength, wisdom, dexterity):
#     total = strength + wisdom + dexterity
#     msg = f"You have {strength} strength, {wisdom} wisdom, and {dexterity} dexterity for a total of {total} stats."
#     return msg

# Chapter 6

# Exercício 1
# def calculate_damage(sword, arrow, spear, dagger, fire):
#     total_damage = sword + arrow + spear + dagger + fire
#     avarage_damage = total_damage / 5
#     return total_damage, avarage_damage

# Exercício 2
# def under_player_score(current_score, increment):
#     current_score = current_score + increment
#     return current_score

# Exercício 3
# def get_hurt(current_health, damage):
#     current_health -= damage
#     return current_health

# Exercício 4
# can_create_guild = 0b1000
# can_review_guild = 0b0100
# can_delete_guild = 0b0010
# can_edit_guild = 0b0001

# def get_create_bits(user_permissions):
#     return user_permissions & can_create_guild

# def get_review_bits(user_permissions):
#     return user_permissions & can_review_guild

# def get_delete_bits(user_permissions):
#     return user_permissions & can_delete_guild

# def get_edit_bits(user_permissions):
#     return user_permissions & can_edit_guild

# Exercício 5
# def calculate_guild_perms(glorfindel, galadriel, elendil, elrond):
#     party_permissions = glorfindel | galadriel | elendil | elrond
#     return party_permissions