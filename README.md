# A colorful computational experiment

Apparently, the world is [losing color](https://www.theculturist.io/p/why-is-the-world-losing-color). But you wouldn't know it walking around my neighborhood in Somerville, MA, where it seems like every other house is colorfully painted. 

I wondered, could we measure Somerville's colorfulness? Here's my attempt:

### 1. Downloading house images
I scraped residential addresses from [Somerville.gov](https://www.somervillema.gov/) and used these addresses to query the Google Maps API for street-level images. 

### 2. Identifying houses in images
Street-level images, of course, contain scenery around the houses, so color extraction doesn't work. To identify the pixels specifically composing a house, I use a computer vision pipeline:

1. [DINO](https://ai.meta.com/research/dinov3/), an object detection model, draws bounding boxes around houses (**left column**).
2. Then, [SAM](https://docs.ultralytics.com/models/sam), an instance segmentation model, uses the bounding boxes to distinguish house pixels from other objects like trees and lamp posts (**right**).

<img src="cv-illustration.png" alt="illustrations of bounding boxes and instance segmentation" width="500">

### 3. K-means clustering in LAB space
To extract the dominant colors across a house's pixels, I use K-means clustering, an algorithm that identifies groups of pixels with similar color values. I downweight the importance of each pixel's lightness channel so that the algorithm's distance calculation emphasizes color, not subtle differences in lighting. I also filter out pixels with a low chroma (gray pixels).

Here are a few examples of the extracted colors:

<img src="palette-examples.png" alt="house color palette examples" width="700">

### Counting colors 

And here are the hues of colorful houses on the A-C streets in Somerville: 

<img src="histogram.png" alt="histogram of house colors" width="500">

I plan to share more soon!




