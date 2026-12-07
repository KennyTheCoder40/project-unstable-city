# UNSTABLE CITY

## Demo
Demo Video: https://youtu.be/-9LYKJBl1f4

## GitHub Repository
GitHub Repo: https://github.com/KennyTheCoder40/project-unstable-city

## Description
  Unstable City is an interactive artwork that allows the user to explore a pixelated city. The user controls the background position with the arrow keys, and the character is animated based on whether he is idle or walking. The background has two visuals: one portrays the city in a normal state, while the other shows the city in danger. The user swaps between these images using the shift keys. I intended for this program to show how fragile our world is and warn against taking our lives for granted.
  
  Aside from the main project.py file, the files contained within the src folder are png images. There are two background images and six character images. The backgrounds are meant to show visual contrast between a normal and ruined city. The character images are frames used in three player animations: walking left, walking right, and idle. These images are meant to keep the player moving and lively as opposed to remaining completely static.

  Because I wanted the background to move with the character, I knew I needed to design long background images for the player to explore. Changing their Vector position is a simple way to give my character the illusion of movement. This also meant I needed to ensure my display window was smaller in width than the city. The window serves as a "movable camera" and only shows one specific part of the background at a time. These design considerations contributed heavily to my program's implementation.

  With this project, I see two areas of potential improvement. Firstly, I believe the ruined city image could be altered to provide stronger imagery. For instance, I could add holes to the side of some buildings or debris on the road to push the destruction narrative further. Secondly, I recognized my display window was smaller than 1920x1080 pixels. Although I maintained this size in my demo video, I could have increased the display window's size so it could take up more space in my demonstration. Of course, this will also require me to expand my background images to neatly fit in the window. Even with these imperfections, however, I am incredibly pleased with how my program turned out.
