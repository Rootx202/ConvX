"""
Flask File Converter Application
Main application file with upload, conversion, and cleanup functionality
"""

from flask import Flask, render_template, request, send_file, jsonify, session, redirect, url_for
from flask_babel import Babel, gettext as _
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import time
from pathlib import Path
from datetime import datetime, timedelta
import threading

from config import (
    UPLOAD_FOLDER, OUTPUT_FOLDER, MAX_FILE_SIZE, 
    ALL_EXTENSIONS, CONVERSION_MAP, CLEANUP_AFTER_HOURS,
    CLEANUP_INTERVAL_MINUTES, SECRET_KEY, DEBUG, LANGUAGES
)
from core import DocumentConverter, DataConverter, ImageConverter

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE
app.config['LANGUAGES'] = LANGUAGES
CORS(app)

def get_locale():
    # Check if language is in session
    if 'language' in session:
        return session['language']
    # Check if language is in cookie/headers
    return request.accept_languages.best_match(app.config['LANGUAGES'].keys())

babel = Babel(app, locale_selector=get_locale)

# Make get_locale available to all templates
@app.context_processor
def inject_get_locale():
    return dict(get_locale=get_locale)

# Ensure directories exist
UPLOAD_FOLDER.mkdir(exist_ok=True)
OUTPUT_FOLDER.mkdir(exist_ok=True)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALL_EXTENSIONS


def get_file_category(extension):
    """Determine file category based on extension"""
    extension = extension.lower()
    
    # Check against categories in config
    # We import ALLOWED_EXTENSIONS from config (it's already imported)
    from config import ALLOWED_EXTENSIONS
    
    for category, extensions in ALLOWED_EXTENSIONS.items():
        if extension in extensions:
            return category
            
    return 'unknown'


def cleanup_old_files():
    """Remove files older than CLEANUP_AFTER_HOURS"""
    try:
        current_time = time.time()
        cutoff_time = current_time - (CLEANUP_AFTER_HOURS * 3600)
        
        for folder in [UPLOAD_FOLDER, OUTPUT_FOLDER]:
            for file_path in folder.iterdir():
                if file_path.is_file():
                    if file_path.stat().st_mtime < cutoff_time:
                        try:
                            file_path.unlink()
                            print(f"Cleaned up: {file_path}")
                        except Exception as e:
                            print(f"Error cleaning {file_path}: {e}")
    except Exception as e:
        print(f"Cleanup error: {e}")


def schedule_cleanup():
    """Schedule periodic cleanup"""
    cleanup_old_files()
    # Schedule next cleanup
    timer = threading.Timer(CLEANUP_INTERVAL_MINUTES * 60, schedule_cleanup)
    timer.daemon = True
    timer.start()


@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')


@app.route('/set_language/<language>')
def set_language(language=None):
    session['language'] = language
    return redirect(request.referrer or url_for('index'))



@app.route('/api/available-conversions/<file_ext>')
def available_conversions(file_ext):
    """Get available conversion formats for a file extension"""
    file_ext = file_ext.lower()
    conversions = CONVERSION_MAP.get(file_ext, [])
    category = get_file_category(file_ext)
    
    return jsonify({
        'success': True,
        'conversions': conversions,
        'category': category
    })


@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Handle file upload and conversion"""
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': _('No file provided')}), 400
        
        file = request.files['file']
        target_format = request.form.get('target_format', '').lower()
        
        if file.filename == '':
            return jsonify({'success': False, 'error': _('No file selected')}), 400

        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'error': _('File type not supported')}), 400
        
        if not target_format:
            return jsonify({'success': False, 'error': _('Target format not specified')}), 400
        
        # Secure filename and get extension
        filename = secure_filename(file.filename)
        
        # Ensure filename has an extension
        if '.' not in filename:
            return jsonify({'success': False, 'error': _('File must have an extension')}), 400
        
        input_ext = filename.rsplit('.', 1)[1].lower()
        
        # Special handling for 'images' format (PDF to images)
        actual_format = target_format
        if target_format == 'images' and input_ext == 'pdf':
            actual_format = 'png'  # Default to PNG for PDF to images conversion
        
        # Validate conversion is supported
        if target_format not in CONVERSION_MAP.get(input_ext, []):
            return jsonify({
                'success': False, 
                'error': _('Conversion from {} to {} is not supported').format(input_ext, target_format)
            }), 400
        
        # Save uploaded file
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_filename = f"{timestamp}_{filename}"
        input_path = UPLOAD_FOLDER / unique_filename
        file.save(input_path)
        
        # Prepare output filename
        output_filename = f"{Path(filename).stem}_converted.{actual_format}"
        output_path = OUTPUT_FOLDER / f"{timestamp}_{output_filename}"
        
        
        # Determine converter based on file category
        # Special case: PDF to images should use image converter
        if input_ext == 'pdf' and actual_format in ('png', 'jpg', 'jpeg'):
            category = 'image'
        else:
            category = get_file_category(input_ext)
        
        # Perform conversion
        if category == 'document':
            success, message = DocumentConverter.convert(
                str(input_path), str(output_path), input_ext, actual_format
            )
        elif category == 'data':
            success, message = DataConverter.convert(
                str(input_path), str(output_path), input_ext, actual_format
            )
        elif category == 'image':
            # Special handling for PDF to images (returns multiple files)
            result = ImageConverter.convert(
                str(input_path), str(output_path), input_ext, actual_format
            )
            
            if len(result) == 3:  # PDF to images case
                success, message, output_files = result
                if success and len(output_files) > 1:
                    # Create a zip file for multiple images
                    import zipfile
                    zip_path = OUTPUT_FOLDER / f"{timestamp}_converted_images.zip"
                    
                    with zipfile.ZipFile(zip_path, 'w') as zipf:
                        for img_file in output_files:
                            zipf.write(img_file, Path(img_file).name)
                    
                    output_path = zip_path
            else:
                success, message = result
        else:
            return jsonify({'success': False, 'error': _('Unknown file category')}), 400

        
        if not success:
            return jsonify({'success': False, 'error': message}), 400
        
        # Return download link
        download_filename = output_path.name
        return jsonify({
            'success': True,
            'message': _('Conversion successful'),
            'download_url': f'/api/download/{download_filename}'
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/download/<filename>')
def download_file(filename):
    """Handle file download"""
    try:
        file_path = OUTPUT_FOLDER / filename
        
        if not file_path.exists():
            return jsonify({'success': False, 'error': _('File not found')}), 404
        
        return send_file(
            file_path,
            as_attachment=True,
            download_name=filename
        )
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'upload_folder': str(UPLOAD_FOLDER),
        'output_folder': str(OUTPUT_FOLDER)
    })


if __name__ == '__main__':
    # Start cleanup scheduler
    print("Starting file cleanup scheduler...")
    schedule_cleanup()
    
    # Run Flask app
    print(f"Starting Flask server on http://localhost:5000")
    app.run(debug=DEBUG, host='0.0.0.0', port=5000)
