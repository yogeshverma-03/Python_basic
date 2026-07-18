#import random module
import random

#create subject
subjects = [
    "Shahrukh Khan",
    "Virat kohli",
    "Nirmala Sitaraman",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw Driver",
    "Prasant Chaubey",
]

actions = [
    "launches",
    "eat",
    "celebrates",
    "dancing with",
    "declares war on",
    "orders",
    "cancels",
    "eat chicken",
]

place_or_things = [
    "at Red Fort.",
    "a mumbai local train.",
    "inside parliament.",
    "during IPL Match.",
    "in Banaras.",
    "in India gate.",
    "a plate of samosa.",
    "at home.",
]

#start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(place_or_things)
    
    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing}"  # f is stand for forwarded string, ke wajah se sbko ek jagah pr le aayenge

    print("\n"+ headline)  #+ is stand for concatination

    user_input = input("\nDo you want another headline? (yes/no) ").strip().lower()  #strip jo hai extra spaces remove krta hai..

    if user_input == "yes":
        continue
    elif user_input == "no":
        break
    else:
        print("\nInvalid input. Please enter 'yes' or 'no'")
        user_input = input("\nDo you want another headline? (yes/no) ").strip().lower()
        continue

print("\nThanks for using the Fake News Headline Generator, Have a fun day")
   
   
   
   
   
