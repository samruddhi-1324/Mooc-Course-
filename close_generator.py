def local_chai():
    yield "masala chai"
    yield "ginger chai"

def imported_chai():
    yield "matcha"
    yield "oolong"

def full_menu():
    yield from local_chai()
    yield from imported_chai()

for chai in full_menu():
    print(chai)

def chai_stall():
    try:
        while True:
            order=yield "waiting for chai order"
    except:
        print("stall closed, no more chai")

stall=chai_stall()
print(next(stall))
stall.close()   #cleanup

#yield:pause and resume the execution of a function
#next():manually getting next value
#send():sends getting from another generator or delegating the sub generator
#close():gracefully stops generator 
