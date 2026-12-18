def shmap(num:str):
  alphabet = 'A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z'
  letters = alphabet.split(',')

  for x in range(len(letters)):
    letterNum = str(x)
    if num == letterNum:
      return letters[x]


number = ["1","2","3","4","5","1", "1",]
letters = []
for i in number:
  letters.append(shmap(i))


print(letters)

def assignCharViaBrightness(brightness:int):
  brightnessScale = "`^\",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
  brightnessScaleList = list(brightnessScale)
  num = 0

  if brightness <= 4:
    num = 0
    return brightnessScaleList[num]
  if brightness >= 255:
    num = 64
    return brightnessScaleList[num]

  for i in range(1,65):
    num +=1
    if ((brightness - (i * 4)) <= 4):
      return brightnessScaleList[num]

print(assignCharViaBrightness(254))

    



assignCharViaBrightness(2)
#for every 10 pixels we assign it to the matching char
#so every char is worth 10 pixels
#I need to find a way to assign a char every 10 pixels