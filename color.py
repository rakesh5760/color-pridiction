import cv2
import numpy as np
import webcolors

# Function to get closest color name
def get_color_name(requested_color):
    try:
        return webcolors.rgb_to_name(requested_color)
    except ValueError:
        min_distance = float("inf")
        closest_name = None

        for name in webcolors.names(spec='css3'):
            r_c, g_c, b_c = webcolors.name_to_rgb(name)
            distance = (
                (r_c - requested_color[0]) ** 2 +
                (g_c - requested_color[1]) ** 2 +
                (b_c - requested_color[2]) ** 2
            )

            if distance < min_distance:
                min_distance = distance
                closest_name = name

        return closest_name

#cs0122
# Mouse callback function
def click_event(event, x, y, flags, param):
    global image_display

    if event == cv2.EVENT_LBUTTONDOWN:
        b, g, r = image[y, x]
        rgb = (int(r), int(g), int(b))
        hex_color = '#%02x%02x%02x' % rgb
        color_name = get_color_name(rgb)

        print(f"\nClicked at ({x}, {y})")
        print(f"RGB: {rgb}")
        print(f"HEX: {hex_color}")
        print(f"Closest Color Name: {color_name}")

        # Reset image display each click
        image_display = image.copy()

        text = f"{color_name} {hex_color}"

        # Shadow text
        cv2.putText(image_display, text, (x, y),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 0, 0), 4)

        # Main text
        cv2.putText(image_display, text, (x, y),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (255, 255, 255), 2)

        cv2.imshow("Image", image_display)


# Load image
image_path = "image.png"
image = cv2.imread(image_path)

if image is None:
    print("Error: Could not load image.")
    exit()

image_display = image.copy()

cv2.imshow("Image", image_display)
cv2.setMouseCallback("Image", click_event)

print("Click anywhere on the image to detect color.")
cv2.waitKey(0)
cv2.destroyAllWindows()