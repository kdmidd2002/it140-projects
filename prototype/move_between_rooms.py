"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Start Room": {"south": "Laboratory", east: "Airlock 1"},
    "Airlock 1": {"south": "Galley", "east": "Control Room"},
    "Laboratory": {"east": "Galley", north: "Start Room"},
    "Galley": {"east", "west", "north"}
    "Control Room": {"west", "south"}
    "Common/Rec Room": {"west", "north", "south"}
    "Storage Room": {"north", "south"}
    "Villain Room": {"north", "south"}
}


# TODO: Set the player's starting room for the simplified prototype.

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
#   2. Prompt for a movement command or "exit".
#   3. Branch for a valid move, exit, or invalid input.
#   4. Update the room only after a valid movement command.
#   5. Continue until the required exit condition is reached.

# TODO: Run and debug all milestone cases in prototype/README.md.
