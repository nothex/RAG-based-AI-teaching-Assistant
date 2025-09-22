import os
import subprocess
counter=1
files = os.listdir('videos')
for file in files:
    tutorial_number = file.split(".webm")[0].split(" #")[1]
    file_name = file.split(" - ")[1].split(" ｜ ")[0]
    
    subprocess.run(["ffmpeg","-i",f"videos/{file}",f"audios/{tutorial_number}_{file_name}.mp3"])
    print(f"file{counter} done!")
    counter+=1