#ONLINE QUIZ APP USING PYTHON - UMANG GHOGHARI
# instagramm : @Umang.66
# Insta 2 : @thelatenightcoder

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Delhi", "Chennai", "Kolkata"],
        "answer": "Delhi"
    },
    
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    
     {
        "question": "What is 2 + 8?",
        "options": ["3", "4", "5", "10"],
        "answer": "10"
    },
    
     {
        "question": "What is 10 * 10?",
        "options": ["35", "90", "100", "69"],
        "answer": "100"
    },
    
     {
        "question": "What is 10 / 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "5"
    }
]

score = 0

while True:
    start = input("Type 'start' to start the quiz: or exit to quit the quiz ")
    if start.lower() == "start":
        for q in questions:
            print("-", q["question"])
            print("-", q["options"])
         # quiz khatam hone ke baad loop se bahar nikalna
    
        
            ans = input("Enter Your Correct answer > ")
        
            if(ans.lower() == q["answer"].lower() ):
                print("Correct")
                score = score + 1
            else:
                print("incorrect")
        print(f"Your Final Score is 5 Out Of {score} ")  
                
    else:
        
        
        print("You are Exited")
        break

print("Thank You")
        
         
        
        

    
    
    
