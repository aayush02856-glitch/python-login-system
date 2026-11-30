username = '@Admin'             #Hardcoded username 
password = '@Admin0001'         #Hardcoded password 
# system 

def system():
    while True :
        u = input("Enter the username : ")
        if(u == username):                 # Username verification
            while True :
                p = input("Enter the password : ")
                if(p == password):         # Password verification 
                    print("Welcome !")
                    break                  # For terminating the while loop
                else :
                    print("Try Again !")
        else:
            print("The username doesn't exist ! Please enter a valid username.")
            system()
        break 

system()