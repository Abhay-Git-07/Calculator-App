#                                CALCULATOR APP

# Project 2 :- Making Calculator app

# Features:-
# Performs different mathematical operations
# Stores your calculation history
# Confirms before exiting
# Clear and detailed output
# Easy to use


# Function that will take the inputs for calculation
def take_inputs():
    a = float(input("Enter first number:-"))
    b = float(input("Enter second number:-"))
    return a,b

history = [] # An empty list to store the calculation history

# Function to add two numbers
def add(a,b):
    result = a+b
    print(f"The sum of {a} and {b} is {result}")
    history.append(f"{a}+{b} = {result}")  # This stores the calculation you did in history[]

# Function to subtract two numbers
def subtract(a,b):
    diff = a-b
    print(f"The difference of {a} and {b} is {diff}")
    history.append(f"{a}-{b} = {diff}")

# Function to multiply two numbers
def multiply(a,b):
    product = a*b
    print(f"The multiplication of {a} and {b} is {product}")  
    history.append(f"{a}*{b} = {product}")

# Function to divide a number by another
def divide(a,b):
    if b!= 0:
        quotient = a/b
        print(f"On dividing {a} by {b} we get {quotient}")
        history.append(f"{a}/{b} = {quotient}")
    else:
        print("The second number can't be 0")

# Function to find the modulus of a number
def modulus(a,b):
    if b!= 0:
        remainder = a%b
        print(f"The modulus of {a} and {b} is {remainder}")
        history.append(f"{a}%{b} = {remainder}")
    else:
        print("The second number can't be 0")          

# Function to find the power of a number
def power(a,b):
    power = a**b
    print(f"The value of {a} to the power {b} is {power}")
    history.append(f"{a}**{b} = {power}")

# Function for floor division
def floor_div(a,b):
    if b!= 0:
        floor_division = a//b
        print(f"The floor division of {a} by {b} is {floor_division}")
        history.append(f"{a}//{b} = {floor_division}")
    else:
        print("The second number can't be 0")   

# Function that prints your calculation history
def calc_history():
    if history:
        for number,item in enumerate(history,1):
            print(f"{number}. {item}")
    else:
        print("No calculations yet")                


# Main function that runs the calculator      
def main():     
    while True:  # Keeps the app running until user chooses to exit it
            
            try:          # To avoid any type of error

                # Asking user what operation they want to perform      
                print("="*28, " CALCULATOR ", "="*28)
                print("1.Add (+)")
                print("2.Subtract (-)") 
                print("3.Multiply (x)")
                print("4.Divide (/)")
                print("5.Modulus (%)") 
                print("6.Power (a**b)")
                print("7.Floor division (//)")
                print("8.Calculation History")
                print("9.Exit the calculator")
                print("="*70)
                choice = int(input("Enter your choice : "))
                print("=" * 70)
                
                # Execute the user's selected operation
                match choice:
                    case 1:
                        a,b = take_inputs()
                        add(a,b)
                        
                    case 2:
                        a,b = take_inputs()
                        subtract(a,b)
                        
                    case 3:
                        a,b = take_inputs()
                        multiply(a,b)
                        
                    case 4:
                        a,b = take_inputs()
                        divide(a,b)
                        
                    case 5:
                        a,b = take_inputs()
                        modulus(a,b)  

                    case 6:
                        a,b = take_inputs()
                        power(a,b)

                    case 7:
                        a,b = take_inputs()
                        floor_div(a,b)

                    case 8:                   
                        calc_history()

                    case 9:
                        try:
                            wish = input("Are you sure you want to exit?(y/n): ")
                            if wish == "y":
                                print("Thanks for using the calculator!")
                                break
                            else:
                                continue
                        except Exception:
                            print(f"{Exception}")

                    case _:  # Handle invalid menu choices
                        print("Invalid choice, please select a valid number")

            except ValueError:
                print("Invalid input. Please enter numbers only🔢.") 
               
if __name__ == "__main__": 
    main()
   