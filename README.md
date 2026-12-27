# A colorful computational experiment

Apparently, the world is losing color. But you wouldn't know it walking around my neighborhood in Somerville, MA, where every other house is colorfully painted. 

As an experiment, I've queried hundreds of images of Somerville houses from Google Streetview, isolated the houses from their background using two computer vision models, and extracted colors using k-means clustering. 

## Identifying houses in images
I use [DINO](https://ai.meta.com/research/dinov3/), an object detection model, to draw bounding boxes around houses (**left column**), and [SAM](https://docs.ultralytics.com/models/sam), an instance segmentation model, which uses the bounding boxes to separate house pixels other elements like trees and lampposts (**right**).

<img src="cv-illustration.png" alt="illustrations of bounding boxes and instance segmentation" width="500">

## K-means clustering in LAB spact
The K-means algorithm identifies groups of pixels with similar values. I downweight the important of each pixel's lightness channel so that the sorting emphasizes color (to avoid separatating pixels that are altered by shadows). I also filter out pixels with a low chroma, that is, gray pixels.

Here are a few examples of the extracted colors:

<img src="palette-examples.png" alt="house color palette examples" width="500">

And here are the hues of colorful houses on the A-C streets in Somerville: 

<img src="histogram.png" alt="histogram of house colors" width="500">




