"""
Document Converter Module
Handles conversions: PDF ↔ Word ↔ Text
Cross-platform support for Windows, Linux, and macOS
"""

import os
import platform
import subprocess
import shutil
from pathlib import Path
from pdf2docx import Converter as PDFToWordConverter
from docx import Document
import PyPDF2
from flask_babel import gettext as _


class DocumentConverter:
    """Handles all document-related conversions with cross-platform support"""
    
    @staticmethod
    def _get_system():
        """Get current operating system"""
        return platform.system()
    
    @staticmethod
    def _is_libreoffice_installed():
        """Check if LibreOffice is installed"""
        # Try common LibreOffice executables
        executables = ['soffice', 'libreoffice']
        for exe in executables:
            if shutil.which(exe):
                return True
        return False
    
    @staticmethod
    def _convert_with_libreoffice(input_path, output_dir, output_format='pdf'):
        """Convert document using LibreOffice (Linux/macOS)"""
        try:
            # Find LibreOffice executable
            soffice = shutil.which('soffice') or shutil.which('libreoffice')
            
            if not soffice:
                return False, _("LibreOffice is not installed. Please install it:\n" \
                                "  Linux: sudo apt-get install libreoffice-writer\n" \
                                "  macOS: brew install libreoffice")
            
            # Ensure output directory exists
            Path(output_dir).mkdir(parents=True, exist_ok=True)
            
            # Run LibreOffice conversion
            cmd = [
                soffice,
                '--headless',
                '--convert-to', output_format,
                '--outdir', str(output_dir),
                str(input_path)
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.returncode == 0:
                return True, _("Conversion successful")
            else:
                return False, _("LibreOffice conversion failed: {}").format(result.stderr)
                
        except subprocess.TimeoutExpired:
            return False, _("Conversion timeout (>60s)")
        except Exception as e:
            return False, _("LibreOffice error: {}").format(str(e))
    
    @staticmethod
    def _convert_with_docx2pdf(input_path, output_path):
        """Convert document using docx2pdf (Windows)"""
        try:
            import docx2pdf
            docx2pdf.convert(str(input_path), str(output_path))
            return True, _("Conversion successful")
        except Exception as e:
            error_msg = str(e)
            if "not implemented" in error_msg.lower() or "linux" in error_msg.lower():
                return False, _("docx2pdf only works on Windows. Use LibreOffice on Linux/macOS.")
            return False, _("docx2pdf error: {}").format(error_msg)
    
    @staticmethod
    def pdf_to_word(input_path, output_path):
        """Convert PDF to Word (DOCX)"""
        try:
            cv = PDFToWordConverter(str(input_path))
            cv.convert(str(output_path))
            cv.close()
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def word_to_pdf(input_path, output_path):
        """Convert Word (DOCX) to PDF - Cross-platform"""
        system = DocumentConverter._get_system()
        
        # Try docx2pdf first on Windows
        if system == 'Windows':
            success, message = DocumentConverter._convert_with_docx2pdf(input_path, output_path)
            if success:
                return True, message
            # If docx2pdf fails on Windows, try LibreOffice as fallback
        
        # Use LibreOffice on Linux/macOS (or as Windows fallback)
        if DocumentConverter._is_libreoffice_installed():
            output_dir = Path(output_path).parent
            input_file = Path(input_path)
            
            success, message = DocumentConverter._convert_with_libreoffice(
                input_path, output_dir, 'pdf'
            )
            
            if success:
                # LibreOffice creates output with same name as input
                expected_output = output_dir / f"{input_file.stem}.pdf"
                if expected_output.exists() and expected_output != Path(output_path):
                    expected_output.rename(output_path)
                return True, _("Conversion successful")
            return False, message
        else:
            return False, _("No PDF converter available. Install:\n" \
                            "  Windows: Microsoft Word OR LibreOffice\n" \
                            "  Linux: sudo apt-get install libreoffice-writer\n" \
                            "  macOS: brew install libreoffice")
    
    @staticmethod
    def pdf_to_text(input_path, output_path):
        """Extract text from PDF"""
        try:
            with open(input_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text_content = []
                
                for page in pdf_reader.pages:
                    text_content.append(page.extract_text())
                
                full_text = '\n\n'.join(text_content)
                
                with open(output_path, 'w', encoding='utf-8') as txt_file:
                    txt_file.write(full_text)
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def word_to_text(input_path, output_path):
        """Extract text from Word document"""
        try:
            doc = Document(input_path)
            text_content = []
            
            for para in doc.paragraphs:
                if para.text.strip():
                    text_content.append(para.text)
            
            full_text = '\n\n'.join(text_content)
            
            with open(output_path, 'w', encoding='utf-8') as txt_file:
                txt_file.write(full_text)
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def text_to_word(input_path, output_path):
        """Convert text file to Word document"""
        try:
            with open(input_path, 'r', encoding='utf-8') as txt_file:
                text_content = txt_file.read()
            
            doc = Document()
            
            # Split by double newlines to preserve paragraphs
            paragraphs = text_content.split('\n\n')
            for para_text in paragraphs:
                if para_text.strip():
                    doc.add_paragraph(para_text.strip())
            
            doc.save(output_path)
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def text_to_pdf(input_path, output_path):
        """Convert text to PDF - Cross-platform"""
        system = DocumentConverter._get_system()
        
        # Strategy 1: Convert TXT -> DOCX -> PDF
        try:
            # First convert to Word
            temp_docx = str(Path(output_path).parent / f"{Path(input_path).stem}_temp.docx")
            success, message = DocumentConverter.text_to_word(input_path, temp_docx)
            
            if not success:
                return False, message
            
            # Then convert Word to PDF (uses cross-platform logic)
            success, message = DocumentConverter.word_to_pdf(temp_docx, output_path)
            
            # Clean up temp file
            if os.path.exists(temp_docx):
                os.remove(temp_docx)
            
            return success, message
            
        except Exception as e:
            # Clean up temp file on error
            if os.path.exists(temp_docx):
                os.remove(temp_docx)
            return False, _("Error: {}").format(str(e))
    

    @staticmethod
    def universal_to_pdf(input_path, output_path):
        """Convert any supported document to PDF using LibreOffice"""
        if DocumentConverter._is_libreoffice_installed():
            output_dir = Path(output_path).parent
            input_file = Path(input_path)
            
            success, message = DocumentConverter._convert_with_libreoffice(
                input_path, output_dir, 'pdf'
            )
            
            if success:
                # LibreOffice creates output with same name as input
                expected_output = output_dir / f"{input_file.stem}.pdf"
                if expected_output.exists() and expected_output != Path(output_path):
                    if Path(output_path).exists():
                         Path(output_path).unlink()
                    expected_output.rename(output_path)
                return True, _("Conversion successful")
            return False, message
        else:
            return False, _("LibreOffice is required for this conversion. Please install it.")

    @staticmethod
    def convert(input_path, output_path, input_ext, output_ext):
        """Main conversion dispatcher"""
        input_ext = input_ext.lower()
        output_ext = output_ext.lower()
        
        # PDF conversions
        if input_ext == 'pdf' and output_ext == 'docx':
            return DocumentConverter.pdf_to_word(input_path, output_path)
        elif input_ext == 'pdf' and output_ext == 'txt':
            return DocumentConverter.pdf_to_text(input_path, output_path)
        
        # Word conversions
        elif input_ext in ('docx', 'doc') and output_ext == 'pdf':
            return DocumentConverter.word_to_pdf(input_path, output_path)
        elif input_ext in ('docx', 'doc') and output_ext == 'txt':
            return DocumentConverter.word_to_text(input_path, output_path)
        
        # Text conversions
        elif input_ext == 'txt' and output_ext == 'docx':
            return DocumentConverter.text_to_word(input_path, output_path)
        elif input_ext == 'txt' and output_ext == 'pdf':
            return DocumentConverter.text_to_pdf(input_path, output_path)
            
        # Other document conversions
        elif input_ext in ('pptx', 'odt', 'rtf', 'html') and output_ext == 'pdf':
            return DocumentConverter.universal_to_pdf(input_path, output_path)
        
        else:
            return False, _("Conversion from {} to {} is not supported").format(input_ext, output_ext)
