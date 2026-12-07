lst =["M", "a", "n", "c", "a", "l", "a"]
str = "Mancala"
print(str, lst)
print(id(str), id(lst))
str+="!"
lst+=["!"]
print(str, lst)
print(id(str), id(lst))


def summarize_player(hobbies, player_name):
    hobbies =[hobby.capitalize() for hobby in hobbies]  # Capitalize each hobby
    hobbies.append("Cricket")
    hobbies+= ["Football"]
    print("Inside function - ID:", id(hobbies),id(player_name))
    player_name+=" Smith"
    print("After Change - ID:", id(hobbies),id(player_name))

# Calling the function
hobbies = ["Reading", "Cycling", "Painting"]
name = "  alice  "
print("Before function call - ID:", id(hobbies),id(name))
print("Before function call:")
print("Hobbies:", hobbies)
print("Name:", name)

message = summarize_player(hobbies, name)
print("After function call:")
print("Hobbies:", hobbies)  # Hobbies remain unchanged
print("Name:", name)  # Name remains unchanged

##Because of mutability, list methods usually change the original list and return None, 
# while string methods leave the original string untouched and return a new copy.

print(name)
name.upper()
print(name)  # Output: "  alice  " (original string remains unchanged)
name = name.upper()
print(name)  # Output: "  ALICE  " (new string is assigned to the variable)

hobbies.sort()
print(hobbies)  # Output: ['Cycling', 'Painting', 'Reading'] (original list is modified)


