# Web Chat Bot with Gemini + Hugging Face

## Description
A Streamlit chatbot that lets you ask questions about any website URL using Google gemini-2.0-flash and Hugging Face embeddings. The app auto-downloads the embedding model if not available locally and stores it in the models/ folder (ignored in Git).

## Setup
1. Create a `.env` file in the project root with your keys:
```
GOOGLE_API_KEY=your_google_api_key_here
HUGGINGFACEHUB_API_TOKEN=your_huggingface_token_here
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the Streamlit app:
```bash
streamlit run app.py
```

## Features
- Enter a website URL, click "Process Website", then ask questions
- Uses FAISS for retrieval and Gemini for answers
- Keep .env secret and models/ folder is ignored in Git
- Recommended Python 3.10+

## Dependencies
- streamlit
- sentence-transformers
- faiss-cpu
- langchain
- langchain-google-genai
- validators
- python-dotenv
- torch
- torchvision
- torchaudio

## License
For learning and experimentation purposes.