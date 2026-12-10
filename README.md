**Project name:** Guess the State\!

**Program structure \- planning the functions:**
- Background
	- set\_background() \- this is the first function to be called inside main and it displays the map and the clickable circles and the start button. 
		- show\_instructions() \- displays a short text on screen explaining how the game works.

*Game loop \- one turn: \- the game ends after 27 turns.*
- choose\_state() \- uses the random.choice() to choose a random state from the list.
- display\_state() \- displays the chosen state on the screen.
- check\_click() \- checks if the user’s click is inside the circle of the right state. compares the coordinates of the click with the coordinates of the circle.
- fill\_circle() \- depending on which try the user got the answer right, the circle of the states gets filled (green, yellow, orange or red).
- update\_score() \- updates the score based on which try the player got the answer right.  
- show\_results() \- displays the percentage of points on screen after all the turns.

**User experience:**   
The program will start with the map on the background and a start button that the user can click to start the game. Once the program starts, the name of one of the 27 States will be displayed on the screen and the user will get three chances to get it right. A variable tracking the score will be created and will start as 0 out of 81\. For each of the 27 States, if the user gets it right on the first try, 3 points will be added. If they get it right on the second try, 2 points, and on the third try, 1 point.  
If the user gets it right or uses the 3 three tries and is wrong, the program will move on to the next state, the score will be updated (if needed) and the number of tries will reset.  
The ending condition is:

- The user has gone through all of the states, whether they got it right or used all of their tries.

After the game ends, the score is displayed in the form of percentage.
 
**Data:**
- State Coordinates - Dictionary with the names of the states aand their coordinates. Will be used to draw the clickable circles, and check the click.
- List of States: Created using the keys of the states coordinates, will be used to choose the random state for the user to guess. 
- Score: will be created as a variable and updated every time the user guesses right. At the end, the points will be converted into a percentage value and displayed on the screen.  
