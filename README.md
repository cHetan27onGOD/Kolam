# Kolam Generator MVP

A simple web application that generates Kolam patterns using mathematical principles. This educational tool allows users to create traditional Indian Kolam designs by adjusting grid size and pattern type.

## Features

- Generate Kolam patterns with adjustable grid size
- Choose from multiple pattern types (Basic, Flower, Star)
- Real-time SVG rendering
- Responsive design for desktop and mobile devices

## Requirements

- Python 3.6 or higher
- Flask

## Installation

1. Clone this repository or download the source code

2. Create a virtual environment (recommended)
   ```
   python -m venv venv
   ```

3. Activate the virtual environment
   - Windows:
     ```
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install dependencies
   ```
   pip install -r requirements.txt
   ```

## Running the Application

### Local Development

Run the following command to start the development server:

```
python app.py
```

The application will be available at http://localhost:5000/

### Docker

#### Development

```bash
# Build development image
docker build -t kolam-dev -f Dockerfile.dev .

# Run development container
docker run -p 5000:5000 kolam-dev
```

#### Production

```bash
# Build production image
docker build -t kolam-prod .

# Run production container
docker run -p 5000:5000 kolam-prod
```

### Production Mode (without Docker)

For production deployment, you can use Gunicorn (included in requirements.txt):

```
gunicorn app:app
```

## Testing

1. Open the application in your browser at http://localhost:5000
2. Enter a grid size (e.g., 5, 7, or 9) in the input field
3. Click the "Generate" button to see the SVG Kolam pattern

## Troubleshooting Docker

```bash
# Stop a running container
docker stop <container_id>

# View running containers
docker ps

# View container logs
docker logs <container_id>

# Access container shell
docker exec -it <container_id> /bin/sh
```

If the application doesn't start, check that port 5000 isn't already in use by another application.

## How It Works

The application uses pure Python to generate SVG representations of Kolam patterns. The patterns are created using a grid-based approach with mathematical principles to ensure symmetry and aesthetic appeal.

## Project Structure

- `app.py`: Flask application with routes
- `kolam.py`: Core logic for generating Kolam patterns as SVG
- `templates/index.html`: HTML template for the user interface
- `static/style.css`: CSS styles for the application
- `requirements.txt`: List of Python dependencies

## Educational Purpose

This application is designed as an educational tool to demonstrate the intersection of mathematics, art, and cultural heritage through computational methods.