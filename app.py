import gradio as gr
import numpy as np
import sorting


def pixel_sort(image, algorithm, low, high, width):
    if image is None:
        return None, "Upload a picture pretty please"
    if low > high:
        return None, "Low value must be lesser than high value"

    # make image smaller so sorting isn't too slow
    # skip pixels by slicing, like a[::2] for lists
    step = 1
    while image.shape[1] // step > width:
        step += 1
    image = image[::step, ::step]

    # image -> 2D list of pixels, pixels[row][column] = [red, green, blue]
    pixels = image.tolist()

    # sort rows
    sorting.count = 0
    for r in range(len(pixels)):
        pixels[r] = sorting.sort_row(pixels[r], low, high, algorithm)

    message = f"{algorithm} made {sorting.count} comparisons"
    return np.array(pixels, dtype=np.uint8), message


with gr.Blocks() as demo:

    gr.Markdown("# Pixel Sorter")
    gr.Markdown("Upload an image and sort its pixels (in each row) by their brightness. Pixels between low & high will be sorted.")

    with gr.Row():
        image = gr.Image(label="Upload Image")
        result = gr.Image(label="Sorted Image")

    with gr.Row():
        algorithm = gr.Dropdown(["insertion sort (slow)", "merge sort", "quick sort"], value="merge sort", label="Pick a Sorting Algorithm")
        width = gr.Slider(100, 1080, value=500, step=20, label="Max Image Width (higher resolutions take longer)")

    with gr.Row():
        low = gr.Slider(0, 255, value=60, step=1, label="Low Brightness")
        high = gr.Slider(0, 255, value=200, step=1, label="High Brightness")

    sort = gr.Button("Sort Pixels")
    comparisons = gr.Textbox(label="Number of Comparisons")

    sort.click(fn=pixel_sort,
               inputs=[image, algorithm, low, high, width],
               outputs=[result, comparisons])

demo.launch()
