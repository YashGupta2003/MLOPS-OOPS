class ChatBook:

    __user_id=0

    def __init__(self):
        self.__name = "Default_User"      
        self.id=ChatBook.__user_id
        ChatBook.__user_id += 1

        self.username = ""
        self.password = ""
        self.logged_in = False


    def get_name(self):
        return self.__name
    
    def set_name(self, value):
        self.__name = value

    def menu(self):
        while True:
            user_input = input
            
            
            
            
            
            
            (
                '''
Welcome to chatbook, please select an option:
1. Press 1 to signup
2. Press 2 to signin
3. Press 3 to write a post
4. Press 4 to message a friend
5. Press any other key to exit
'''
            ).strip()

            if user_input == "1":
                self.sign_up()
            elif user_input == "2":
                self.sign_in()
            elif user_input == "3":
                self.my_post()
            elif user_input == "4":
                self.send_message()
            else:
                print("Goodbye!")
                break

    def sign_up(self):
        self.username = input("Enter your email: ").strip()
        self.password = input("Enter your password: ").strip()
        print("You have signed up successfully.\n")

    def sign_in(self):
        if not self.username:
            print("Please sign up first by pressing 1 in the main menu.\n")
            return

        u_input = input("Enter your email: ").strip()
        p_input = input("Enter your password: ").strip()

        if u_input == self.username and p_input == self.password:
            self.logged_in = True
            print("Login successful!\n")
        else:
            print("Login failed. Check credentials.\n")

    def my_post(self):
        if self.logged_in:
            txt = input("Enter your message here: ").strip()
            print(f"The following content has been posted: {txt}\n")
        else:
            print("You need to sign in first to post something.\n")

    def send_message(self):
        if self.logged_in:
            friend = input("Whom to send the message: ").strip()
            txt = input("Enter your message here: ").strip()
            print(f"Your message has been sent to {friend}\n")
        else:
            print("You need to sign in first.\n")


 

      