def brew_chai(flavour):
    if flavour not in ["masala","ginger","elaichi"]:
        raise ValueError("unsupported chai flavour...")
    print(f"brewing {flavour} chai...")

brew_chai("mint")
    