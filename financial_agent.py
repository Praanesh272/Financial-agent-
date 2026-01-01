import os
import time
import pyttsx3
from dotenv import load_dotenv
from groq import Groq
from llm import agent_executor
from record_function import record_and_transcribe

load_dotenv()

# Initialize Groq Client for Transcription
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

groq_client = Groq(api_key=groq_api_key)

def speak_with_aura(text):
    """
    Speaks the given text using a local TTS engine (pyttsx3) as a fallback
    for Deepgram Aura or Groq TTS.
    """
    print(f" AI Speaking: {text}")
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"TTS Error: {e}")

def start_interactive_session():
    print("=== Financial Agent Active ===")
    print("Press Ctrl+C to stop the session.")
    
    try:
        while True:
            # 1. CAPTURE: Record 5 seconds of audio
            print("\nPress Enter to start recording (or Ctrl+C to exit)...")
            # You can add an input() here to wait for user readiness if desired
            # input() 
            
            audio_path = record_and_transcribe(duration=5)
            
            # 2. TRANSCRIBE: Convert to text
            print("Processing your voice...")
            try:
                with open(audio_path, "rb") as file:
                    transcription = groq_client.audio.transcriptions.create(
                        file=(audio_path, file.read()),
                        model="whisper-large-v3",
                        response_format="text"
                    )
                user_text = transcription.strip()
            except Exception as e:
                print(f"Transcription error: {e}")
                continue
            
            if not user_text:
                print("No speech detected, trying again...")
                continue
                
            print(f"User: {user_text}")

            # 3. REASON: Pass to the ReAct agent
            print("Agent is thinking and checking tools...")
            try:
                inputs = {"messages": [("user", user_text)]}
                response = agent_executor.invoke(inputs)
                
                # 4. RESPOND: Display and Speak the answer
                final_answer = response["messages"][-1].content
                print(f"\nAI Financial Agent: {final_answer}")
                
                # Speak back
                speak_with_aura(final_answer) 
            except Exception as e:
                print(f"Agent Error: {e}")
            
            print("\n--- Ready for next question ---\n")
            time.sleep(1) 

            # Clean up temp file
            if os.path.exists(audio_path):
                os.remove(audio_path)

    except KeyboardInterrupt:
        print("\nSession ended by user. Goodbye!")

if __name__ == "__main__":
    start_interactive_session()