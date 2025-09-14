import requests

def fetch_questions(amount=5, category=None, difficulty="medium", type="multiple"):
    url = "https://opentdb.com/api.php"
    params = {
        "amount": amount,
        "difficulty": difficulty,
        "type": type
    }
    if category:
        params["category"] = category

    response = requests.get(url, params=params)
    data = response.json()
    return data["results"]

def run_quiz(questions):
    score = 0
    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}: {q['question']}")
        options = q["incorrect_answers"] + [q["correct_answer"]]
        shuffled = sorted(options)  # You can use random.shuffle for true randomness
        for idx, option in enumerate(shuffled, 1):
            print(f"{idx}. {option}")
        try:
            answer = int(input("Your answer (number): "))
            if shuffled[answer - 1] == q["correct_answer"]:
                print("✅ Correct!")
                score += 1
            else:
                print(f"❌ Wrong! Correct answer: {q['correct_answer']}")
        except (ValueError, IndexError):
            print("⚠️ Invalid input. Skipping question.")

    print(f"\n🎉 Quiz Complete! Your score: {score}/{len(questions)}")

if __name__ == "__main__":
    print("🎮 Welcome to the Trivia Quiz!")
    questions = fetch_questions(amount=5)
    run_quiz(questions)
