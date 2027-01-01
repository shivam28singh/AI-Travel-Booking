from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

openai = OpenAI()

def chat(message, history):
    messages = history + [{"role":"user","content":message}]
    response = openai.chat.completions.create(model="gpt-5.4-mini",messages=messages)
    return response.choices[0].message.content

if __name__ == "__main__":
    gr.ChatInterface(chat).launch(inbrowser=True)
