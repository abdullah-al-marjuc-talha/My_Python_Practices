import time
import sys

def slow_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def heart():
    print("""
       **     **
    ******* *******
 *********************
***********************
 *********************
   ***************** 
     *************
        *******
          ***
           *
    """)

def proposal():
    slow_print("Hey Mifta! 💖\n")
    time.sleep(1)
    slow_print("It's me, Talha... 😎\n")
    time.sleep(1)
    slow_print("I have a very important question for you...\n")
    time.sleep(2)
    slow_print("But first, let me show you something special!\n")
    time.sleep(1)
    heart()
    time.sleep(1)
    slow_print("Roses are red,")
    slow_print("Violets are blue,")
    slow_print("Python is sweet,")
    slow_print("But not as sweet as you! 😘\n")
    time.sleep(2)
    slow_print("So, Mifta...\n")
    time.sleep(1)
    slow_print("Will you make my code compile forever?\n")
    slow_print("Will you be the 'print' to my 'Hello World'? 🌍\n")
    time.sleep(2)
    slow_print("In other words...\n")
    time.sleep(1)
    slow_print("Will you marry me? 💍\n")
    time.sleep(2)
    slow_print("Press 'y' for YES or 'n' for NO (but please, only 'y' is allowed! 😁): ", 0.03)
    answer = input().strip().lower()
    if answer == 'y':
        slow_print("Yay! You made me the happiest coder alive! 💑🎉")
    else:
        slow_print("Oops! Invalid input. Let's try again... 😅")
        proposal()

if __name__ == "__main__":
    proposal()