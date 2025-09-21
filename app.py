"""
Flask application for Kolam Generator.
Provides web interface to generate Kolam patterns as SVG.
"""
import os
import base64
from flask import Flask, render_template, request, jsonify
from kolam import generate_kolam

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max upload size
app.config['UPLOAD_EXTENSIONS'] = ['.jpg', '.jpeg', '.png']

@app.route('/')
def index():
    """Render the main page with the form."""
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    """Generate a Kolam SVG based on form input."""
    try:
        # Get form data
        grid_size = int(request.form.get('grid_size', 7))
        pattern = request.form.get('pattern', 'basic')
        
        # Validate input
        if grid_size < 3 or grid_size > 21:
            grid_size = 7  # Default if out of range
        
        # Handle image upload for custom pattern
        image_data = None
        if pattern == 'custom' and 'image' in request.files:
            uploaded_file = request.files['image']
            if uploaded_file.filename != '':
                # Check file extension
                file_ext = os.path.splitext(uploaded_file.filename)[1].lower()
                if file_ext in app.config['UPLOAD_EXTENSIONS']:
                    # Read and encode the image
                    image_bytes = uploaded_file.read()
                    image_data = base64.b64encode(image_bytes).decode('utf-8')
        
        # Generate the SVG
        svg = generate_kolam(grid_size=grid_size, pattern=pattern, image_data=image_data)
        
        # Return the SVG as JSON
        return jsonify({
            'success': True,
            'svg': svg
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
