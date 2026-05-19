def score(grade):
    match grade:
        case "A":
            print("Greater than 95%")
        case "B":
            print("Between 85 - 95%")
        case "C":
            print("Between 75 - 85 %")
        case "D":
            print("Between 65 - 75 ")
        case _ :
            print("Invalid grade")
# print("Your score --> ", score(input("Enter your grade --> ")))
score(input("Enter your grade --> "))