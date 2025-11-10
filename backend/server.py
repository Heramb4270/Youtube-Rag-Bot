from flask import Flask, request, jsonify
from langchain_google_genai import ChatGoogleGenerativeAI
from flask_cors import CORS
from rag_setup.youtube_api_rag import Youtube_Video

#sertup flask cors
app = Flask(__name__)

CORS(app) 


youtube_rag = None  # Global variable to hold the Youtube_Video instance
@app.route('/verify-api-key', methods=['POST'])
def test_api_key():
    data = request.json
    api_key = data.get('api_key')
    api_key_valid = validate_gemini_key(api_key)
    if not api_key_valid:
        return jsonify({'Error': 'Invalid API Key'}), 400
    return jsonify({'valid': api_key_valid})


@app.route('/process-video', methods=['POST'])
def process_video():
    data = request.json
    yt_url = data.get('youtube_url')
    
    if not yt_url:
        return jsonify({'error': 'youtube_url is a required field.'}), 400
    
    # Extract video ID from URL
    try:
        if 'v=' in yt_url:
            video_id = yt_url.split("v=")[1].split("&")[0]
        elif 'youtu.be/' in yt_url:
            video_id = yt_url.split("youtu.be/")[1].split("?")[0]
        else:
            return jsonify({'error': 'Invalid YouTube URL format.'}), 400
    except:
        return jsonify({'error': 'Invalid YouTube URL format.'}), 400

    try:
        global youtube_rag
        youtube_rag = Youtube_Video(video_id)
        return jsonify({'message': 'Video processed successfully.'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message')
    api_key = data.get('api_key')

    if not message:
        return jsonify({'error': 'message is a required field.'}), 400

    try:
        global youtube_rag
        if youtube_rag is None:
            return jsonify({'error': 'No video has been processed yet.'}), 400
        
        answer = youtube_rag.get_answer(youtube_rag.video_id, message, api_key)
        return jsonify({'response': answer})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/ask', methods=['POST'])
def ask_question():
    data = request.json
    video_id = data.get('video_id')
    question = data.get('question')

    if not video_id or not question:
        return jsonify({'error': 'video_id and question are required fields.'}), 400

    try:
        global youtube_rag
        if youtube_rag is None or youtube_rag.video_id != video_id:
            youtube_rag = Youtube_Video(video_id)
        
        answer = youtube_rag.get_answer(video_id, question)
        return jsonify({'answer': answer})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    

def validate_gemini_key(api_key: str) -> bool:
    try:
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=api_key)
        _ = llm.invoke("Hello")  # quick ping
        return True
    except Exception as e:
        print("Invalid Gemini key:", e)
        return False

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    