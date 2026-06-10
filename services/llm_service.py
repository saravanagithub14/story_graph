import os
import json
from groq import Groq

class LLMService:
    def __init__(self):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY", "dummy"))
        self.model = "llama-3.1-70b-versatile" # Default fallback, change as needed

    def extract_entities_and_relationships(self, chunk_text):
        """
        Extracts characters, aliases, and relationships from text chunk.
        """
        prompt = f"""
        You are an AI that extracts story elements. Read the following text and extract:
        1. Characters and their aliases/titles.
        2. Relationships between characters (Family, Romantic, Social, Political).
        3. Important events.
        
        Respond ONLY with a valid JSON object matching this schema:
        {{
          "characters": [
            {{"name": "Main Name", "aliases": ["Alias 1"], "description": "Brief desc"}}
          ],
          "relationships": [
            {{"source": "Character 1", "target": "Character 2", "relation": "Friend", "confidence": 0.9}}
          ],
          "events": [
            {{"title": "Event name", "description": "Desc", "involved_characters": ["Char 1"]}}
          ]
        }}
        
        Text:
        {chunk_text}
        """
        
        try:
            response = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are a helpful JSON-only extractor."},
                    {"role": "user", "content": prompt}
                ],
                model=self.model,
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            content = response.choices[0].message.content
            return json.loads(content)
        except Exception as e:
            print(f"LLM Error: {e}")
            return {"characters": [], "relationships": [], "events": []}
