#comprehensions in python:
#comprehensions in python are a consise way to create lists,sets,dictionaries, or generators in python using a single line of code 

#where are they used in real life :- filter item , transform item , create a new collection , flatten nested structure

#what purpose they might serve:-  cleaner code, faster execution, 


#types of comprehensions:- list, set, dictionary, generator


#list comprehension:
# menu=[
#     "masala chai",
#     "iced lemon tea",
#     "green tea",
#     "iced peach tea",
#     "ginger chai"
# ]

# iced_tea=[tea for tea in menu if "iced" in tea]

# print(iced_tea)

#[expression for item in iterable if condition]

#[my_tea for my_tea in menun if "iced" in my_tea]

#set comprehension
# favourite_chai=[
#     "masala chai","green tea","masala chai",
#     "lemon tea","green tea","elaichi chai"
# ]
# unique_chai= {chai for chai in favourite_chai if len(chai)<8}
# print(favourite_chai)

# recipes={
#     "masala chai":["ginger","cardamom","clove"],
#     "elaichi chai":["cardamom","milk","clove"],
#     "spicy chai":["black peeper","ginger","clove"]       
# }

# unique_spices={spice for ingredients in recipes.values() for spice in ingredients}
# print(unique_spices)

#dictionary comprehension
tea_prices_inr={
    "masala chai":40,
    "green tea":50,
    "lemon tea":200
}

tea_prices_usd={tea:price / 80 for tea, price in tea_prices_inr.items()}
print(tea_prices_usd)



