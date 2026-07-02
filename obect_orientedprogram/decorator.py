
def add_sprinkles(func):
    def wrapper(*args,**kwargs):
        print("*You add sprinkles*")
        func(*args,**kwargs)
    return wrapper
    
def make_cold(fun):
    def fridge(*args,**kwargs):
        print("*Its freezing🥶*")
        fun(*args,**kwargs)
    return fridge

def chocolate(func):
    def wrapper(*args,**kwargs):
        print("*You add chocolate 🍫*")
        func(*args,**kwargs)
    return wrapper


@add_sprinkles
@make_cold
@chocolate
def get_ice_cream(flavor):
    print(f"Here is your { flavor } ice_cream 🍦")

get_ice_cream("vanilla")