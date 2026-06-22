import os
from groq import Groq
from flask import current_app

class AIQueryBuilder:
    def __init__(self):
        self.client = Groq(api_key=current_app.config['GROQ_API_KEY'])
        self.model = current_app.config['GROQ_MODEL']

    def generate_siem_query(self, ioc_value: str, ioc_type: str, siem_type: str = 'splunk') -> str:
        """
        Uses Groq API to generate a SIEM query based on the given IoC.
        """
        prompt = f"""
        You are a senior SOC analyst and SIEM expert.
        Generate a valid {siem_type} search query to find activity related to the following IoC:
        IoC Type: {ioc_type}
        IoC Value: {ioc_value}
        
        Rules:
        - Output ONLY the raw query string.
        - Do NOT include any markdown formatting, backticks, or explanations.
        - Ensure it searches across typical relevant sourcetypes (e.g., firewalls, web proxies, DNS).
        - For Splunk, a generic but performant search is preferred.
        """

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": prompt,
                    }
                ],
                model=self.model,
                temperature=0.1, # Low temperature for deterministic query generation
                max_tokens=256,
            )
            query = chat_completion.choices[0].message.content.strip()
            # Clean up potential markdown if the model disobeys
            query = query.replace("```splunk", "").replace("```", "").strip()
            return query
        except Exception as e:
            # Fallback to simple queries if API fails
            current_app.logger.error(f"Groq API error: {e}")
            if siem_type.lower() == 'splunk':
                return f'search "{ioc_value}"'
            elif siem_type.lower() == 'qradar':
                return f"SELECT * FROM events WHERE payload ILIKE '%{ioc_value}%'"
            return f"{ioc_value}"
