import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def read_tasks(file_path):
    with open(file_path , "r") as f:
        return f.read()

def summarize_tasks(tasks):
    prompt = f"""
    You are a smart task planning agent. 
    You are given a list of tasks categorized into three priority buckets: High, Medium, and Low.  

    Your job is to:
    1. Organize tasks clearly by their priority.  
    2. Suggest an execution order starting with High, then Medium, then Low.  
    3. Provide a sample schedule or timeline (you may assume a working day from 9 AM to 6 PM).  
    4. If time is short, make sure High priority tasks are completed first, followed by Medium, then Low.  

    Here are the tasks to schedule:
    {tasks}

    Desired Output:
    - A structured list with tasks ordered by priority.  
    - A suggested timeline showing when each task should be done.  
    - Short reasoning for why tasks are ordered this way.
    """

    model = genai.GenerativeModel("gemini-1.5-flash")  # Free + Fast
    response = model.generate_content(prompt)
    
    return response.text

if __name__ == "__main__":
    tasks = read_tasks("tasks.txt")
    summary = summarize_tasks(tasks)
    print("\n Task Summary \n")
    print("-"*30)
    print(summary)
