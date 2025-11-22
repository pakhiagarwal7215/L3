#https://lh7-rt.googleusercontent.com/docsz/AD_4nXc-9O-UT5BTa7x-_M8U1BwOxfBK4Wbwe9MDR29Ykku-RCwn1teIKv3g5jRdtI9Yv4ME3D-k49mx5gixWNwRQa5apEH87CySF-ZkdbyIq5_79ldTQ2rcyVTtGB5H_jKGHn2Lmh6xQw?key=t3-IEMSaXrNTIdgf6hBPzJ6a
import re, random

from colorama import Fore, init

# initialize colorama (autoreset ensures each print resets after use)

init(autoreset=True)

# destination and joke data

destinations = {"beaches": ["hawaii","bali","goa","daman and diu"],"mountains": ["Himalayas","mount abu","rocky mountains"],"cities": ["tokyo","delhi","kyouto"]}

Jokes = ["Why did john bring toilet paper to a party? Cause he was a party pooper","Wisdom always chased you but you were faster","You are like the clouds you know why? Because when you go away it's a beautiful day"]

# helper function to normalize user input (remove extra spaces, moke lower case)

def normalize_input(text):
    return re.sub(r"\s+","",text.strip().lower())

# provide travel recommendations(recursive if user rejects suggetions)

def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggetions = random.choice(destinations [preference])
        print(Fore.GREEN + f"TravelBot: How about{suggetions}?")
        print(Fore.CYAN + f"TravelBot: Do you like it?(yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()

        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggetions}!")

        elif answer =="no":
            print(Fore.RED + "TravelBot: Let's try another.")

        else:
            print(Fore.RED + "TravelBot: I'll suggest again.")
            recommend()
            
    else:
        print(Fore.RED + "TravelBot: Sorry, I don't have that type of destination.")

# Offer packing tips based on user's destination and duration
def packing_tips():
    print(Fore.CYAN + "TravelBot: Where To?")
    location = normalize_input(input(Fore.YELLOW + "You: "))
    print(Fore.CYAN + "TravelBot: How many days?")
    days = input(Fore.YELLOW + "You:")

    print(Fore.GREEN +f"Packing tips for {days} days in {location}:")
    print(Fore.GREEN + "- Pack versatile clothes.")
    print(Fore.GREEN + "- bring chargers/adapters.")
    print(Fore.GREEN + "- check the weather forecast.")

# Tell a random joke
def tell_joke():
    print(Fore.YELLOW + f"TravelBot {random.choice(Jokes)}")

# display help menu
def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "Suggest travel spots (say'reccomendation')")
    print(Fore.GREEN + "-Offer packing tips (say'packing')")
    print(Fore.GREEN + "Tell a joke (say'joke')")
    print(Fore.CYAN + "Type 'exit' or 'bye' to end. \n")

# main chat loop
def chat():
    print(Fore.CYAN + "Hello! I am TravelBot.")
    name = input(Fore.YELLOW + "Your name?")
    print(Fore.GREEN + f"Nice to meet you, {name}")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + f"{name}:")
        user_input = normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
            packing_tips()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "TravelBot: Safe travels! goodbye!")
            break
        else:
            print(Fore.RED + "TravelBot: Could you rephrase?")

# run the chatbot
if __name__== "__main__":
    chat()
