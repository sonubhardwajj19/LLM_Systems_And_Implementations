from dotenv import load_dotenv
from google import genai

load_dotenv()              # reads .env and loads the key
client = genai.Client()    # finds GEMINI_API_KEY automatically

response = client.models.generate_content(
    model="gemini-helium",
    contents="who is ronaldo",
)

print(response.text)