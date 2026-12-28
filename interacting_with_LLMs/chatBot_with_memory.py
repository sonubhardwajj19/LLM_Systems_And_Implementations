from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

conversation = []
def chat(user_msg):
    conversation.append({"role":"user" , "parts":[{"text":user_msg}]})

    try:
        res = client.models.generate_content(
          model="antigravity-preview-05-2026",
          contents=conversation
        )
        reply = res.text
    except Exception as e:
        conversation.pop()
        return f"An error ocurred while processing your request{e}"


    conversation.append({"role":"model","parts":[{"text":reply}]})
    
    return reply


# print(chat("Hello there my name is sonu remember"))
# print(chat("what is my namw"))


print("Type 'exit' to stop the bot")

while True:
    user_msg = input("You : ").strip()
      # strip() -> remove extra space

    if user_msg.lower() == 'exit':
      break
    if not user_msg:
      continue
    
    print("Model : ",chat(user_msg))
