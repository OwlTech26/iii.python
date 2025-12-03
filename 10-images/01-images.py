from PIL import Image

folder_path_rel = "10-images/"

mac = Image.open(folder_path_rel+"example.jpg")
print(type(mac))
# esmith.show()
print(mac.filename, mac.size, mac.format_description)

pencils = Image.open(folder_path_rel+"pencils.jpg")
print(pencils.size)
# Bottom pencils
x = 0
y = 1100
w = pencils.size[0] / 3
h = pencils.size[1]
pencils = pencils.crop((x,y,w,h))
#pencils.show()

print(mac.size)
center_x = mac.size[0] / 2
x = center_x - 200
w = center_x + 200
y = 800
h = mac.size[1]
computer = mac.crop((x,y,w,h))
#computer.show()
mac.paste(im=computer,box=(0,0))
mac.paste(im=computer,box=(computer.size[0],0))
mac.paste(im=computer,box=(2*computer.size[0],0))
#mac.show()
mac = mac.resize((400,250))
mac = mac.rotate(90)
#mac.show()

### Color Transparency ###
# RGBA - Red, Green, Blue, Alpha
red = Image.open(folder_path_rel+"red_color.jpg")
blue = Image.open(folder_path_rel+"blue_color.png")
if blue.mode != 'RGBA':
    blue = blue.convert('RGBA')
blue.putalpha(128)
if red.mode != 'RGBA':
    red = red.convert('RGBA')
red.putalpha(128)
blue.paste(im=red,box=(0,0),mask=red)
blue.save(folder_path_rel+"purple.png")
purple = Image.open(folder_path_rel+"purple.png")
purple.show()
