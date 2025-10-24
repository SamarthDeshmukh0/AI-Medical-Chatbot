# AI Medical Chatbot with Voice & Vision
An AI-powered medical chatbot that supports voice and vision interactions.
It uses Groq AI for natural language understanding and ElevenLabs (or GTTS + SpeechRecognition) for text-to-speech and voice features.

1.Features
<br>
-> Voice input & output for patient interaction
<br>
-> Vision support (image-based queries)
<br>
-> Medical query answering powered by Groq AI
<br>
-> Speech synthesis with ElevenLabs / GTTS
<br>
-> Simple and interactive Gradio interface
<br>
<br>

2.Install Required Libraries:
<br>
pip install base64 groq logging SpeechRecognition pydub gTTS elevenlabs subprocess platform gradio
<br>
<br>
3.API Keys Setup:
<br>
You’ll need API keys for:
<br>
->Groq AI
<br>
->ElevenLabs
<br>
<br>
Create a .env file in the project root and add:
<br>
GROQ_API_KEY=your_groq_api_key_here
<br>
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
<br><br>
4.Usage:
<br>
Run the chatbot with: gardio_app.py
<br>
<br>
5.Notes
<br>
Ensure your microphone and speakers are properly configured for voice interaction.
<br>
For ElevenLabs TTS, make sure your API key has sufficient credits.
<br>
This chatbot is a prototype and should not be used as a substitute for professional medical advice.
