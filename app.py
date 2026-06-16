from flask import Flask, render_template, request
from google import genai

# Flask ka app instance create karna
app = Flask(__name__)
client = genai.Client(api_key="AIzaSyBeMYbiRXbrLkOXzeoeL5DbMEi_ejj7Xx4")

# Route banana: Jab koi website open karega to kya hoga
@app.route('/', methods=['GET', 'POST'])
def home():
    blogtext = ""
    if request.method == "POST":
        topic = request.form.get('blogtopic')
        keyword = request.form.get('keywords')
        tone = request.form.get('tone')
        length = request.form.get('Lengthofblog')
        print(keyword)
        
        # 1. TRY block shuru (if ke andar 4 spaces aage)
        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash', 
                contents=f"""
                    You are an expert blog writer and SEO specialist.
                    Write a comprehensive, engaging, and well-structured blog article based on the following details:
                    - Topic: {topic}
                    - Primary Keywords: {keyword}
                    - Word Count: {length}
                    - Tone: {tone}

                    CRITICAL INSTRUCTIONS:
                    1. Do NOT use markdown symbols like asterisks (**) or hashtags (#, ##, ###).
                    2. You MUST write the entire blog using clean, raw HTML tags so it renders perfectly on a website.
                    3. Start with an attention-grabbing title wrapped in <h1>Title Here</h1>.
                    4. Organize the article using clear <h2>Heading Name</h2> for main sections and <h3> for subheadings.
                    5. Wrap all standard paragraphs in <p>Paragraph text...</p> tags.
                    6. Use <ul> and <li> for lists or bullet points.
                    7. Naturally incorporate the keywords (e.g., "{keyword}") into the text with proper spacing and grammar—do not just paste them blindly.
                    8. Include a "Key Takeaways" section using bullet points before the conclusion.
                    9. End with a strong conclusion wrapped in <h2>Conclusion</h2>.
                """
            )
            blogtext = response.text
            
        # 2. EXCEPT block (bilkul TRY ke neechay seedhi line me)
        except Exception as e:
            # Terminal me error print hoga taaki aap dekh sako
            print(f"CRASH ERROR LOGGED: {e}")
            
            # Website ke right panel par professional error message
            blogtext = """
            <div style="text-align: center; padding: 20px;">
                <h2 style="color: #ef4444; margin-top: 0;">⚠️ AI Studio Temporarily Unavailable</h2>
                <p style="color: #64748b; font-size: 15px;">
                    Google AI servers are currently experiencing heavy traffic or your network connection was interrupted.
                </p>
                <p style="color: #94a3b8; font-size: 13px; font-style: italic;">
                    Please wait 30 seconds and click 'Generate Content' again.
                </p>
            </div>
            """
        
    # Ye line templates se index.html ko screen par dikhaye gi (if ke neechay seedhi line me)
    return render_template('index.html', result=blogtext)
    
# Server ko run karne ke liye
if __name__ == '__main__':
    app.run(debug=True)