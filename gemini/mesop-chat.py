import google.generativeai as genai
import os
import mesop as me
import mesop.labs as mel



genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

generation_config = {
    "temperature": 0.1,
    "max_output_tokens": 8192,
    "top_p":0.95,
    "top_k": 64,
    "response_mime_type":"text/plain"
}

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config,
    system_instruction="You're a helpful assistant, you provide helpful answers."
)

@me.page(
    security_policy=me.SecurityPolicy(
        allowed_iframe_parents=['https://google.github.io']
    ),
    path="/chat",
    title="Mesop Chat with Gemini",
)

def page():
  mel.chat(transform, title="Mesop Chat", bot_user="Mesop Assistant")

def transform(input:str, history:list[mel.ChatMessage]):
  response = model.generate_content(input, stream=True)
  for chunk in response:
    yield chunk.text
