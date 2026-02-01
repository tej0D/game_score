#game_score.py

#Input Collection
player_name = input("Enter the player name: ")

#Numeric Input Processing
games_played = int(input("Enter the no.of games played: "))

#Score Data Entry
total_score = int(input("Enter the total score: "))

#computation
avg_score = total_score/games_played

#output
print(f"Player: {player_name}")
print(f"Games Played: {games_played}")
print(f"Total Score: {total_score}")
print(f"Average Score: {avg_score}")