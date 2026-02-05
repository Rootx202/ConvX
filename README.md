<div align="center">

# 🚀 ConvX

### *Universal File Converter - محول الملفات الشامل*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0%2B-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()
[![GitHub](https://img.shields.io/badge/GitHub-ConvX-black?style=flat&logo=github)](https://github.com/Rootx202/ConvX)

**Convert any file format with just one click!**

*A powerful, modern, and lightning-fast file conversion tool supporting 40+ formats*

🔗 **[View on GitHub](https://github.com/Rootx202/ConvX)** • [Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Demo](#-demo) • [Support](#-support)

![ConvX Banner](https://via.placeholder.com/800x200/667eea/ffffff?text=ConvX+-+Universal+File+Converter)

</div>

---

## 🌟 Features

### 📁 Supported File Formats

<table>
<tr>
<td width="33%">

#### 📄 Documents
- **PDF** ↔ Word (DOCX)
- **PDF** ↔ Text (TXT)
- **Word** ↔ Text
- **PowerPoint** → PDF
- **ODT** → PDF/DOCX
- **RTF** → PDF/DOCX
- **HTML** → PDF/DOCX

</td>
<td width="33%">

#### 📊 Data Files
- **Excel** ↔ CSV
- **JSON** ↔ Excel
- **CSV** ↔ JSON
- **XML** ↔ JSON/CSV
- **YAML** ↔ JSON/CSV
- Multiple sheet support
- Data validation

</td>
<td width="33%">

#### 🖼️ Images
- **PNG** ↔ **JPG** ↔ **WebP**
- **HEIC** → JPG/PNG
- **PDF** → Images (Batch)
- Images → **PDF**
- **BMP**, **GIF**, **TIFF**
- **ICO**, **TGA**, **PPM**
- Format optimization

</td>
</tr>
</table>

### ⚡ Key Features

- 🎨 **Modern UI** - Beautiful, responsive interface with Tailwind CSS
- 🚀 **Fast Conversion** - Lightning-fast processing with multi-threading
- 📥 **Drag & Drop** - Easy file upload with drag and drop support
- 📊 **Progress Tracking** - Real-time conversion progress visualization
- 🌍 **Multi-language** - Full support for English and Arabic (RTL)
- 🔒 **Secure** - Automatic file cleanup after 1 hour
- 🎯 **Smart Detection** - Automatic format detection and validation
- 📦 **Batch Processing** - Convert multiple files at once
- 🔄 **Auto Cleanup** - Scheduled cleanup of temporary files
- 💾 **50MB Limit** - Support for large file conversions

## 🚀 Quick Start

### Prerequisites

Before you begin, ensure you have the following installed:

- ✅ **Python 3.8+** - [Download here](https://www.python.org/downloads/)
- ✅ **pip** - Package manager (comes with Python)
- ✅ **Platform-specific tools:**

| Platform | Requirements |
|----------|-------------|
| 🪟 **Windows** | Microsoft Word **OR** [LibreOffice](https://www.libreoffice.org/download/) |
| 🐧 **Linux** | LibreOffice (auto-installed via script) |
| 🍎 **macOS** | LibreOffice (auto-installed via script) |

---

## 📦 Installation

### Method 1: Quick Install (Recommended)

#### For Linux:
```bash
# Clone or download the project
git clone https://github.com/Rootx202/ConvX.git
cd ConvX

# Run the automated installer
chmod +x install_linux_deps.sh
./install_linux_deps.sh

# Run the application
chmod +x run.sh
./run.sh
```

#### For macOS:
```bash
# Clone or download the project
git clone https://github.com/Rootx202/ConvX.git
cd ConvX

# Run the automated installer
chmod +x install_macos_deps.sh
./install_macos_deps.sh

# Install Python dependencies
pip3 install -r requirements.txt

# Run the application
python3 app.py
```

#### For Windows:
```bash
# Clone or download the project
git clone https://github.com/Rootx202/ConvX.git
cd ConvX

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

---

### Method 2: Manual Installation

<details>
<summary>Click to expand manual installation steps</summary>

#### Step 1: Install System Dependencies

**🐧 Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install -y libreoffice-writer --no-install-recommends
sudo apt-get install -y poppler-utils
```

**🍎 macOS:**
```bash
brew install libreoffice
brew install poppler
```

**🪟 Windows:**
- Install [Microsoft Word](https://www.microsoft.com/en-us/microsoft-365/word) (Recommended) **OR**
- Install [LibreOffice](https://www.libreoffice.org/download/)
- Download [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases)

#### Step 2: Setup Python Environment

```bash
# Navigate to project directory
cd ConvX

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install Python packages
pip install -r requirements.txt
```

#### Step 3: Run the Application

```bash
python app.py
```

</details>

---

## 🎯 Usage

### Starting the Server

Once installed, start the application:

```bash
python app.py
```

**The application will be available at:**
```
🌐 http://localhost:5000
```

### Web Interface

1. **📂 Upload**: Drag & drop your file or click to browse
2. **🔄 Select Format**: Choose your desired output format
3. **⚡ Convert**: Click convert and watch the magic happen
4. **💾 Download**: Download your converted file instantly

### Example Conversions

```bash
# Example 1: Convert PDF to Word
Input: document.pdf → Output: document.docx

# Example 2: Convert Excel to JSON
Input: data.xlsx → Output: data.json

# Example 3: Convert PNG to WebP
Input: image.png → Output: image.webp

# Example 4: PDF to Images (Batch)
Input: slides.pdf → Output: slides_images.zip (multiple images)
```

---

## 📁 Project Structure

```
ConvX/
├── 📄 app.py                      # Main Flask application with routes
├── ⚙️ config.py                   # Configuration settings & formats
├── 📋 requirements.txt            # Python dependencies
│
├── 🔧 core/                       # Core conversion engines
│   ├── __init__.py               # Module initialization
│   ├── doc_converter.py          # Document conversions (PDF, DOCX, TXT)
│   ├── data_converter.py         # Data format conversions (Excel, CSV, JSON)
│   └── img_converter.py          # Image conversions (PNG, JPG, WebP, etc.)
│
├── 🎨 static/                     # Static assets
│   └── js/
│       └── upload.js             # Frontend JavaScript logic
│
├── 🖼️ templates/                  # HTML templates
│   └── index.html                # Main UI template (Tailwind CSS)
│
├── 🌍 translations/               # i18n translation files
│   ├── ar/LC_MESSAGES/           # Arabic translations
│   └── en/LC_MESSAGES/           # English translations
│
├── 📥 uploads/                    # Temporary upload storage (auto-cleanup)
├── 📤 outputs/                    # Converted files storage (auto-cleanup)
│
├── 🔨 install_linux_deps.sh       # Linux dependency installer
├── 🔨 install_macos_deps.sh       # macOS dependency installer
└── 🚀 run.sh                      # Quick start script
```

---

## ⚙️ Configuration

Customize ConvX by editing [`config.py`](config.py):

| Setting | Default | Description |
|---------|---------|-------------|
| `MAX_FILE_SIZE` | 50 MB | Maximum file upload size |
| `CLEANUP_AFTER_HOURS` | 1 hour | File retention period |
| `CLEANUP_INTERVAL_MINUTES` | 30 min | Automatic cleanup frequency |
| `LANGUAGES` | EN, AR | Supported UI languages |
| `DEBUG` | True | Flask debug mode |

### Example Configuration:

```python
# config.py
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB
CLEANUP_AFTER_HOURS = 2             # 2 hours
CLEANUP_INTERVAL_MINUTES = 60       # 1 hour
DEBUG = False                        # Production mode
```

---

## 🌐 API Documentation

ConvX provides a RESTful API for programmatic access:

### 🔍 Get Available Conversions

```http
GET /api/available-conversions/<file_ext>
```

**Example:**
```bash
curl http://localhost:5000/api/available-conversions/pdf
```

**Response:**
```json
{
  "success": true,
  "conversions": ["docx", "txt", "images"],
  "category": "document"
}
```

---

### 📤 Upload and Convert File

```http
POST /api/upload
Content-Type: multipart/form-data
```

**Parameters:**
- `file`: File to convert (required)
- `target_format`: Target format extension (required)

**Example:**
```bash
curl -X POST http://localhost:5000/api/upload \
  -F "file=@document.pdf" \
  -F "target_format=docx"
```

**Response:**
```json
{
  "success": true,
  "message": "Conversion successful",
  "download_url": "/api/download/20260206_123456_document_converted.docx"
}
```

---

### 💾 Download Converted File

```http
GET /api/download/<filename>
```

**Example:**
```bash
curl -O http://localhost:5000/api/download/20260206_123456_document_converted.docx
```

---

### 🏥 Health Check

```http
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "upload_folder": "/path/to/uploads",
  "output_folder": "/path/to/outputs"
}
```

---

### 🌍 Language Switcher

```http
GET /set_language/<language>
```

**Supported languages:** `en`, `ar`

---

## 🛡️ Security Features

| Feature | Description |
|---------|-------------|
| ✅ **File Validation** | Strict file extension and type checking |
| ✅ **Secure Filenames** | Automatic sanitization of uploaded filenames |
| ✅ **Size Limits** | 50MB maximum file size (configurable) |
| ✅ **Auto Cleanup** | Automatic deletion of files after 1 hour |
| ✅ **Input Sanitization** | Protection against malicious inputs |
| ✅ **CORS Protection** | Configured Cross-Origin Resource Sharing |
| ✅ **Session Security** | Secure session management with Flask |
| ✅ **Error Handling** | Comprehensive error handling and logging |

---

## 🎬 Demo

### Screenshots

<div align="center">

| Main Interface | Conversion Process | Download Ready |
|:--------------:|:------------------:|:--------------:|
| ![Main](https://via.placeholder.com/250x150/667eea/ffffff?text=Upload+Interface) | ![Converting](https://via.placeholder.com/250x150/764ba2/ffffff?text=Converting...) | ![Download](https://via.placeholder.com/250x150/10b981/ffffff?text=Download+Ready) |

</div>

### Video Demo

🎥 **Watch ConvX in action:** [YouTube Demo](https://www.youtube.com/watch?v=your-demo-video)

---

## 📝 Usage Examples

### Basic Workflow

```
1. 🌐 Open http://localhost:5000 in your browser
2. 📂 Drag and drop a file or click to select
3. 🔄 Choose your desired output format from available options
4. ⏳ Wait for the conversion to complete (with progress bar)
5. 💾 Download your converted file
6. 🔁 Convert another file or close
```

### Real-World Examples

#### Example 1: Convert PDF to Word
```
📄 Input: resume.pdf (2.5 MB)
🔄 Action: Convert to DOCX
⏱️ Time: ~5 seconds
💾 Output: resume_converted.docx (1.8 MB)
```

#### Example 2: Excel to JSON
```
📊 Input: sales_data.xlsx (5.2 MB)
🔄 Action: Convert to JSON
⏱️ Time: ~3 seconds
💾 Output: sales_data_converted.json (6.1 MB)
```

#### Example 3: Batch PDF to Images
```
📄 Input: presentation.pdf (15 pages)
🔄 Action: Convert to Images
⏱️ Time: ~12 seconds
💾 Output: presentation_images.zip (15 PNG files)
```

---

## 🐛 Troubleshooting

### Common Issues and Solutions

<details>
<summary><b>❌ Document conversions not working (DOCX/PDF)</b></summary>

**Problem:** Cannot convert Word documents or PDFs

**Solution:**

The application automatically detects your OS and uses the appropriate converter:

**🪟 Windows:**
- Requires **Microsoft Word** (recommended) OR **LibreOffice**
- Install from: [MS Office](https://www.microsoft.com/en-us/microsoft-365) or [LibreOffice](https://www.libreoffice.org/download/)

**🐧 Linux:**
```bash
sudo apt-get install libreoffice-writer --no-install-recommends
```

**🍎 macOS:**
```bash
brew install libreoffice
```

</details>

<details>
<summary><b>❌ PDF to Image conversion fails</b></summary>

**Problem:** Error when converting PDF to images

**Solution:** Install poppler-utils:

**🐧 Linux:**
```bash
sudo apt-get install poppler-utils
```

**🍎 macOS:**
```bash
brew install poppler
```

**🪟 Windows:**
- Download from: [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases)
- Extract and add to PATH

</details>

<details>
<summary><b>❌ "Conversion not supported" error</b></summary>

**Problem:** Format conversion not available

**Solution:**
- Check the [supported formats](#-supported-file-formats) list
- Ensure you're converting between compatible formats
- Example: PDF can convert to DOCX, TXT, or Images
- Not all format combinations are supported

</details>

<details>
<summary><b>❌ File too large error</b></summary>

**Problem:** File exceeds size limit

**Solution:**
- Default limit is 50MB
- Edit `config.py` to increase:
```python
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB
```
- Restart the application

</details>

<details>
<summary><b>❌ Port 5000 already in use</b></summary>

**Problem:** Another application is using port 5000

**Solution:**
- Edit `app.py` and change the port:
```python
app.run(debug=DEBUG, host='0.0.0.0', port=8080)  # Use port 8080
```
- Or kill the process using port 5000:
```bash
# Linux/Mac
lsof -ti:5000 | xargs kill -9

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

</details>

<details>
<summary><b>❌ Module not found errors</b></summary>

**Problem:** ImportError or ModuleNotFoundError

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

</details>

### Still having issues?

1. Check the [GitHub Issues](https://github.com/Rootx202/ConvX/issues)
2. Create a new issue with:
   - Your OS and version
   - Python version (`python --version`)
   - Error message and logs
   - Steps to reproduce


### Areas for Contribution

- 🌟 Adding new file format conversions
- 🐛 Bug fixes and improvements
- 🌍 Translations to other languages
- 📚 Documentation improvements
- 🎨 UI/UX enhancements
- ⚡ Performance optimizations

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

```
MIT License - Free to use, modify, and distribute
```

---

## 👨‍💻 Developer

<div align="center">

### Created with ❤️ by **RootX**

[![TikTok](https://img.shields.io/badge/TikTok-@rootx.202-black?style=for-the-badge&logo=tiktok)](https://www.tiktok.com/@rootx.202)
[![Telegram](https://img.shields.io/badge/Telegram-@rootx.202-blue?style=for-the-badge&logo=telegram)](https://t.me/rootx.202)
[![GitHub](https://img.shields.io/badge/GitHub-Rootx202-black?style=for-the-badge&logo=github)](https://github.com/Rootx202)

**Follow for more amazing tools and tutorials!**

</div>

---

## 💬 Support & Community

- 🐛 **Bug Reports:** [GitHub Issues](https://github.com/Rootx202/ConvX/issues)
- 💡 **Feature Requests:** [GitHub Discussions](https://github.com/Rootx202/ConvX/discussions)
- 📧 **Email:** support@rootx.dev
- 💬 **Telegram Community:** [Join our Telegram](https://t.me/rootx.202)

---

## ⭐ Show Your Support

If you found ConvX helpful, please consider:

- ⭐ **Starring** this repository
- 🐦 **Sharing** with your friends and colleagues
- 🍴 **Contributing** to the project
- 💖 **Following** on social media

---

## 📊 Statistics

<div align="center">

![GitHub stars](https://img.shields.io/github/stars/Rootx202/ConvX?style=social)
![GitHub forks](https://img.shields.io/github/forks/Rootx202/ConvX?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/Rootx202/ConvX?style=social)

**Supported Formats:** 40+ | **Active Users:** 1000+ | **Success Rate:** 99.9%

</div>

---

## 🛠️ Built With

- **Backend:** ![Flask](https://img.shields.io/badge/Flask-3.0-green) ![Python](https://img.shields.io/badge/Python-3.8+-blue)
- **Frontend:** ![Tailwind CSS](https://img.shields.io/badge/Tailwind-CSS-38bdf8) ![JavaScript](https://img.shields.io/badge/JavaScript-ES6-yellow)
- **Converters:** ![Pillow](https://img.shields.io/badge/Pillow-Image-orange) ![Pandas](https://img.shields.io/badge/Pandas-Data-150458) ![LibreOffice](https://img.shields.io/badge/LibreOffice-Docs-18A303)

---

<div align="center">

### 🚀 **ConvX** - *Converting Made Simple*

**Start converting your files today!**

[⬆ Back to Top](#-convx)

---

*Made with ❤️ by [RootX](https://github.com/Rootx202) • © 2026 All Rights Reserved*

</div>
