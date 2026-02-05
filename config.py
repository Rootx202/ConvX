import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent

# Upload and output directories
UPLOAD_FOLDER = BASE_DIR / 'uploads'
OUTPUT_FOLDER = BASE_DIR / 'outputs'

# Create directories if they don't exist
UPLOAD_FOLDER.mkdir(exist_ok=True)
OUTPUT_FOLDER.mkdir(exist_ok=True)

# Maximum file size: 50MB
MAX_FILE_SIZE = 50 * 1024 * 1024

# Allowed file extensions by category
ALLOWED_EXTENSIONS = {
    'document': {'pdf', 'docx', 'doc', 'txt', 'pptx', 'odt', 'rtf', 'html'},
    'data': {'xlsx', 'xls', 'csv', 'json', 'xml', 'yaml'},
    'image': {'png', 'jpg', 'jpeg', 'webp', 'heic', 'bmp', 'gif', 'tiff', 'ico', 'icns', 'ppm', 'tga'}
}

# All allowed extensions (flattened)
ALL_EXTENSIONS = set()
for extensions in ALLOWED_EXTENSIONS.values():
    ALL_EXTENSIONS.update(extensions)

# Conversion mappings - what each format can be converted to
CONVERSION_MAP = {
    # Documents
    'pdf': ['docx', 'txt', 'images'],
    'docx': ['pdf', 'txt'],
    'doc': ['pdf', 'txt'],
    'txt': ['pdf', 'docx'],
    'pptx': ['pdf'],
    'odt': ['pdf', 'docx', 'txt'],
    'rtf': ['pdf', 'docx', 'txt'],
    'html': ['pdf', 'docx', 'txt'],
    
    # Data
    'xlsx': ['csv', 'json', 'xml', 'yaml'],
    'xls': ['csv', 'json', 'xml', 'yaml'],
    'csv': ['xlsx', 'json', 'xml', 'yaml'],
    'json': ['xlsx', 'csv', 'xml', 'yaml'],
    'xml': ['json', 'csv', 'xlsx', 'yaml'],
    'yaml': ['json', 'csv', 'xlsx', 'xml'],
    
    # Images
    'png': ['jpg', 'webp', 'pdf', 'ico', 'bmp', 'tiff'],
    'jpg': ['png', 'webp', 'pdf', 'ico', 'bmp', 'tiff'],
    'jpeg': ['png', 'webp', 'pdf', 'ico', 'bmp', 'tiff'],
    'webp': ['png', 'jpg', 'pdf', 'ico', 'bmp', 'tiff'],
    'heic': ['png', 'jpg', 'pdf', 'ico', 'bmp', 'tiff'],
    'bmp': ['png', 'jpg', 'pdf', 'ico', 'tiff'],
    'gif': ['png', 'jpg', 'pdf', 'ico', 'bmp', 'tiff'],
    'tiff': ['png', 'jpg', 'pdf', 'ico', 'bmp'],
    'ico': ['png', 'jpg', 'pdf', 'webp'],
    'icns': ['png', 'jpg', 'pdf', 'webp'],
    'ppm': ['png', 'jpg', 'pdf'],
    'tga': ['png', 'jpg', 'pdf'],
}

# File cleanup settings
CLEANUP_AFTER_HOURS = 1  # Clean files older than 1 hour
CLEANUP_INTERVAL_MINUTES = 30  # Run cleanup every 30 minutes

# Flask settings
SECRET_KEY = os.urandom(24)
DEBUG = True
LANGUAGES = {'en': 'English', 'ar': 'Arabic'}
