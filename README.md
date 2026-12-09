**Project name:** Guess the State\!  
**Program structure \- planning the functions:**

- set\_background() \- this is the first function to be called inside main and it displays the map and the clickable circles and the start button. Currently, it only displays the map and the circles.

	*Game loop \- one turn: \- the game ends after 26 turns.*
  
- choose\_state() \-
- display\_state() \- this function will choose the state at random and display the name (and maybe the flag if I have time) of the state that the player has to guess  
- check\_click() \- checks if the user’s click is inside the circle of the right state. compares the coordinates of the click with the coordinates of the circle.  
- update\_score() \- updates the score based on which try the player got the answer right.  

**User experience:**   
The program will start with the map on the background and a start button that the user can click to start the game. Once the program starts, the name of one of the 26 States will be displayed on the screen and the user will get three chances to get it right. A variable tracking the score will be created and will start as 0 out of 78\. For each of the 26 States, if the user gets it right on the first try, 3 points will be added. If they get it right on the second try, 2 points, and on the third try, 1 point.  
If the user gets it right or uses the 3 three tries and is wrong, the program will move on to the next State, the score will be updated (if needed) and the number of tries will reset.  
The ending condition is:

- The user has gone through all of the States, whether they got it right or used all of their tries.

	After the game ends, the score will be displayed in the form of percentage.
 
**Data:**
- State Coordinates - Dictionary with the names of the states aand their coordinates. Will be used to draw the clickable circles, and check the click.
- List of States: Created using the keys of the Stats Coordinates, will be used to choose the random state for the user to guess. 
- Score: will be created as a variable and updated every time the user guesses right. At the end, the points will be converted into a percentage value and displayed on the screen.  
