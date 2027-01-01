from openai import OpenAI
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

openai = OpenAI()

def chat(message, history):
    return f"You said: {message}"

if __name__ == "__main__":
    gr.ChatInterface(chat).launch(inbrowser=True)
