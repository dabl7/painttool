from PIL import Image
import pyautogui
from pyautogui import click
import time

#-------------------------------------------------------------
# EDITABLE PARAMETERS:

img=Image.open("/image/path.png").convert("RGB") #put your image path here      (.jpg and .png works and probably even more)
grid_w=96 #grid width in game (image will get resized to this size)
grid_h=96 #grid height in game must be this size as well

pyautogui.PAUSE=0.02 #increase delay to make it slower (if it's not painting correctly)


#(PICK THESE VALUES YOURSELF with getpos.py, and enter them)
red=[2009,904] #start of the red bar (the one from 0 to 255 under "more" in paint tool, basically the position where you click and sets it to 0 or very close to 0)
green=[2009,986] #same thing but for green bar
blue=[2009,1069] #same but for blue bar

width=217 #px (MEASURE YOURSELF, how wide the RGB bars are, from 0 to 255)
# 2560x1440 monitors = about 217px length
# 1920x1080 monitors = about 162px length


#-------------------------------------------------------------





                                                                                                                                                                                            
                                                                                                                                                                                            
                                                                                                                                                                                            
                                                                                                                                                                                                                 
                                                                                                                                                                                                                 
                                                                                                                                                                                                                 
                                                                                                                                                                                                                                           
                                                                                                                                                                                                                                           
                                                                                                                                                                                                                                           
                                                                                                                                                                                                                                           



print("Image loaded")
small = img.resize((grid_w, grid_h), Image.BICUBIC) #pixelate

colors = []
for y in range(grid_h):
    for x in range(grid_w):
        r, g, b = small.getpixel((x, y))
        colors.append((r, g, b))

print("Image pixelated")
print("Place cursor on  TOP LEFT CORNER  of grid in game (10 seconds)")
time.sleep(10)
start=pyautogui.position()
print(f"Start position: {start}")
print("Place cursor on  BOTTOM RIGHT CORNER  of grid (10 seconds)")
time.sleep(10)
end=pyautogui.position()
print(f"End position: {end}")
print("Paint area set up")
print("3")
time.sleep(1)
print("2")
time.sleep(1)
print("1")
time.sleep(1)
print("Starting painting")

mult=255/(width+1)
hor=abs(end[0]-start[0])
ver=abs(end[1]-start[1])
coff=start #coordinate system offset
box_w=hor/grid_w
box_h=ver/grid_h
layout=[]
for y in range(grid_h):
    for x in range(grid_w):
        tx=round(coff[0]+box_w/2+x*box_w) #offset + to the center of the box
        ty=round(coff[1]+box_h/2+y*box_h)
        layout.append((tx,ty))

print(f"Layout set with {grid_w}x{grid_h} parts")
print(f"Layout size: {hor} x {ver}px")
print(f"Expected image ratio {hor/ver:.2f}:1")
pixel_time=0.14
pixels=grid_w*grid_h
tim=pixels*pixel_time

t_start=time.time()
if len(layout)==len(colors):
    print("List lengths matching")
    print(f"Moving through {len(layout)} points")
    print(f"Estimated time: {tim} seconds")
    for c in range(len(layout)): #pixel amount of repetitions
        col=colors[c]

        vred=round(col[0]/mult)
        vgre=round(col[1]/mult)
        vblu=round(col[2]/mult)

        click(red[0]+vred,red[1])
        click(green[0]+vgre,green[1])
        click(blue[0]+vblu,blue[1])

        m=layout[c]
        click(m) #click better?
        click()
        click()

t_end=time.time()
print(f"Time taken: {abs(t_start-t_end):.2f} seconds")
