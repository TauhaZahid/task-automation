import os
import shutil
#Source location goes here
Source=r""
#Destinaion location goes here
Destination=r""
files=os.listdir(Source)
for i in files:
    if i.endswith(".jpg"):
        shutil.move(os.path.join(Source,i),
                    Destination)