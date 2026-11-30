movies = ["doomsday", "king", "maatrubhoomi"]
#each values inside list has indexed, which means each element inside list has been placed at some position starting from 0
#for example, "doomsday" is positioned at index 0, similary, "king" at index 1 and "maatrubhoomi" at index 2
print(movies[0], movies[1], movies[2])
#we can think of this as, each elements has been assigned to the dynamic variable name like, "doomsday" is assigned to movies[0], "king" is assigned to movies[1] and "maatrubhoomi" is assigned to movies[2], although it is just for understanding

#we can actually acess the elements inside the movies like this as well
print(movies[-1]) #-1 gives the last most element, similary -2 will give the second last element and so on

# print(movies[10]) #IndexError: list index out of range

#challenge
print("="*40)
print("Challenge")
print("="*40)

tickets = ["Ada", "Grace", "Linus", "Margaret", "Alan"] #challenge is to take out, now_helping, next_in_line and just_added
now_playing = tickets[0]
next_in_line = tickets[1]
just_added = tickets[-1]

print("now playing:", now_playing, "\nnext_in_line:", next_in_line, "\njust added:", just_added)