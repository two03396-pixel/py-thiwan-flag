class Finder:
    def find_subject(self, subject):
        subject = subject.lower()

        if subject == "math":
            return "Go to Building A"
        elif subject == "science":
            return "Go to Building B"
        elif subject == "art":
            return "Go to Building C"
        elif subject == "computer":
            return "Go to Building D"
        else:
            subject =="Other subject"
            return "Please ask at the Information Desk"


f = Finder()

user_input = input("Enter a subject: ")
result = f.find_subject(user_input)

print(result)
