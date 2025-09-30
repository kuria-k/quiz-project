print("WELCOME TO THE QUIZ GAME")
print("Kindly fill in the inputs to get going")

score = 0

print("What is the correct file extension for Python files?")

q1 = {
        "choices": {
            "a": ".py",
            "b": ".html",
            "c": ".css",
            "d": ".js"
        },
    }
for key, value in q1["choices"].items():
    print(f"{key}) {value}")


myans = input()
if myans == "A" or myans == "a":
    print("Correct!")
    score += 1
else:
    print("Wrong answer. The correct answer is", "A")


print("Which tag is used to create a paragraph in HTML?")

q2 = {
        "choices": {
            "a": "<div>",
            "b": "<p>",
            "c": "<span>",
            "d": "<h1>"
        },
    }
  
for key, value in q2["choices"].items():
    print(f"{key}) {value}")



myans = input()
if myans == "B" or myans == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong answer. The correct answer is", "B")



print( "Which property in CSS changes the text color?")

q3  = {
        "choices": {
            "a": "font-size",
            "b": "background-color",
            "c": "color",
            "d": "text-align"
        },
    }
for key, value in q3["choices"].items():
    print(f"{key}) {value}")



myans = input()
if myans == "C" or myans == "c":
    print("Correct!")
    score += 1
else:
    print("Wrong answer. The correct answer is", "C")



print("How do you print something in Python?")

q4 = {
         "choices": {
            "a": "echo()",
            "b": "print()",
            "c": "console.log()",
            "d": "write()"
        },
    }
for key, value in q4["choices"].items():
    print(f"{key}) {value}")



myans = input()
if myans == "B" or myans == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong answer. The correct answer is", "B")


print("Which HTML tag is used to insert an image?")

q5 = {
          "choices": {
            "a": "<img>",
            "b": "<image>",
            "c": "<src>",
            "d": "<pic>"
        },
    }
for key, value in q5["choices"].items():
    print(f"{key}) {value}")



myans = input()
if myans == "B" or myans == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong answer. The correct answer is", "B")

print("Quiz Completed!")
print("Your total score is:", score, "out of 5")

