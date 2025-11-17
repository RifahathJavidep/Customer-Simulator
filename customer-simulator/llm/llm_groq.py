from groq import Groq
import datetime
import os
from dotenv import load_dotenv


# Load env variables
load_dotenv()
GROQ_API_KEY = os.getenv("groq_key")
client = Groq(api_key=GROQ_API_KEY)


# Model that work well: 'openai/gpt-oss-120b', 'llama-3.3-70b-versatile'
def get_inference_for_message(message) -> str:
    begin_date = datetime.datetime.now()
    completion = client.chat.completions.create(
        model="meta-llama/llama-4-maverick-17b-128e-instruct",
        messages=message,
        temperature=1   ,
        max_completion_tokens=2000,
        top_p=1,
        stream=True,
        stop=None
    )
    end_date = datetime.datetime.now()
    print(f"Time taken by LLM: {end_date - begin_date}")

    msg_string= ""
    for chunk in completion:
        msg_string += chunk.choices[0].delta.content or ""

    return msg_string
