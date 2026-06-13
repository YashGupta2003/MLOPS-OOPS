from oops_project import ChatBook
user1 = ChatBook()
print(user1.id)


user2 = ChatBook()
print(user2.id)

user3 = ChatBook()
print(user3.id)



user1.menu()
# print(user1._ChatBook__name)



# getters and setters
print(user1.get_name())
user1.set_name("Alice")
print(user1.get_name())