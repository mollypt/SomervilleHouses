** A colorful computational experiment **

Apparently, the world is losing color. But you wouldn't know it walking around my neighborhood in Somerville, MA, where every other house is colorfully painted. 

As an experiment, I've queried hundreds of images of Somerville houses from Google Streetview, isolated the houses from their background using two computer vision models (DINO + SAM), and extracted colors using k-means clustering on the house pixels. 

DINO, an object detection model draws bounding boxes (left column), and SAM, an instance segmentation model, uses the bounding boxes to separate house pixels other elements like trees and lampposts (right).

<img src="cv-illustration.png" alt="illustrations of bounding boxes and instance segmentation" width="400">


Here are a few examples of the extracted colors:

<img src="palette-examples.png" alt="house color palette examples" width="400">

And here are the hues of colorful houses on the A-C streets in Somerville: 


<img src="histogram.png" alt="histogram of house colors" width="400">




