import sounddevice as sd
from scipy.io.wavfile import write
import os

def record_and_transcribe(duration=5, fs=16000):
    """
    fs: 16000Hz is the optimal sample rate for Whisper.
    duration: Seconds to record.
    """
    print(f"Listening for {duration} seconds...")
    
    # Record audio data from the microphone
    # We use mono (1 channel) and int16 format
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()  # Wait until recording is finished
    
    # Save the recording to a temporary file
    temp_filename = "user_input.wav"
    write(temp_filename, fs, recording)
    
    # Pass this file to your existing Groq function
    # return run_financial_agent(temp_filename)
    print("Recording saved and ready for transcription.")
    return temp_filename