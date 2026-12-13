# Full Name: [Enter your first and last name]


def show_instructions():
    """Display the game objective and available commands."""
    print("\nSPACE STATION SURVIVAL")
    print("Collect all six repair items, then reach Storage and launch the shuttle.")
    print("Avoid the Villain Room and keep an eye on your oxygen.")

    print("\nCommands:")
    print("  go <direction>  - Move, such as 'go north'")
    print("  get <item>      - Pick up the item in your current room")
    print("  launch          - Launch the shuttle from Storage")
    print("  quit            - Quit the game")


def show_status(current_room, inventory, rooms, oxygen):
    """Display the player's current game status."""
    print("\n" + "=" * 40)
    print(f"Current room: {current_room}")
    print(f"Oxygen remaining: {oxygen} turns")
    print(f"Inventory: {inventory if inventory else 'Empty'}")

    item = rooms[current_room]["item"]
    if item and item not in inventory:
        print(f"You see a {item}.")

    directions = ", ".join(rooms[current_room]["exits"])
    if directions:
        print(f"Available directions: {directions}")


def main():
    """Run the main gameplay loop."""
    # Each room has an item (or None) and its available exits.
    rooms = {
        "Start Room": {
            "item": None,
            "exits": {
                "north": "Airlock 1"
            },
        },
        "Airlock 1": {
            "item": "Space Suit",
            "exits": {
                "south": "Start Room",
                "east": "Control Room",
                "west": "Galley",
            },
        },
        "Control Room": {
            "item": "Mother Board",
            "exits": {
                "west": "Airlock 1",
                "north": "Laboratory",
                "east": "Villain Room",
            },
        },
        "Laboratory": {
            "item": "Large Fuse",
            "exits": {
                "south": "Control Room",
                "west": "Galley",
            },
        },
        "Galley": {
            "item": "Battery Pack",
            "exits": {
                "east": "Airlock 1",
                "north": "Laboratory",
                "south": "Common/Rec. Room",
            },
        },
        "Common/Rec. Room": {
            "item": "Charging Cord",
            "exits": {
                "north": "Villain Room",
                "south": "Storage",
                "west": "Galley",
            },
        },
        "Storage": {
            "item": "Key to Shuttle",
            "exits": {
                "north": "Common/Rec. Room"
            },
        },
        "Villain Room": {
            "item": None,
            "exits": {
                "west": "Control Room",
                "south": "Common/Rec. Room",
            },
        },
    }

    required_items = {
        "Space Suit",
        "Mother Board",
        "Large Fuse",
        "Battery Pack",
        "Charging Cord",
        "Key to Shuttle",
    }

    current_room = "Start Room"
    inventory = []
    oxygen = 30

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms, oxygen)
        command = input("\nWhat would you like to do? ").strip().lower()

        if command == "quit":
            print("You quit the game.")
            break

        elif command == "launch":
            if current_room != "Storage":
                print("You must be in Storage to launch the shuttle.")
            elif required_items.issubset(inventory):
                print("\nYou launch the shuttle and escape the station. You win!")
                break
            else:
                missing_items = sorted(required_items - set(inventory))
                print("The shuttle is not ready. You still need:")
                for item in missing_items:
                    print(f"  - {item}")

        elif command.startswith("go "):
            direction = command[3:].strip()
            exits = rooms[current_room]["exits"]

            if direction in exits:
                current_room = exits[direction]
                print(f"You move {direction} into the {current_room}.")

                if current_room == "Villain Room":
                    print("\nThe unknown creature catches you. Game over!")
                    break
            else:
                print("You can't go that way.")

        elif command.startswith("get "):
            requested_item = command[4:].strip()
            room_item = rooms[current_room]["item"]

            if room_item and requested_item == room_item.lower():
                inventory.append(room_item)
                rooms[current_room]["item"] = None
                print(f"You picked up the {room_item}.")
            elif room_item is None:
                print("There is no item to get in this room.")
            else:
                print("That item is not here. Check the item shown in the room.")

        else:
            print(
                "Invalid command. Try 'go north', 'get Space Suit', "
                "'launch', or 'quit'."
            )

        oxygen -= 1

        if oxygen <= 0:
            print("\nYou run out of oxygen before escaping. Game over!")
            break


if __name__ == "__main__":
    main()

