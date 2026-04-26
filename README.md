

# Karel Midpoint Finder 

This repository contains a Python solution for the classic "Find the Midpoint" problem in Karel the Robot. 

## The Problem
Karel starts at the bottom-left corner `(1,1)` facing East. The goal is to place a single beeper in the exact center of the bottom row. Karel does not know the size of the world beforehand, and we cannot use variables to count steps. 

## The Solution: The "Ping-Pong" Algorithm
Because Karel cannot count, this solution uses a spatial reasoning approach:
1. **Fill the Row:** Karel drops a continuous line of beepers across the entire bottom row.
2. **Shrink the Line:** Karel bounces back and forth between the ends of the beeper line, picking up the outermost beepers one by one.
3. **Find the Center:** As the line shrinks, it eventually disappears exactly at the center point. Karel drops a single beeper there and faces East.

## Code Structure
- `main()`: Orchestrates the overall logic.
- `fill_row()`: Handles the initial beeper placement.
- `empty_edges()` & `find_midpoint()`: Executes the ping-pong shrinking logic.
- `face_east()`: Ensures a consistent exit state for the robot.

## Note on Efficiency
This uses an $O(N^2)$ time complexity approach. While a robot walking back and forth is inefficient at a massive scale, it is the mathematically sound way to solve the problem within standard Karel constraints (no integer variables, no internal memory of grid size).
