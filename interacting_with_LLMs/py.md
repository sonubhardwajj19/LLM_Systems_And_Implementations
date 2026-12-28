from dotenv import load_dotenv
load_dotenv()

from dotenv import load_dotenv => imports the load_dotenv() function from the python-dotenv library.
and then we need to call load_dotenv() separately, which searches for the .env file and 
loads the environment variables stored inside it into our system environment and then we can use it in our Python code
without hardcoding the secret directly.