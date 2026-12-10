class Employee:

    def __init__(self):
        print("Constructor Called, Employee Created")

    def __del__(self):
        print("Destructor Called, Employee Deleted.")

def Create_obj():
    print("Creating Object")
    obj = Employee()
    print("Function Ended........")
    return obj 

print("Calling Create_obj() function.......")
obj = Create_obj()
print("Program End.......")