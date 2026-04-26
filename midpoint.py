"""
File: midpoint.py
-----------------
This program directs Karel to find the exact midpoint of any sized world.
It uses the classic "ping-pong" (or shrinking line) algorithm:
1. Fill the bottom row with beepers.
2. Iteratively remove the outermost beepers.
3. Place a final beeper at the exact center.
"""

def main():
    """
    Executes the sequence to find the midpoint of the world.
    Leaves Karel standing on the midpoint beeper, facing East.
    """
    fill_row()
    empty_edges()
    find_midpoint()
    face_east()  # Ensures a predictable exit state


def fill_row():
    """
    Fills the entire bottom row with beepers from left to right.
    Pre-condition: Karel is at (1,1) facing East.
    Post-condition: The row is filled, Karel is at the far East wall, facing West.
    """
    while front_is_clear():
        put_beeper()
        move()
        
    # Place the final beeper against the wall
    put_beeper()
    turn_around()


def empty_edges():
    """
    Clears the outermost beepers by bouncing back and forth across the row 
    until Karel encounters a gap (signaling the end of the line).
    """
    while beepers_present():
        pick_beeper()
        move()
        
        # Move to the opposite end of the board
        while front_is_clear():
            move()
            
        turn_around()
        
    # Step forward onto the remaining line of beepers to begin the search
    move()


def find_midpoint():
    """
    Narrows down the remaining line of beepers by removing the outermost ones.
    Once all beepers are picked up, Karel drops a single beeper at the calculated midpoint.
    """
    while beepers_present():
        pick_beeper()
        move()
        
        # Walk to the end of the current beeper line
        while beepers_present():
            move()
            
        # Turn around and step back onto the beepers to shrink the line
        turn_around()
        move()
        
    # Place the final beeper exactly in the middle
    turn_around()
    put_beeper()


def turn_around():
    """
    Turns Karel 180 degrees to face the opposite direction.
    """
    for i in range(2):
        turn_left()


def face_east():
    """
    Ensures Karel always ends the program facing East.
    """
    while not facing_east():
        turn_left()


# Standard Python convention to execute the main function
if __name__ == "__main__":
    main()
