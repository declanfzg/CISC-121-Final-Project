# Pixel Sorter

Demo video: https://youtu.be/GlwN_V00TbM?si=fSRHh-LkmZgFc3H0

## Description
My CISC 121 final project is a "pixel sorter". Throughout years of photo & video editing, I've come across an effect called 'pixel sorting' but never really knew how it worked. It's a glitch-like effect that seems to smear pixels across the screen based on their features (brightness, hue, saturation). This effect cannot be achieved natively through Adobe After Effects, Premiere Pro, or Photoshop, the 3 apps I use the most. So I thought I'd give it a shot and try to make the effect accessible myself.

To do so, this application lets you upload an image as its input. Then, it sorts the pixels in each row of the picture by the brightness of each pixel, leading to that glitchy smeared effect. To keep the original image's key features (or not) only the pixels that have brightness which is between the low brightness & high brightness (which are also up to the user, unless they use the default values), are sorted. You can choose insertion sort, merge sort, or quick sort to run this pixel sorting, and for whichever you choose you can see the number of comparisons that the algorithm made.

## Features
1. Upload a picture (stauffer.png is included to try)
2. Choose between the sorting algorithms included (insertion, merge, or quick sort)
3. Customize the lowest and highest brightness for the pixel sorting to be applied to
4. Customize the maximum width of the output image (bigger is sharper but slower)
5. Display the outputted image, a sorted picture, and the number of comparisons taken by the sorting algorithm.

## How to run
1. Install the libraries, `pip install -r requirements.txt`
2. Run the app file, `python app.py`
3. Open to use the app http://127.0.0.1:7860

Additionally, for running tests use `python tests.py`.

## Files
`app.py` which contains the Gradio interface (based on the Photo Studio example) and code to turn the image into a (2D) list.
`sorting.py` which contains the sorting algorithms.
`tests.py` which tests for the sorting functions.
*Comments are in the code with brief explanations of every aspect's purpose.

## Lessons Learned
Firstly, I learned that due to insertion sort's time complexity, O(n^2), insertion sort made many more comparisons than merge sort, so merge sort was much faster. For example, on the image uploaded (stauffer.png), insertion sort had 1,612,591 comparisons whereas merge sort had 180,540 comparisons.

Secondly, I saw firsthand how much of a difference the image resolution made, as big pictures were slow to sort in Python. This led me to the solution of shrinking images for efficiency. Shrinking is done by skipping pixels by slicing, using `image[::step,::step]`. The 'max width' slider lets the user choose whether they'd like to prioritize a sharp image or fast outcome, by letting them choose the output resolution.

I learned how a Gradio image is actually a numpy array, and how '.tolist()' can turn this numpy array into a 2D list which consists of pixels.

## Opportunities
For this specific program, a couple of standout opportunities are possible. The first would be to sort columns too, not just rows, which I think could be the most useful change. The only alternative for now would be if you rotated the image 90 degrees before uploading, then rotated back -90 degrees afterwards, which is tedious. The next would be to sort by colour as well, rather than just brightness, which would allow for many more possible alterations of images.

## Wins
I'd say the biggest win would be that all 3 of the sorting algorithms used actually worked on real pictures. This meant I could apply the knowledge from this course into the real world for something I personally thought to be unique & interesting.
