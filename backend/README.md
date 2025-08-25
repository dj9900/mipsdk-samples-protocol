# Video Analytics Backend

This is the backend for the Video Analytics application. It is built with Python and FastAPI.

## Setup

1. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   ```

2. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: A `requirements.txt` file will be added in a future step. For now, you can install the dependencies manually as described in the agent's plan.)*

## Running the Application

To run the application, use uvicorn:
```bash
uvicorn main:app --reload
```
The `--reload` flag makes the server restart after code changes.

The application will be available at `http://127.0.0.1:8000`.

## API

### Register a new camera

You can register a new camera by sending a POST request to the `/cameras/` endpoint.

**Example using curl:**
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/cameras/' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Front Door Camera",
  "location": "Entrance",
  "cluster": "Main",
  "ip_address": "192.168.1.100",
  "rtsp_url": "rtsp://user:pass@192.168.1.100/stream1"
}'
```
