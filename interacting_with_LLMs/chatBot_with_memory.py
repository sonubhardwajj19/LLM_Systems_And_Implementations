from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

conversation = []
def chat(user_msg):
    conversation.append({"role":"user" , "parts":[{"text":user_msg}]})

    try:
        res = client.models.generate_content(
          model="gemini-helium",
          contents=conversation
        )
        reply = res.text
    except Exception as e:
        return f"An error ocurred while processing your request{e}"


    conversation.append({"role":"model","parts":[{"text":reply}]})
    
    return reply


print(chat("Hello there my name is sonu remember"))
print(chat("what is my namw"))
