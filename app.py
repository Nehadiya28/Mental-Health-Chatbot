from flask import Flask, render_template, request, redirect, url_for,jsonify 
 
app = Flask(__name__) 

# Sample questions for the mood assessment 
questions = [ 
{"id": 1, "question": "How would you describe your energy level today?", "options": 
["Very low", "Low", "Neutral", "High", "Very high"]}, 
{"id": 2, "question": "What is one word that describes how you feel right now?", 
"options": ["Happy", "Sad", "Anxious", "Angry", "Neutral"]}, 
{"id": 3, "question": "Have you experienced any significant changes in your sleep patterns recently?", "options": ["Yes", "No"]}, 
 
    {"id": 4, "question": "On a scale from 1 to 10, how overwhelmed do you feel today?", 
"type": "number"}, 
    {"id": 5, "question": "What activities have you done today?", "type": "text"}, 
    {"id": 6, "question": "How connected do you feel to others today?", "options": ["Very disconnected", "Somewhat disconnected", "Neutral", "Somewhat connected", "Very connected"]} 
] 
 
# Response dictionary for moods 
responses = { 
    "happy": ["I'm glad you're feeling happy!  Keep up the positive vibes! "], 
    "sad": ["I'm sorry to hear that you're feeling sad . Remember, it's okay to feel this way sometimes. Take care of yourself. ❤"], 
    "anxious": ["Feeling anxious can be tough . Deep breathing or writing down your worries might help. 🌬✍"], 
    "angry": ["I'm sorry to hear you're feeling angry . Venting it out or some light exercise might help.  ♂"], 
    "neutral": ["Thanks for sharing your feelings!  What's on your mind?"], 
    "excited": ["That's so exciting!  What’s making you feel this way? "], 
    "curious": ["Curiosity is amazing!  Let me know if there's anything you'd like to explore. "], 
    "tired": ["Feeling tired?  Maybe a short break or a walk would help.  ♂"], 
    "confident": ["Feeling confident is wonderful!  Keep it up. You're doing great! "], 
    "stressed": ["Stress can be overwhelming . Deep breaths and taking things one step at a time can help.  ♀"], 
    "lonely": ["Loneliness can be tough.  Reach out to a friend or family member for a chat. ❤"], 
    "hopeful": ["Being hopeful is such a positive mindset!  What are you looking forward to? "], 
    "bored": ["Bored?  Try learning something new, like a hobby or a skill. "], 
    "overwhelmed": ["Feeling overwhelmed?  It's okay to take breaks and ask for help if needed. "], 
    "grateful": ["It's great to hear you're feeling grateful.  Reflecting on the good things can be uplifting! "], 
    "confused": ["I'm here to help if you're feeling confused . Talking it out can clarify things. 🗣"], 
    "motivated": ["It's amazing to see you feeling motivated!  What's your next big goal? "], 
    "calm": ["Feeling calm is wonderful.  Savor the moment and enjoy the peace. 🕊"], 
 
    "hungry": ["Hungry?  Maybe grab something you love, or try a new recipe! "], 
    "thirsty": ["Stay hydrated!  Drinking water regularly keeps you refreshed. "], 
    "busy": ["Sounds like a hectic day!  Remember to take short breaks to recharge. "], 
    "love": ["Love is such a beautiful emotion!  Spread it generously. ❤"], 
    "weather": ["Weather talk is classic! ☀🌧 How's it where you are?"], 
    "work": ["Work can be challenging, but you’re doing great.  Stay positive!"], 
    "friends": ["Friends are the spice of life!  Maybe plan some time with them. "], 
    "family": ["Family is precious!  You can always make a call and reconnect with them—it can brighten your day."], 
    "celebration": ["Congrats on the good news!  How are you celebrating? "], 
    "compliment": ["That's so kind of you to say! Compliments can make someone's day. "], 
    "fitness": ["Fitness is a great habit!  How's your workout going today? 🏋 ♀"], 
    "health": ["Taking care of your health is vital!  How are you feeling now?"], 
    "learning": ["Learning new things is always exciting!  What's your latest discovery? "], 
    "success": ["Congratulations on your success!  You deserve every bit of it. "], 
    "setbacks": ["Failures are stepping stones to success.  Don’t give up! Keep going. "], 
    "thankful": ["You're welcome! I'm always here to help. "], 
    "greetings": ["Hi there!  How’s your day going? "], 
    "support": ["I’m here to support you!  Let me know how I can help. "], 
    "travel": ["Traveling is so refreshing! ✈ Where are you headed? "], 
    "nature": ["Nature has a wonderful way of soothing the soul.  Spending time outside can be so refreshing. "], 
    "music": ["Music has such a way of uplifting spirits.  What’s your favorite song? "], 
    "movies": ["Movies are a great escape!  What movie did you watch? "], 
    "books": ["Books can transport you to another world.  What are you reading now? "], 
    "useless": ["I'm sorry you're feeling this way . Remember, your worth is not defined by fleeting emotions. Take a moment to remind yourself of your strengths and the positive impact you've had on others. You're more valuable than you might think"] 
} 
 
# Function to analyze negative moods 
def analyze_negative_mood(message): 
    if any(word in message for word in ["sad", "down", "blue", "unhappy", "depressed", 
 
"disappointed", "low", "miserable", "heartbroken", "tearful", "upset", "gloomy", 
"sorrowful", "hopeless"]): 
        return responses["sad"] 
    elif any(word in message for word in ["anxious", "nervous", "worried", "tense", 
"uneasy", "scared", "fearful", "panicked", "afraid", "apprehensive", "jittery", "doubtful", 
"stressed"]): 
        return responses["anxious"] 
    elif any(word in message for word in ["angry", "frustrated", "mad", "furious", "annoyed", 
"irritated", "resentful", "bitter", "outraged", "enraged", "pissed", "hostile", "offended"]): 
        return responses["angry"] 
    elif any(word in message for word in ["tired", "exhausted", "sleepy", "drained", 
"fatigued", "burnt out", "weary", "worn out", "lethargic", "sluggish", "drowsy", "groggy"]): 
        return responses["tired"] 
    elif any(word in message for word in ["lonely", "isolated", "alone", "left out", 
"abandoned", "forsaken", "disconnected", "neglected", "friendless", "solitary", "empty", 
"outcast"]): 
        return responses["lonely"] 
    elif any(word in message for word in ["hungry", "starving", "famished", "peckish"]): 
        return responses["hungry"] 
    elif any(word in message for word in ["thirsty", "parched"]): 
        return responses["thirsty"] 
    elif any(word in message for word in ["busy", "occupied", "swamped"]): 
        return responses["busy"] 
    elif any(word in message for word in ["celebration", "party", "anniversary", "congrats", 
"milestone"]): 
        return responses["celebration"] 
    elif any(word in message for word in ["compliment", "kind words", "praise", "cute"]): 
        return responses["compliment"] 
    elif any(word in message for word in ["fitness", "exercise", "workout", "gym", "jogging", 
"training"]): 
        return responses["fitness"] 
    elif any(word in message for word in ["travel", "trip", "vacation", "journey", 
"adventure"]): 
        return responses["travel"] 
    elif any(word in message for word in ["nature", "trees", "hiking", "outdoors", "fresh air", 
"beach", "mountain"]): 
        return responses["nature"] 
    elif any(word in message for word in ["music", "songs", "playlist", "artist", "album"]): 
        return responses["music"] 
    elif any(word in message for word in ["movie", "cinema", "show", "series", "film"]): 
        return responses["movies"] 
    elif any(word in message for word in ["books", "novel", "reading", "author", "story", 
"book"]): 
        return responses["books"] 
 
    elif any(word in message for word in ["family", "mom", "dad", "sibling"]): 
        return responses["family"] 
    elif any(word in message for word in ["neutral", "okay", "alright", "fine"]): 
        return responses["neutral"] 
    elif any(word in message for word in ["useless", "stupid", "idiot"]): 
        return responses["useless"] 
    elif any(word in message for word in ["friend", "pal", "buddies", "friend", "buddy"]): 
        return responses["friends"] 
    elif any(word in message for word in ["overwhelmed", "swamped", "overloaded"]): 
        return responses["overwhelmed"] 
    elif any(word in message for word in ["confused", "puzzled", "baffled"]): 
        return responses["confused"] 
    elif any(word in message for word in ["failures", "defeats", "setbacks"]): 
        return responses["setbacks"] 
    elif any(word in message for word in ["support", "help", "aid"]): 
        return responses["support"] 
    elif any(word in message for word in ["happy", "elated", "joyful"]): 
        return responses["happy"] 
    else: 
        return responses["neutral"] 
 
# Function to generate response based on greeting or mood 
def generate_response(message): 
    greetings = ["hi", "hey", "hello", "hi there", "hey there", "hello there"] 
    greeting_response = "" 
    mood_response = "" 
 
    if any(greeting in message for greeting in greetings): 
        greeting_response = "Hello! How are you feeling today? " 
    else: 
        mood_response = analyze_negative_mood(message) 
 
    return greeting_response, mood_response 
 
# Route to display mood assessment questions 
@app.route('/') 
def home(): 
    return render_template('mood_assessment.html', questions=questions) 
 
@app.route('/analyze', methods=['POST']) 
def analyze(): 
    mood_responses = request.form.to_dict() 
    mood_score = 0 
     
 
    # Analyze responses to calculate mood score 
    for key, response in mood_responses.items(): 
        if response.lower() in ["high", "happy", "yes", "somewhat connected", "very connected"]: 
            mood_score += 1 
        elif response.lower() in ["very low", "low", "sad", "no", "very disconnected", "somewhat disconnected"]: 
            mood_score -= 1 
 
    # Classify mood based on score 
    mood = "happy" if mood_score > 1 else "sad" if mood_score < -1 else "neutral" 
    return redirect(url_for('chat', mood=mood)) 
 
@app.route('/chat/<mood>', methods=['GET', 'POST']) 
def chat(mood): 
    if request.method == 'POST': 
        user_message = request.form['message'] 
         
        # Check if the user wants to quit 
        if user_message.lower() in ["quit", "bye", "goodbye", "exit"]: 
            # Render the final response with a goodbye message instead of returning jsonify 
            greeting_response = "" 
            mood_response = ["Thank you for chatting with me. Take care!", 
"Goodbye! "] 
            return render_template('chat.html', user_message=user_message, 
greeting_response=greeting_response, mood_response=mood_response, mood=mood) 
         
        # Call the function to generate a greeting and mood-based response 
        greeting_response, mood_response = generate_response(user_message) 
         
        # Render the response on the chat page 
        return render_template('chat.html', user_message=user_message, 
greeting_response=greeting_response, mood_response=mood_response, mood=mood) 
     
    # For GET requests, just render the chat page with the mood 
    return render_template('chat.html', mood=mood) 
 
 
if __name__ == '__main__': 
    app.run(debug=True)