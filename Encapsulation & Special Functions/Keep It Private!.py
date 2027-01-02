class myClass:

    __privateVar = 27;

    def __privMeth(self):
        print("I'm Inside Class myClass")

    def hello(self):
        print("Private Variable Value: ", myClass.__privateVar)

foo = myClass()
foo.hello()
foo.__privMeth