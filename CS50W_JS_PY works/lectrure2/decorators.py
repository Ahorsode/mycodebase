def announec(f):
    def wrapper():
        print ("about to run to the function...")
        f()
        print("done with the function")
    return wrapper


@announec

def hello():
    print ("hello, wrold!")

hello()





































