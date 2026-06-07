class chatbook:

    def __init__(self):
        self.username=""
        self.password=""
        self.loggedin=False

    def menu(self):
        user_input = input(''' Wlcm to chatbook, please select an option?
                           1. Press 1 to signup
                           2.Press 2 to signin
                           3. Press 3. to write a post
                           4. Press 4 to message a friend
                           5 Press any other key to exit
                           ''')
        if user_input == '1':
            pass
        elif user_input == '2':
            pass
        elif user_input == '3':                
            pass
        elif user_input == '4':
            pass
        else:
            print("Thank you for using chatbook, see you soon!")