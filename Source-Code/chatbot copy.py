from google import genai
from generator import generate_paper
from config import API_KEY
from parser import parse_request
from save import save_txt, save_pdf
from encrypt import encrypt_pdf

client = genai.Client(api_key=API_KEY)

print("===== AI Question Paper Bot =====")
print("Type 'exit' to close.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    if "generate" in user_input.lower():

     parsed_data = parse_request(user_input)

     print("\nParser Output:")
     print(parsed_data)

     exam_type = parsed_data["exam_type"]
     if exam_type is None:
        exam_type = input("Exam Type: ")

     subject = parsed_data["subject"]
     if subject is None:
         subject = input("Subject: ")

     semester = parsed_data["semester"]
     if semester is None:
         semester = input("Semester/Class: ")

     marks = parsed_data["marks"]
     if marks is None:
         marks = input("Maximum Marks: ")

     difficulty = parsed_data["difficulty"]
     if difficulty is None:
         difficulty = input("Difficulty: ")

     duration = parsed_data["duration"]
     if duration is None:
         duration = input("Exam Duration: ")

     print("\nCollected Information:")
     print("Exam Type :", exam_type)
     print("Subject :", subject)
     print("Semester :", semester)
     print("Marks :", marks)
     print("Difficulty :", difficulty)
     print("Duration :", duration)

     full_prompt = f"""
     Exam Type: {exam_type}
     Subject: {subject}
     Semester/Class: {semester}
     Maximum Marks: {marks}
     Difficulty: {difficulty}
     Exam Duration: {duration}
     """

     paper = generate_paper(full_prompt)
     choice = input("\nSave as (1=No, 2=TXT, 3=PDF): ")

     if choice == "2":
         filename = input("Enter file name: ") + ".txt"
         save_txt(paper, filename)

     elif choice == "3":
         filename = input("Enter file name: ") + ".pdf"
         save_pdf(paper, filename)
         encrypt_choice = input("Encrypt PDF? (y/n): ")

         if encrypt_choice.lower() == "y":
             password = input("Enter password: ")

             encrypted_name = "encrypted_" + filename

             encrypt_pdf(filename, encrypted_name, password)
     print("\nGenerator finished.")

     continue

     

    try:
        response = client.models.generate_content(
            model="models/gemini-3-flash-preview",
            contents=user_input
        )

        print("\nBot:")
        print(response.text)
        print()

    except Exception as e:
        print("Error:", e)