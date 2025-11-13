from PIL import Image

# question 1
def open_image(path):
    image = Image.open("wall-e.jpeg")
    image.show()
    return image

image = open_image("wall-e.jpeg")



def get_pixel_image(image, x, y): # question 2
    x, y = 100, 150
    pixel = image.getpixel((x, y))
    print(f"Valeur du pixel en ({x}, {y}) : {pixel}")

get_pixel_image(image, 100, 150)



def convert_text_in_binary(text, binary): # question 3.1
    text = "EVE"
    binary_text = ''.join(format(char_byte, '08b') for char_byte in bytearray(text, 'utf-8'))
    print("binaire :", binary_text)
    
convert_text_in_binary("EVE", None)