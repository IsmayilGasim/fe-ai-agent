import ollama

class LLMService:
    def chat(self, prompt: str):
        try:
            response = ollama.chat(
                model="qwen2.5-coder:14b",
                messages=[{"role":"user","content":prompt}]
            )
            return response["message"]["content"]
        except:
            return "mock code output"

llm_service = LLMService()
