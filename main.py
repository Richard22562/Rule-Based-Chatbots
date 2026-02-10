import random
def chat_bot():
    name=input("Hello and Welcome, I can assist you with traveling destinations, Whats your name?: ")
    print(f"Welcome {name}, Would you like cities, beaches, or mountains?")
    x=input(": ")
    if x=="cities" or x=="city":
        print("These are some cities i can recommend: [Tokyo - Japan, Jacksonville - U.S.A, Atlanta - U.S.A, Paris - France]")
    elif x=="beaches":
        print("Here are some beaches i can recommend: [Miami - Florida, Hawai, California]")
    elif x=="mountains":
        print("Here are some mountains i can recommend: [Appalachian Mountain, Alpes Mountains, Rocky Mountains, Himalayan Mountains]")
    else:
        print("Sorry, I cant recommend that, please pick cities, beaches, or mountains")
chat_bot()