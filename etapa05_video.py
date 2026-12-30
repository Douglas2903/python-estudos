# Exercício 1
# def player_1_wins(player_1_score, player_2_score):
#     return player_1_score > player_2_score

# Exercício 2
# def compare_heights(edward_height, alphonse_height, winry_height, mustang_height):
#     is_mustang_edward_same = mustang_height == edward_height
#     is_alphonse_edward_same = alphonse_height == edward_height
#     is_winry_alphonse_same = winry_height == alphonse_height

#     return is_mustang_edward_same, is_alphonse_edward_same,is_winry_alphonse_same

# Exercício 3
# def can_withstand_blow(hero_armor, enemy_damage):
#     return hero_armor >= enemy_damage

# Exercício 3
# def print_status(player_health):
#     if player_health == 0:
#         print('dead')
#     print('status check complete')

# Exercício 4
# def check_swords_for_army(number_of_swords, number_of_soldiers):
#     if number_of_swords == number_of_soldiers:
#         return 'correct amount'
#     return 'incorrect amount'

# Exercício 5
# def player_status(health):
#     if health <= 0:
#         status = 'dead'
#     elif health <= 5:
#         status = 'injured'
#     else:
#         status = 'health'

#     return status

# Exercício 6
# def check_high_score(current_player_name, high_scoring_player_name):
#     if current_player_name == high_scoring_player_name:
#         return "You are the highest scoring player!"
#     else:
#         return "You are not the highest scoring player!"

# Exercício 7
# def check_high_score(player_name, high_scoring_player_name, low_scoring_player_name):
#     if player_name == high_scoring_player_name:
#         return 'high'
#     elif player_name == low_scoring_player_name:
#         return 'low'
#     else:
#         return 'neither'

# Exercício 8
# def does_attack_hit(attack_roll, armor_class):
#     condition_1 = attack_roll != 1
#     condition_2 = attack_roll >= armor_class
#     condition_3 = attack_roll == 20

#     result = (condition_1 and condition_2) or condition_3
#     return result

# Exercício 9
# def should_serve_customer(customer_age, on_break, time):
#     condition_1 = customer_age >= 21
#     condition_3 = 5 <= time <= 10

#     return condition_1 and not on_break and condition_3