from dotenv import load_dotenv
load_dotenv()

#VoiceBot UI with Gradio
import os
import gradio as gr

from Doctor_Brain import encode_image, analyze_image_with_query
from Patient_Voice import record_audio, transcribe_with_groq
from Doctor_Voice import text_to_speech_with_gtts, text_to_speech_with_elevenlabs

load_dotenv()

system_prompt="""You have to act as a professional doctor, i know you are not but this is for learning purpose. 
            What's in this image?. Do you find anything wrong with it medically? 
            If you make a differential, suggest some remedies for them and also you can tell them the medicine name as well. Donot add any numbers or special characters in 
            your response. Your response should be in one long paragraph. Also always answer as if you are answering to a real person.
            Donot say 'In the image I see' but say 'With what I see, I think you have ....'
            Dont respond as an AI model in markdown, your answer should mimic that of an actual doctor not an AI bot, 
            Keep your answer concise (max 2 sentences). No preamble, start your answer right away please"""


def process_inputs(audio_filepath, image_filepath):
    speech_to_text_output = transcribe_with_groq(GROQ_API_KEY=os.environ.get("GROQ_API_KEY"), 
                                                 audio_filepath=audio_filepath,
                                                 stt_model="whisper-large-v3")

    # Handle the image input
    if image_filepath:
        doctor_response = analyze_image_with_query(query=system_prompt+speech_to_text_output, encoded_image=encode_image(image_filepath), model="meta-llama/llama-4-scout-17b-16e-instruct") #model="meta-llama/llama-4-maverick-17b-128e-instruct") 
    else:
        doctor_response = "No image provided for me to analyze"

    voice_of_doctor = text_to_speech_with_elevenlabs(input_text=doctor_response, output_filepath="final.mp3") 

    return speech_to_text_output, doctor_response, voice_of_doctor


#Create the interface

# iface = gr.Interface(
#     fn=process_inputs,
#     inputs=[
#         gr.Audio(sources=["microphone"], type="filepath"),
#         gr.Image(type="filepath")
#     ],
#     outputs=[
#         gr.Textbox(label="Speech to Text"),
#         gr.Textbox(label="Doctor's Response"),
#         gr.Audio("Temp.mp3")
#     ],
#     title="AI Doctor with Vision and Voice"
# )

# iface.launch(debug=True,share=True)


import gradio as gr

# Keep your original process_inputs function
# def process_inputs(audio_path, image_path): ...

with gr.Blocks(theme=gr.themes.Soft()) as iface:
    gr.HTML(
        """
        <div style="text-align:center; margin-bottom:20px; background:#FDF3E7; padding:15px; border-radius:12px; border:4px solid #D4A373;">
            <div style="border:4px double #B5651D; padding:10px; border-radius:10px; background:#FFF8F0;">
                <img src="sushruta.jpg" alt="AI Doctor" style="max-width:100%; border-radius:12px; box-shadow: 0px 0px 10px rgba(0,0,0,0.3);">
                <h1 style="color:#6B2E1A; margin-top:15px; font-family:'Noto Serif', serif;">🏥  AI Doctor with Vision & Voice 👨‍⚕️</h1>
                <p style="font-size:16px; color:#4E342E; font-family:'Noto Serif', serif;">
                    Welcome to <b>AI Doctor</b> — your friendly, virtual healthcare assistant with an Indian cultural touch.  
                    Speak about your symptoms 🎤, share an image 📷, and receive instant AI-powered feedback.  
                    Inspired by traditional Indian values of care & compassion.
                </p>
            </div>
        </div>
        """
    )

    with gr.Row():
        with gr.Column():
            audio_input = gr.Audio(sources=["microphone"], type="filepath", label="🎤 Describe Your Symptoms")
            image_input = gr.Image(type="filepath", label="📷 Upload Medical Image (optional)")
        
        with gr.Column():
            speech_text = gr.Textbox(label="🗒️ Speech to Text", interactive=False)
            doctor_response = gr.Textbox(label="💬 Doctor's Response", interactive=False)
            audio_response = gr.Audio(label="🔊 Listen to Doctor", type="filepath")
            gr.HTML(
                """
                <div style="text-align:center; margin-top:10px; font-size:18px; color:#8B0000; font-family:'Noto Sans Devanagari', serif; font-weight:bold;">
                    "ॐ सर्वे भवन्तु सुखिनः<br>
                    सर्वे सन्तु निरामयाः"
                </div>
                """
            )

    # Connect your function to the UI
    gr.Button("🩺 Diagnose Now").click(
        fn=process_inputs,
        inputs=[audio_input, image_input],
        outputs=[speech_text, doctor_response, audio_response]
    )

iface.launch(debug=True)

# http://127.0.0.1:7860
