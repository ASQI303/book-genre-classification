#This file should contain class textanalyzer
"""
We will create a program using object oriented programming that will take a string
and count uppercase, lowercase and spaces in that string.
"""
class textanalyzer():
    def __init__ (self, text):
        self.text = text
    def count_uppercase(self,u):
        self.uppercase = "QWERTYUIOPASDFGHJKLZXCVBNM"
        letters = 0
        for i in u:
            if i in self.uppercase:
                letters += 1

        return letters

    def count_lowercase(self,text):
        self.lowercase = "qwertyuiopasdfghjklzxcvbnm"
        letters = 0
        for i in text:
            if i in self.lowercase:
                 letters += 1

        return letters

    def count_spaces(self,s):
        self.spaces = " "
        letters = 0
        for i in s:
            if i in self.spaces:
                letters += 1

        return letters

if __name__=="__main__":
    tt = textanalyzer(input("Enter a string: "))
    print("Uppercase letters:",tt.count_uppercase(tt.text))
    print("Lowercase letters:",tt.count_lowercase(tt.text))
    print("Spaces",tt.count_spaces(tt.text))

