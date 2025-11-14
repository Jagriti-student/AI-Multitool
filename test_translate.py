import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"  # hides some TensorFlow / logging warnings

import google.generativeai as genai
import os

os.environ["GOOGLE_API_KEY"] = "AIzaSyBf9yZgtnCCs1UXj7p2No32EWitI8Q5chE"
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-pro")
prompt = "Translate 'Hello, world!' into Spanish."
response = model.generate_content(prompt)
print(response.text)
