import os
import json
from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
from services.pdf_service import PDFService
from services.llm_service import LLMService
from services.graph_service import GraphService

api_bp = Blueprint('api', __name__)

# In-memory storage for MVP
session_data = {
    "characters": [],
    "relationships": [],
    "events": [],
    "graph_service": GraphService()
}

@api_bp.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    if file and file.filename.endswith('.pdf'):
        filename = secure_filename(file.filename)
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Process PDF
        text, pages = PDFService.extract_text(filepath)
        chunks = PDFService.chunk_text(text)
        
        # For MVP, just process first 2 chunks to avoid long waits/rate limits
        llm = LLMService()
        for chunk in chunks[:2]: 
            extracted = llm.extract_entities_and_relationships(chunk)
            session_data["characters"].extend(extracted.get("characters", []))
            session_data["relationships"].extend(extracted.get("relationships", []))
            session_data["events"].extend(extracted.get("events", []))
            
            session_data["graph_service"].add_characters(extracted.get("characters", []))
            session_data["graph_service"].add_relationships(extracted.get("relationships", []))
            
        return jsonify({"message": "File processed successfully", "chunks_processed": min(len(chunks), 2)})
        
    return jsonify({"error": "Invalid file type"}), 400

@api_bp.route('/graph-data', methods=['GET'])
def get_graph_data():
    return jsonify(session_data["graph_service"].get_cytoscape_data())

@api_bp.route('/analytics', methods=['GET'])
def get_analytics():
    return jsonify(session_data["graph_service"].get_analytics())

@api_bp.route('/characters', methods=['GET'])
def get_characters():
    return jsonify(session_data["characters"])
