from PIL import Image
import numpy as np
import os

def assignCharViaBrightness(brightness:int):
  #"$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\\\|)(1}{[]?-_+~i!lI;:,"\"^`"
  brightnessScale = " `^\",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
  brightnessScaleList = list(brightnessScale)
  num = 0

  if brightness <= 4:
    num = 0
    return str(brightnessScaleList[num])
  if brightness >= 254:
    num = 64
    return str(brightnessScaleList[num])

  for i in range(1,66):
    num +=1
    if ((brightness - (i * 3.68)) <= 3.68):
      return str(brightnessScaleList[num])



asciiImage = Image.open("GettyImages-1268487061.jpg")
asciiImage.save("GettyImages-1268487061.jpg", quality = 1)
asciiImage.thumbnail((400,400))
asciiImage.show()

acciiImageHeight = asciiImage.height
asciiImageWidth = asciiImage.width

asciiImageArray = np.array(asciiImage)



f = open("image.txt","w")

p = True      
brightnessImage = []

for i in range(0,len(asciiImageArray)):
  pixel = []
  for x in asciiImageArray[i]:
    r = x[0]
    b = x[1]
    g = x[2]
    brightness = (r + b + g)/3
    pixel.append(int(brightness))
  brightnessImage.append(pixel)

with open("image.txt","+a") as f:
  for i in range(0,len(brightnessImage)):
    for x in brightnessImage[i]:
      f.write(assignCharViaBrightness(x))
    f.write("\n")







# g = True
# for x in asciiImageArray[0]:
#   if (g):
#     print(x[0])
#     print(x[1])
#     print(x[2])
#     r = x[0]
#     b = x[1]
#     g = x[2]
#     print(x)
#     brightness =  (r + b + g)/3
#     print(int(brightness))
#     g = False

 