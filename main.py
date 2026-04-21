# # 23 Modullar
# from  avto_info_mod import avto_info,info_print,PI,car
# avto1 = avto_info("GM", "Malibu", "Qora", "avtomat", 2020,40000)
# #
# # info_print(avto1)
# #
# # print(PI)
# # print(car)
#
# import math
#
# x=400
# print(math.sqrt(x))
# print(pow(5,5))
# from math import pi
# print(pi)
# import random as r # random modulini r deb chaqirayapmiz
#
# son = r.randint(0,100) # 0 va 100 oralig'ida tasodifiy son
# print(son)
# ismlar = ['olim','anvar','hasan','husan']
# ism = r.choice(ismlar) # ismlar dan tasodifiy ism tanlaymiz
# print(ism)
# print(r.choice(ism))

import random as r # random modulini r deb chaqirayapmiz
while True:
    son = r.randint(0,5) # 0 va 100 oralig'ida tasodifiy son
    print(son)
    f_son=int(input("Son kiriting: "))
    if f_son == son:
        print("Tabriklaymiz tog'ri topdingiz")
        break
    else:
        print("Xato yana urinip koring!")

