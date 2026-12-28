from dotenv import load_dotenv
from google import genai

load_dotenv()              # reads .env and loads the key
client = genai.Client()    # finds GEMINI_API_KEY automatically

try: 
    response = client.models.generate_content(
    model="gemini-helium",
    contents="who is ronaldo",
    )
    print(response.text)

except Exception as e:
   print (f"sorry an error occurred({e})")
