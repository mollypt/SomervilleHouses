import numpy as np
import cv2
import pandas as pd

WIDTH = 600
HEIGHT = 600
NUM_SWATCHES = 6
CANVAS_SIZE = (HEIGHT, WIDTH, 3)

if __name__ == "__main__":

    df = pd.read_csv("sam/sam_palette.csv")
    df = df.sort_values("address")

    num_addresses = df["address"].nunique()
    print('num addreses: ', num_addresses)
    canvas = np.full(CANVAS_SIZE, 255, dtype=np.uint8)

    swatch_w = WIDTH // NUM_SWATCHES
    swatch_h = HEIGHT // num_addresses

    curr_addr = None
    row_idx = -1

    for row in df.itertuples(index=False):
        label = row.address
        print("label", row[0])
        r, g, b = int(row.b), int(row.g), int(row.r)

        # NEW ROW
        if label != curr_addr:
            curr_addr = label
            row_idx += 1
            left_offset = 0

            y = row_idx * swatch_h

            # --- LABEL BACKGROUND (THIS IS THE KEY FIX) ---
            text = str(label.split("/")[-1])

            (tw, th), _ = cv2.getTextSize(
                text,
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                2
            )

            cv2.rectangle(
                canvas,
                (5, y + 5),
                (5 + tw + 6, y + th + 10),
                (255, 255, 255),
                -1
            )

            cv2.putText(
                canvas,
                text,
                (5, y + th + 8),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 0),
                2,
                cv2.LINE_AA
            )

        # swatch position
        top_left = (left_offset, row_idx * swatch_h)
        bottom_right = (
            left_offset + swatch_w,
            row_idx * swatch_h + swatch_h
        )

        cv2.rectangle(canvas, top_left, bottom_right, (b, g, r), -1)

        left_offset += swatch_w

    cv2.imwrite("my_image.png", canvas)
    print("Saved my_image.png")