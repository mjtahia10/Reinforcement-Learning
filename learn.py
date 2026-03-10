from groq import generate_response
def reinforcement_learning_activity():
    print("\n====  REINFORCEMENT LEARNING ACTIVITY ====")
    prompt = input("Enter a prompt for the AI MOdel (e.g, 'Describe The Lion')").strip()
    if not prompt:
        print("Please enter a prompt to run the activity.")
        return
    initial_responce = generate_response(prompt, temparature=0.3, max_tokens=1024)
    print(f"\nInitial AI Responce: {initial_responce}")
    try:
        rating = int(input("Rate the response from 1(bad) to 5(good):").strip())
        if rating < 1 or rating > 5:
            print("Invalid Rating. Using 3.")
            rating = 3
    except ValueError:
        print("Inavlid Rating. Using 3.")
        rating = 3
    feedback = input("Provide feedback for improvement: ").strip()
    improved_responce = f"{initial_responce} (Improved with your feedback: {feedback})"
    print(f"\nImproved AI Responce: {improved_responce}")
    print("\nReflection:")
    print("1. How did the model's responce improve with feedback?")
    print("2. How does Reinforcement learning help AI to improve it's performance over time?")
    
def role_based_prompt_activity():
    print("\n==== ROLE BASED PROMTS ACTIVITY ====")
    category = input("Enter a category (e.g, Science,History,Math): ").strip()
    item = input(f"Enter a specific {category} topic (e.g, 'photosynthesis' for science): ").strip()
    
    if not category or not item:
        print("Please fill in both fields to run the activity.")
        return 
    teacher_prompt = f"You are a teacher. Explain {item} in simple terms. "
    expert_prompt = f"You are an expert in {category}. Explain {item} in detailed, technical manner."
    
    teacher_responce = generate_response(teacher_prompt, temparature=0.3, max_tokens=1024)
    expert_responce = generate_response(expert_prompt, temparature=0.3, max_tokens=1024)
    
    print(f"\n---- Teacher's Perspective ----\n {teacher_responce}")
    print(f"\n---- Expert's Perspective ----\n{expert_responce}")
    
    print("\nReflection")
    print("1. How did the AI's Responce differ between the teacher's and expert's perspective? ")
    print("2. How can role-based promts help tailor AI responces for different context's?")
    
def run_activity():
    print("\n=== AI Learning Activity ===")
    print("Choose an activity: ")
    print("(1) Reinforcement Learning")
    print("(2) Role-Based Promts")
    choice = input(">").strip()
    
    if choice == "1":
        reinforcement_learning_activity()
    elif choice == "2":
        role_based_prompt_activity()
    else:
        print("Invalid choice. Please choose 1 or 2.")
if __name__ == "_main_":
    run_activity()