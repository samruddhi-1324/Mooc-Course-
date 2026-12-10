# value=13
# remainder=value%5

# if remainder:
#     print(f"not divisible,remainder is {remainder}")

#walrus operator:
value=13
if(remainder := value % 5):
    print(f"not divisible,remainder is {remainder}")


# available_sizes=["small","medium","large"]

# if (requested_size:= input("enter your chai cup size:")) in available_sizes:
#   print(f"Serving {requested_size} chai")  

# else:
#    print(f"Size is unavailable- {requested_size}")

flavours=["masala","ginger","lemon","mint"]

print("Available flavours:",flavours)

while(flavour:= input("choose your flavour:")) not in flavours:
   print(f"Sorry, {flavour} is not available")
print(f"You choose {flavour} chai")
   