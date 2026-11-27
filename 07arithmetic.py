# print(20+10)
# print(20-10)
# print(20/10)
# print(20*10)

current_ties = 15
new_ties = 3
total_ties = current_ties + new_ties
print(total_ties)

total_cost = 5*new_ties
print(total_cost)

remaining_ties = total_ties-10
print(remaining_ties)

ties_per_friend = remaining_ties/3
print(f"remaining ties: {remaining_ties}")
print(f"ties per friends: {int(ties_per_friend)}")


#challenge
print("="*40)
print("challenge")
print("="*40)

number_of_songs = 200
print(f"Total number of songs: {number_of_songs}")
deleted_num_of_songs = 47
remaining_songs = number_of_songs - deleted_num_of_songs
print(f"after deleting {deleted_num_of_songs} songs from the library, {remaining_songs} songs are left")

print()

movie_ticket_cost = 12
print(f"cost of one movie: ${movie_ticket_cost}")
print(f"total cost of movies for us (3 friends): {movie_ticket_cost*3}")

print()

number_of_stickers = 48
print(f"total number of stickers: {number_of_stickers}")
print(f"stickers to be given to each of my friends: {int(number_of_stickers/6)}")