** A colorful computational experiment **

Apparently, the world is losing color. But you wouldn't know that walking around my neighborhood in Somerville, MA, where every other house is colorfully painted. 

As an experiment, I've scraped hundreds of images of Somerville houses from Google Streetview, isolated the houses from the background using two computer vision models (DINO + SAM), and extracted colors using k-means clustering on the house pixels. 

DINO, an object detection model draws bounding boxes (left column), and SAM, an instance segmentation model, uses the bounding boxes to separate house pixels other elements like trees and lampposts (right).
![computer vision models examples|200](cv-illustration.png)


Here are a few examples of the extracted colors:

![houses and their color palettes|200](palette-examples.png)

And here are the hues of colorful houses on the A-C streets in Somerville: 

[!house color histogram|200](histogram.png)




