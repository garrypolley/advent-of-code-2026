# Day 3

I get to start early, what a deal.

This reads like a matrix exhaustion.

Like I can greedily go from the first hashmark to the next and then hop down that many indexes in my first row array until I get done.

Honestly, seems maybe too easy of a solution, we'll see.

Interesting, I kept doing off by one on my matrix. The real fix for me was remembering to add the start_row and the distance for the row grab of matrix. :facepalm:

## Part 2

Woof, so I need to do a line measure for length and distance, which will get me the location first.  Which means an update to the current flow to not just only assume the row, and a square that way.

Could kind of still assume, and create all max distances to each location... and just scatter shot the checks... :evil:.

:thinking: Maybe instead go through every point in the matrix, gross, from our start, like I have. And then do a line length to each `#`. Need a function to get coordinates for this.