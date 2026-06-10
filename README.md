# 📚 Story Relationship Mapper AI

"Never forget who is who again."

An AI-powered reading companion built to extract characters, relationships, and events from books using Groq AI and visualize them using Cytoscape.js. 

## Features
- **PDF Upload:** Processes novels, biographies, and story PDFs.
- **Intelligent Extraction:** Uses PyMuPDF for chunking and Groq LLMs for entity extraction.
- **Interactive Graph:** Visualizes family, friends, enemies, and romantic relationships.
- **Premium UI:** Bootstrap 5, Glassmorphism, Dark mode.

## Setup & Running Locally

1. Clone repository
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your Groq API key in `.env`:
   ```env
   GROQ_API_KEY=your_key_here
   ```
4. Run the app:
   ```bash
   python app.py
   ```

## Deployment on HuggingFace Spaces
This app is Dockerized and ready for HuggingFace Spaces.
Simply upload the code, and HF Spaces will automatically build and run the Docker container.
Ensure you add `GROQ_API_KEY` to the repository secrets.
