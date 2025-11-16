# Sans la correction faite en classe :

from PIL import Image
import numpy



def read_image(path): # question 1
    image = Image.open("wall-e.jpeg")
    return image



def display_image(image):
    image.show()



def convert_image_to_array(image):
    return numpy.array(image)



def get_even_array_from_array(image_array):
    return image_array - image_array % 2



def raster_scan(image_array):
    for index_row, row in enumerate(image_array):
        for index_col, pixel in enumerate(row):
            print(f"row {index_row}, col {index_col} : {pixel}")
            print("_"*20)



def convert_text_in_binary(text, binary): # question 3.1
    binary_text = ''.join(format(char_byte, '08b')

    for char_byte in bytearray(text, 'utf-8'))
    
    print("binaire :", binary_text)
    


def encode_in_image(text, even_image_array):
    
    flat_array = even_image_array.flatten()
    
    if len(binary_text) > len(flat_array):
        raise ValueError("message too long.")
    
    for pixel_index, bit in enumerate(binary_text):
        if bit == '1':
            flat_array[pixel_index] += 1

    encoded_array = flat_array.reshape(even_image_array.shape)
    return encoded_array




if __name__ == "__main__":
    image = read_image("wall-e.jpeg")
    display_image(image)
    image_array = convert_image_to_array(image)
    even_image_array = get_even_array_from_array(image_array)
    # raster_scan(even_image_array)
    # get_pixel_image(image, 294, 14)
    convert_text_in_binary("EVE", None)