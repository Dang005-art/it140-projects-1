"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# Set the player's starting room for the simplified prototype.
current_room = 'Great Hall'

# Create the gameplay loop required by the milestone.
while current_room != 'exit':
    # 1. Display the current room.
    print(f'You are in the {current_room}')

    # 2. Prompt for a movement command or "exit".
    command = input('Enter your move: ').strip()

     # 3. Branch for a valid move, exit, or invalid input.
     if command.lower() == 'exit':
         current_room = 'exit'
         print('Thanks for playing the game. Hope you enjoyed it.')
     elif command.capitalize() in rooms[current_room]:
         # 4. Update the room only after a valid movement command.
         current_room = rooms[current_room][command.capitalize()]
     else:
         print("you can't go that way!")


