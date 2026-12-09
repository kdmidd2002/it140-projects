"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    


# TODO: S"""A small text adventure based on the supplied room flowchart."""

ROOMS = {
    "Start Room": {
        "exits": {"east": "Airlock 1", "south": "Laboratory"},
        "item": "an item from the Start Room",
    },
    "Airlock 1": {
        "exits": {
            "west": "Start Room",
            "east": "Control Room",
            "south": "Galley",
        },
        "item": "an item from the Airlock",
    },
    "Laboratory": {
        "exits": {"north": "Start Room", "east": "Galley"},
        "item": "an item from the Laboratory",
    },
    "Galley": {
        "exits": {
            "north": "Airlock 1",
            "west": "Laboratory",
            "east": "Common/Rec Room",
        },
        "item": "an item from the Galley",
    },
    "Control Room": {
        "exits": {"west": "Airlock 1", "south": "Villain Room"},
        "item": "an item from the Control Room",
    },
    "Common/Rec Room": {
        "exits": {
            "north": "Villain Room",
            "west": "Galley",
            "south": "Storage Room",
        },
        "item": "an item from the Common/Rec Room",
    },
    "Storage Room": {
        "exits": {"north": "Common/Rec Room", "south": "You Win"},
        "item": "an item from the Storage Room",
    },
    "Villain Room": {
        "exits": {},
        "item": "an item from the Villain Room",
    },
    "You Win": {
        "exits": {},
        "item": None,
    },
}

DIRECTION_ALIASES = {
    "n": "north",
    "s": "south",
    "e": "east",
    "w": "west",
}


def show_room(room_name):
    """Print the current room and its available exits."""
    room = ROOMS[room_name]
    print(f"\n== {room_name} ==")

    if room_name == "You Win":
        print("You launch the shuttle and win!")
        return

    if room_name == "Villain Room":
        print("You lose! The villain catches you. Game over.")
        return

    if room["item"]:
        print("There is an item here you can pick up.")

    if room["exits"]:
        exits = ", ".join(
            f"{direction} to {destination}"
            for direction, destination in room["exits"].items()
        )
        print(f"Exits: {exits}")


def play():
    room_name = "Start Room"
    collected_items = set()

    print("SPACECRAFT ESCAPE")
    print("Find your way through the ship and launch the shuttle.")
    print("Commands: look, get, go <direction>, inventory, quit")

    while True:
        show_room(room_name)

        if room_name in {"You Win", "Villain Room"}:
            break

        command = input("\n> ").strip().lower()

        if command in {"quit", "q", "exit"}:
            print("Game ended.")
            break

        if command in {"look", "l"}:
            continue

        if command in {"inventory", "i"}:
            if collected_items:
                print("You have: " + ", ".join(sorted(collected_items)))
            else:
                print("Your inventory is empty.")
            continue

        if command in {"get", "take", "pickup", "pick up"}:
            item = ROOMS[room_name]["item"]
            if not item:
                print("There is nothing to pick up here.")
            elif item in collected_items:
                print("You already picked up the item in this room.")
            else:
                collected_items.add(item)
                print(f"You picked up {item}.")
            continue

        parts = command.split(maxsplit=1)
        if len(parts) == 2 and parts[0] in {"go", "move"}:
            direction = DIRECTION_ALIASES.get(parts[1], parts[1])
        elif command in {"north", "south", "east", "west", "n", "s", "e", "w"}:
            direction = DIRECTION_ALIASES.get(command, command)
        elif command == "launch":
            direction = "south"
        else:
            print("I don't understand. Try a direction, get, look, inventory, or quit.")
            continue

        destination = ROOMS[room_name]["exits"].get(direction)
        if destination is None:
            print("You can't go that way.")
            continue

        if room_name == "Storage Room" and direction == "south":
            print("You launch the shuttle!")
        room_name = destination


if __name__ == "__main__":
    play()
