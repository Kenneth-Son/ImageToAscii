from PIL import Image
import numpy as np
import os

def shmap(num:str):
  alphabet = "   ,^^^,\"\"\",,,,,:::,;;;,III,lll,!!!,iii,~~~,+++,___,---,???,]]],[[[,}}},{{{,111,))),(((,|||,\\\\\\,///,ttt,fff,jjj,rrr,xxx,nnn,uuu,vvv,ccc,zzz,XXX,YYY,UUU,JJJ,CCC,LLL,QQQ,000,OOO,ZZZ,mmm,www,qqq,ppp,ddd,bbb,kkk,hhh,aaa,ooo,***,###,MMM,WWW,&&&,888,%%%,BBB,@@@,$$$,```,^^^,\"\"\",,,,,:::,;;;,III,lll,!!!,iii,~~~,+++,___,---,???,]]],[[[,}}},{{{,111,))),(((,|||,\\\\\\,///,ttt,fff,jjj,rrr,xxx,nnn,uuu,vvv,ccc,zzz,XXX,YYY,UUU,JJJ,CCC,LLL,QQQ,000,OOO,ZZZ,mmm,www,qqq,ppp,ddd,bbb,kkk,hhh,aaa,ooo,***,###,MMM,WWW,&&&,888,%%%,BBB,@@@,$$$,```,^^^,\"\"\",,,,,:::,;;;,III,lll,!!!,iii,~~~,+++,___,---,???,]]],[[[,}}},{{{,111,))),(((,|||,\\\\\\,///,ttt,fff,jjj,rrr,xxx,nnn,uuu,vvv,ccc,zzz,XXX,YYY,UUU,JJJ,CCC,LLL,QQQ,000,OOO,ZZZ,mmm,www,qqq,ppp,ddd,bbb,kkk,hhh,aaa,ooo,***,###,MMM,WWW,&&&,888,%%%,BBB,@@@,$$$,```,^^^,\"\"\",,,,,:::,;;;,III,lll,!!!,iii,~~~,+++,___,---,???,]]],[[[,}}},{{{,111,))),(((,|||,\\\\\\,///,ttt,fff,jjj,rrr,xxx,nnn,uuu,vvv,ccc,zzz,XXX,YYY,UUU,JJJ,CCC,LLL,QQQ,000,OOO,ZZZ,mmm,www,qqq,ppp,ddd,bbb,kkk,hhh,aaa,ooo,***,###,MMM,WWW,&&&"
  letters = alphabet.split(',')

  for x in range(len(letters)):
    letterNum = str(x)
    if num == letterNum:
      return letters[x]

myImage = Image.open("paccyman.png");

myImage = myImage.convert("L");
myImage.thumbnail((150,150))
print(myImage.size)

f = open("image.txt", "w")


myImage.show();

im = np.array(myImage)
with open("image.txt", "+a") as f:
  for i in im:
    b = "".join(str(x) for x in i)
    for x in b:
        f.write(shmap(x))
    f.write("\n")




  











# for i in im:
#   for e in i:
#     if e == im[0][10]:
#       print(e)
#       break
#   break

# W, H = myImage.size

# # for i in im:
# #   with open("image.txt","a") as f:
# #     f.write(f"{i}")
# #     f.write("\n")
# h = ""
# b =""

# for i in im:
#   for e in i:
#     h += chr(e)

# def chunks(s, n):
#     """Produce `n`-character chunks from `s`."""
#     for start in range(0, len(s), n):
#         s[start:start+n]


# for chunk in chunks(h,W):
#    b += chunk



# print(b)

# for i in im:
#   for e in i:
#     x = chr(e)
#     with open("image.txt", "a", encoding="utf-8") as f:
#       f.write(f"{x}")
#   with open("image.txt","a") as f:
#     f.write("\n")

# print(im[0])

# print(im[0][10])

# with open("image.txt") as f:
#   print(f.read())

# input()

# os.remove("image.txt")





