import json
import os
import hashlib

def load_json(filepath):
    """Load JSON data from a file."""
    if not os.path.exists(filepath):
        return {}
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_json(filepath, data):
    """Save dictionary data to a JSON file."""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        print(f"Error saving JSON: {e}")
        return False

def generate_id(text):
    """Generate a unique ID based on text content."""
    return hashlib.md5(text.encode()).hexdigest()
