# AI Medical Chatbot with Voice & Vision
An AI-powered medical chatbot that supports voice and vision interactions.
It uses Groq AI for natural language understanding and ElevenLabs (or GTTS + SpeechRecognition) for text-to-speech and voice features.

1.Features
-> Voice input & output for patient interaction
-> Vision support (image-based queries)
-> Medical query answering powered by Groq AI
-> Speech synthesis with ElevenLabs / GTTS
-> Simple and interactive Gradio interface

2.Install Required Libraries
pip install base64 groq logging SpeechRecognition pydub gTTS elevenlabs subprocess platform gradio

3.API Keys Setup
You’ll need API keys for:
->Groq AI
->ElevenLabs
Create a .env file in the project root and add:
GROQ_API_KEY=your_groq_api_key_here
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here

4.Usage
Run the chatbot with: gardio_app.py

5.Notes
Ensure your microphone and speakers are properly configured for voice interaction.
For ElevenLabs TTS, make sure your API key has sufficient credits.
This chatbot is a prototype and should not be used as a substitute for professional medical advice.
