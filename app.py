"""
Flask application for Kolam Generator.
Provides web interface to generate Kolam patterns as SVG.
"""
from flask import Flask, render_template, request, jsonify
from kolam import generate_kolam

app = Flask(__name__)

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
        
        # Generate the SVG
        svg = generate_kolam(grid_size=grid_size, pattern=pattern)
        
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
