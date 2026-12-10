# local :inside a function
# global :top level script

# built-in :

def serve_chai():
    chai_type="masala"  #local scope'
    print(f"inside function {chai_type}")

chai_type="lemon"
serve_chai()
print(f"outside function {chai_type}")


def chai_counter():
    chai_order="lemon"  #enclosing scope

    def print_order():
        chai_order="ginger"
        print("Inner:",chai_order)
    print_order()
    print("outer: ",chai_order)

    chsi_order="tulsi"  #global
    chai_counter()
    print("Global :",chai_order)

    