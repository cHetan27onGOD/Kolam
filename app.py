from flask import Flask, render_template, request
from kolam import generate_kolam  # Make sure kolam.py is in the same folder

app = Flask(__name__)

@app.route('/')
def index():
    """Serve the main UI page with the Kolam generator form."""
    return render_template('index.html', svg=None, grid_size=7, pattern='basic')

@app.route('/generate', methods=['GET', 'POST'])
def generate():
    """Generate a Kolam SVG based on user parameters."""
    # Get parameters from GET or POST
    if request.method == 'POST':
        try:
            grid_size = int(request.form.get('grid_size', 7))
        except ValueError:
            grid_size = 7
        pattern = request.form.get('pattern', 'basic')
    else:  # GET request
        try:
            grid_size = int(request.args.get('grid_size', 7))
        except ValueError:
            grid_size = 7
        pattern = request.args.get('pattern', 'basic')

    # Generate the Kolam SVG
    svg = generate_kolam(grid_size=grid_size, pattern=pattern)

    # Render the SVG in the template
    return render_template('index.html', svg=svg, grid_size=grid_size, pattern=pattern)

if __name__ == '__main__':
    app.run(debug=True)
