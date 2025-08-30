import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def generate_post_content(topic: str) -> str:
    """
    Generate social media content using Groq API
    """
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    system_prompt = """You are a professional social media manager. Create engaging, 
    platform-agnostic social media content about the given topic. The content should be:
    - Engaging and attention-grabbing
    - Professional yet conversational
    - Optimized for social media engagement
    - Between 100-200 characters for optimal engagement
    - Include relevant hashtags if appropriate
    
    Return only the generated content text, no additional formatting or explanations."""
    
    try:
        completion = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Create a social media post about: {topic}"}
            ],
            temperature=0.7,
            max_tokens=300
        )
        
        return completion.choices[0].message.content.strip()
    
    except Exception as e:
        print(f"Error generating content: {e}")
        return f"Unable to generate content for '{topic}'. Please try again or create content manually."
