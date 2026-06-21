import random
 
subjects = [
    "Shahrukh Khan",
    "Salman Khan",
    "Virat kohli",
    "Nirmala Sitharaman",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from Delhi"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at Red Fort",
    "in Mumbai Local Train",
    " a plate of samosa",
    "inside a parliment",
    "at ganga ghat",
    "during IPL match",
    "at India Gate"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)
    
    headline = f"BREAKING NEWS : {subject} {action} {place_or_thing}"
    print ("\n" + headline)
     
    user_input = input("\n Do you want another headline? (Yes/No)").strip().lower()

    if user_input == "no":
        break
    
print ("\n Thanks for using the fake generator. Have a fun day")
