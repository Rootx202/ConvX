"""
Image Converter Module
Handles conversions: PNG ↔ JPG ↔ WebP, Images ↔ PDF
"""

import os
from PIL import Image
import img2pdf
from pdf2image import convert_from_path
from pathlib import Path
from flask_babel import gettext as _

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
    HEIF_SUPPORT = True
except ImportError:
    HEIF_SUPPORT = False


class ImageConverter:
    """Handles all image-related conversions"""
    
    @staticmethod
    def convert_image_format(input_path, output_path, output_format):
        """Convert image to different format"""
        try:
            img = Image.open(input_path)
            
            # Convert RGBA to RGB if saving as JPEG
            if output_format.upper() in ('JPEG', 'JPG') and img.mode in ('RGBA', 'LA', 'P'):
                # Create white background
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            
            # Handle special cases
            if output_format.upper() == 'JPG':
                output_format = 'JPEG'
            
            # Save with optimization
            save_kwargs = {'optimize': True}
            if output_format.upper() == 'JPEG':
                save_kwargs['quality'] = 95
            elif output_format.upper() == 'PNG':
                save_kwargs['compress_level'] = 6
            elif output_format.upper() == 'WEBP':
                save_kwargs['quality'] = 90
            
            img.save(output_path, format=output_format.upper(), **save_kwargs)
            return True, _("Conversion successful")
        except Exception as e:
            if "cannot identify image file" in str(e):
                return False, _("The uploaded file is not a valid image or the format is not supported.")
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def images_to_pdf(input_paths, output_path):
        """Convert multiple images to a single PDF"""
        try:
            if isinstance(input_paths, str):
                input_paths = [input_paths]
            
            # Convert all images to RGB if needed
            processed_images = []
            for img_path in input_paths:
                img = Image.open(img_path)
                
                if img.mode in ('RGBA', 'LA', 'P'):
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    if img.mode == 'RGBA':
                        background.paste(img, mask=img.split()[-1])
                    else:
                        background.paste(img)
                    img = background
                elif img.mode != 'RGB':
                    img = img.convert('RGB')
                
                processed_images.append(img)
            
            # Save as PDF
            if len(processed_images) == 1:
                processed_images[0].save(output_path, 'PDF', resolution=100.0)
            else:
                processed_images[0].save(
                    output_path, 'PDF', resolution=100.0,
                    save_all=True, append_images=processed_images[1:]
                )
            
            return True, _("Conversion successful")
        except Exception as e:
            if "cannot identify image file" in str(e):
                return False, _("The uploaded file is not a valid image or the format is not supported.")
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def pdf_to_images(input_path, output_dir, output_format='PNG'):
        """Convert PDF to multiple images (one per page)"""
        try:
            # Create output directory if it doesn't exist
            Path(output_dir).mkdir(parents=True, exist_ok=True)
            
            # Convert PDF to images
            images = convert_from_path(input_path, dpi=200)
            
            output_files = []
            base_name = Path(input_path).stem
            
            for i, img in enumerate(images, start=1):
                output_file = Path(output_dir) / f"{base_name}_page_{i}.{output_format.lower()}"
                
                # Save with appropriate settings
                save_kwargs = {}
                if output_format.upper() == 'JPEG':
                    save_kwargs['quality'] = 95
                    # Convert to RGB if needed
                    if img.mode != 'RGB':
                        img = img.convert('RGB')
                elif output_format.upper() == 'PNG':
                    save_kwargs['compress_level'] = 6
                
                img.save(output_file, format=output_format.upper(), **save_kwargs)
                output_files.append(str(output_file))
            
            return True, _("Converted to {} images").format(len(output_files)), output_files
        except Exception as e:
            return False, _("Error: {}").format(str(e)), []
    
    @staticmethod
    def resize_image(input_path, output_path, width=None, height=None, percentage=None):
        """Resize image while maintaining aspect ratio"""
        try:
            img = Image.open(input_path)
            original_width, original_height = img.size
            
            if percentage:
                width = int(original_width * percentage / 100)
                height = int(original_height * percentage / 100)
            elif width and not height:
                height = int(original_height * width / original_width)
            elif height and not width:
                width = int(original_width * height / original_height)
            elif not width and not height:
                width, height = original_width, original_height
            
            resized_img = img.resize((width, height), Image.Resampling.LANCZOS)
            
            # Determine output format from extension
            output_ext = Path(output_path).suffix[1:].upper()
            if output_ext == 'JPG':
                output_ext = 'JPEG'
            
            # Save with optimization
            save_kwargs = {'optimize': True}
            if output_ext == 'JPEG':
                save_kwargs['quality'] = 95
                if resized_img.mode != 'RGB':
                    resized_img = resized_img.convert('RGB')
            elif output_ext == 'PNG':
                save_kwargs['compress_level'] = 6
            
            resized_img.save(output_path, format=output_ext, **save_kwargs)
            return True, _("Resize successful")
        except Exception as e:
            if "cannot identify image file" in str(e):
                return False, _("The uploaded file is not a valid image or the format is not supported.")
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def convert(input_path, output_path, input_ext, output_ext):
        """Main conversion dispatcher"""
        input_ext = input_ext.lower()
        output_ext = output_ext.lower()
        
        # Single image to PDF
        if input_ext in ('png', 'jpg', 'jpeg', 'webp', 'bmp', 'gif', 'tiff', 'heic', 'ico', 'icns', 'ppm', 'tga') and output_ext == 'pdf':
            return ImageConverter.images_to_pdf(input_path, output_path)
        
        # PDF to images - special case, returns multiple files
        elif input_ext == 'pdf' and output_ext in ('png', 'jpg', 'jpeg'):
            output_dir = Path(output_path).parent
            return ImageConverter.pdf_to_images(input_path, output_dir, output_ext.upper())
        
        # Image format conversions
        elif input_ext in ('png', 'jpg', 'jpeg', 'webp', 'bmp', 'gif', 'tiff', 'heic', 'ico', 'icns', 'ppm', 'tga') and \
             output_ext in ('png', 'jpg', 'jpeg', 'webp', 'bmp', 'tiff', 'ico', 'icns', 'ppm', 'tga'):
            return ImageConverter.convert_image_format(input_path, output_path, output_ext)
        
        else:
            return False, _("Conversion from {} to {} is not supported").format(input_ext, output_ext)
