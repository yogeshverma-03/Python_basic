import time
import sys

def print_lyrics():
    lyrics = [
        "Hathon ko sambhale mere haathon mein",
        "kaise hathon ko sambhale mere haathon mein",
        "jab tak neend na aaye, inn lakeero mein",
        "Baatein ho.....",
        "Haaye"
    ]

    delays = [1.0, 0.1,1.12,1.9,0.8]

    print("Arz kya hai?........\n")
    time.sleep(1.4)
    
    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write()
            sys.stdout.flush()
            time.sleep(0.1)
            print()
            if i < len(delays):
                time.sleep(delays[i])
            else:
                time.sleep(0.8)
  
print_lyrics()