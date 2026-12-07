# Lab 03 Exercise 1: Pixel Brightness Checker
def count_bright_spots (pixel_values):
    count = 0
    for i in range(1, len(pixel_values) -1):
        if pixel_values[i] > pixel_values[i - 1] and pixel_values[i] > pixel_values[i +1]:
            count += 1
    return count
pixel_values = [100, 120, 200, 150, 180, 160, 140]
print(count_bright_spots(pixel_values))
        




    




        