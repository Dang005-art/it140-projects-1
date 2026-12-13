"""Project Two starter for the student's text-based adventure game."""

Dania Garcia


def show_instructions():
    """Display the game objective and available commands."""
    print("Abanadones Hospital Text Adventure game")
    print("Collect all 6 items to win the game, or be cursed by the Surgeon's wrath.")
    print("move commands: go South, go North, go East, go West")
    print("Add to Inventory: get 'item name'\n")
    


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print("---------------------------")
    print(f"You are in the {current_room}")
    Print(f"Inventory : {inventory}")
    if "item" in rooms[current_room]:
        print(f"You see a {rooms[current_room]['item']}")
    print("---------------------------")
    


def main():
    """Run the main gameplay loop."""
   # Room and item dictionary matching St. Jude's Abandoned Hospital map
   rooms = {
       "Lobby"; {
           "West: Record's room",
           "North": "Operating Theater"
       },
       "Record's Room": {
           "East": "Lobby",
           "North": "Pharmacy",
           "item": "Master keycard"
       },
       "Pharmacy: {
        "South": "Record's Room",
         "North": "Chapel",
         "item": "Salt vial"
       },
       "Chapel": {
           "South": "Pharmacy",
           "East": "Nurse's Station",
           "item": "Crucifix"
       },
       "Nurse's Station": {
           "West": "Chapel",
           "East": "X-Ray Lab",
           "item": "Flashlight"
       },
       "X-Ray Lab": {
           "West": "Nurse's Station",
           "South": "Morgue",
           "item": "UV Lantern"
       },
        "Morgue": {
           "North": "X-Ray Lab",
           "West": "Operating Theater",
           "item": "Iron Crowbar"
        },
         "Operating Theather": {
             "South": "Lobby",
             "East": "Morgue",
             "item": "The Head Surgeon's Wraith"
         }
}

current_room = "Lobby"
inventory = []
total_items = 6

show_intructions()

while True
    show_status(current_room, inventory, rooms)

    # Check win/loss condition upon entering the Villain's room
    if current_room == "Operatin Theater":
        if len(inventory) == total_items:
            print("Congratulations! You collected all 6 items and defeated The Head Surgeon's Wraith! You win!")
        else:
            print("GAME OVER! The Head Surgeon's Wraith caught you before you collected all 6 items!")
        print("Thanks for playing the game. Hope you enyojed it.")
        break

     # Prompt player for their next move
     move = input("Enter your move:\n").strip()
     command = move.split()

     if len(command) >= 2 and command[0].lower() == "go":
         direction = command[1].capitalize()
         if direction in rooms[current_room]:
             current_room = rooms[current_room][direction]
         else:
             print("You can't go that ways!")

    elif  len(command) >= 2 and command[0].lower() == "get":
        item_name = " ".join(command[1:])
        if "item" in rooms[current_room] and rooms[current_room]["item"].lower() == item_name.lower():
            inventory.append(rooms[current_room]["item"])
            print(f"{rooms[current_room]['item']} retrieved!'}
            del rooms[current_room]["item"]
        else:
            print(f"Can't get {item_name}!")

     else: print("Invalid input!")
            

if __name__ == "__main__":
    main()
