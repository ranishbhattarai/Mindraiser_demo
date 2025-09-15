#encapsulation: single unit attributes, methods, and properties
#  are wrapped in a single unit
#data hiding: restricting access to methods and attributes
#public: can be accessed from outside the class
#protected: can be accessed within the class and its subclasses
#private: can only be accessed within the class
#'__' before an attribute makes it private
#'_' before an attribute makes it protected

class Login:
    def __init__(self, username, password):
        self.username = username          #public
        self.__password = password         #private

u1 = Login("user1", "pass1")
print(u1.username)        #user1
print(u1._Login__password)       #pass1 (should be avoided)
