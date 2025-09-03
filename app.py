# app.py
from flask import Flask, render_template, request, jsonify, send_from_directory
import json
import os
from datetime import datetime

app = Flask(__name__)

# In-memory storage for messages (in production, use a database)
messages = []

# Route to serve static files (CSS, JS, images)
@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('.', filename)

# Main routes for HTML pages
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/about.html')
def about():
    return send_from_directory('.', 'about.html')

@app.route('/contact.html')
def contact():
    return send_from_directory('.', 'contact.html')

@app.route('/langs.html')
def langs():
    return send_from_directory('.', 'langs.html')

# API endpoint to handle contact form submissions
@app.route('/api/contact', methods=['POST'])
def submit_contact():
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not all(key in data for key in ('name', 'email', 'subject', 'message')):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Create message object
        message = {
            'id': len(messages) + 1,
            'name': data['name'],
            'email': data['email'],
            'subject': data['subject'],
            'message': data['message'],
            'timestamp': datetime.now().isoformat()
        }
        
        # Store message (in production, save to database)
        messages.append(message)
        
        # In a real application, you would send an email here
        print(f"New message received: {message}")
        
        return jsonify({'success': True, 'message': 'Message received successfully!'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# API endpoint to get all messages (for admin panel)
@app.route('/api/messages', methods=['GET'])
def get_messages():
    return jsonify(messages)

# API endpoint to get portfolio statistics
@app.route('/api/stats', methods=['GET'])
def get_stats():
    stats = {
        'projects': 15,
        'experience': 2,
        'clients': 30,
        'messages': len(messages)
    }
    return jsonify(stats)

# Health check endpoint
@app.route('/api/health')
def health():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    # Create a directory for storing data if it doesn't exist
    if not os.path.exists('data'):
        os.makedirs('data')
    
    print("Starting Portfolio Backend Server...")
    print("Access your portfolio at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)