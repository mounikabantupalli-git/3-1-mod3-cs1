from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import logging
from dotenv import load_dotenv
from rag_engine import RAGEngine
from document_processor import DocumentProcessor

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Initialize components
rag_engine = RAGEngine()
doc_processor = DocumentProcessor()

# Create uploads directory if it doesn't exist
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'RAG Document Assistant'
    }), 200

@app.route('/upload', methods=['POST'])
def upload_document():
    """Upload and process a PDF document"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        if not file.filename.lower().endswith('.pdf'):
            return jsonify({'error': 'Only PDF files are supported'}), 400

        # Save file
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        logger.info(f"File saved: {filepath}")

        # Process document
        chunks = doc_processor.process_pdf(filepath)

        # Add to RAG engine
        rag_engine.add_documents(chunks)

        logger.info(f"Document {file.filename} processed successfully with {len(chunks)} chunks")

        return jsonify({
            'success': True,
            'message': f'Document uploaded and processed successfully',
            'filename': file.filename,
            'chunks': len(chunks)
        }), 200

    except Exception as e:
        logger.error(f"Error uploading document: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/ask', methods=['POST'])
def ask_question():
    """Ask a question about uploaded documents"""
    try:
        data = request.json
        if not data or 'question' not in data:
            return jsonify({'error': 'Question is required'}), 400

        question = data['question']
        logger.info(f"Question received: {question}")

        # Retrieve context and generate answer
        context = rag_engine.retrieve_context(question)
        answer = rag_engine.generate_answer(question, context)

        return jsonify({
            'answer': answer,
            'context': context,
            'question': question
        }), 200

    except Exception as e:
        logger.error(f"Error processing question: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/clear', methods=['POST'])
def clear_documents():
    """Clear all documents from the system"""
    try:
        rag_engine.clear()
        return jsonify({
            'success': True,
            'message': 'All documents cleared successfully'
        }), 200
    except Exception as e:
        logger.error(f"Error clearing documents: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/stats', methods=['GET'])
def get_stats():
    """Get system statistics"""
    try:
        collection = rag_engine.collection
        count = collection.count()
        return jsonify({
            'document_count': count,
            'status': 'active'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(
        debug=os.getenv('FLASK_ENV') == 'development',
        host='0.0.0.0',
        port=port
    )