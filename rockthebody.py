import sys
import time

def printLyrics():
    lines =[
        ("Roses are red",0.06),
        ("Violets are blue",0.05),
        ("My heart is dead",0.09),
        ("I gave it all for you",0.08),
        ("Roses are red(Check)",0.09),
        ("Violets are blue(Check)",0.08),
        ("My heart is dead(Check)",0.09),
        ("Im such a fool(Check)",0.08),
        ("Why did i fall for you?",0.08),
        ("I give it all for you",0.08),


    ]
    delays_after_line =[0.5] * len(lines)

    for i,(line,char_delay) in enumerate(lines):
        for char in line:
            print(char,end="",flush=True)
            time.sleep(char_delay)
        print()
        time.sleep(delays_after_line[i])

if __name__ == "__main__":
    printLyrics()
