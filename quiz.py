def quiz():
    print("Welcome")
    questions=[{"question":"Who wrote Gitanjali?","options":["a. Rabindranath Tagore","b. Kazi Nazrul Islam","c. Jibanananda Das"],"answer":"a. Rabindranath Tagore"},
               {"question":"Who is the father of the nation?","options":["a. Subhash Chandra Bose","b. Mahatma Gandhi","c. Jawaharlal Nehru"],"answer":"b. Mahatma Gandhi"},
               {"question":"Who is the first prime minister of India?","options":["a. Jawaharlal Nehru","b. Indira Gandhi","c. Lal Bahadur Shastri"],"answer":"a. Jawaharlal Nehru"},
               {"question":"Who is the first president of India?","options":["a. Rajendra Prasad","b. Sardar Vallabhbhai Patel","c. Dr. B.R. Ambedkar"],"answer":"a. Rajendra Prasad"},
               {"question":"Who is the first woman prime minister of India?","options":["a. Indira Gandhi","b. Pratibha Patil","c. Sushma Swaraj"],"answer":"a. Indira Gandhi"},
               ]
    score=0
    """to get the index and question from the list of questions we use enumerate function"""
    for i, q in enumerate(questions):
        print(f"Question {i+1}: {q['question']}")
        for option in q['options']:
            print(option)
        answer = input("Your answer: ")
        if answer.strip().lower() == q['answer'][0].lower():
            print("Correct")
            score += 1
        else:
            print("Wrong")
    print(f"Your score is {score}/{len(questions)}")

quiz()