# vibeshell/llm.py
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class LLMInterface:
    def __init__(self, model="gpt-4o"):
        self.api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENAI_API_KEY")
        self.base_url = "https://openrouter.ai/api/v1" if os.getenv("OPENROUTER_API_KEY") else None
        
        if not self.api_key:
            raise ValueError("No API key found. Please set OPENROUTER_API_KEY or OPENAI_API_KEY in your .env file.")
        
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )
        self.model = model

    def get_suggestion(self, system_prompt, messages):
        """
        messages: a list of message objects for chat history.
        """
        try:
            full_messages = [{"role": "system", "content": system_prompt}] + messages
            
            # OpenRouter headers (optional but good practice)
            extra_headers = {}
            if self.base_url:
                extra_headers = {
                    "HTTP-Referer": "https://github.com/shivrajpatare/vibeshell-core",
                    "X-Title": "Vibeshell Core",
                }

            response = self.client.chat.completions.create(
                model=self.model,
                messages=full_messages,
                response_format={ "type": "json_object" },
                extra_headers=extra_headers if self.base_url else None
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return {"error": str(e)}
