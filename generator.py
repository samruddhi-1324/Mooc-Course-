#generators in python 
#generator: save memory, lazy evaluation,you dont want results immediately
#yield:

def serve_chai():
    yield "cup 1: masala chai"
    yield "cup 2: elaichi chai"
    yield "cup 3: ginger chai"

stall=serve_chai()

for cup in stall:
    print(cup)


#normal function
def get_chai_list():
    return ["cup 1","cup 2","cup 3"]    


#generator function

def get_chai_gen():
    yield "cup 1"
    yield "cup 2"
    yield "cup 3"

chai=get_chai_gen()
print(next(chai))
print(next(chai))
print(next(chai))




