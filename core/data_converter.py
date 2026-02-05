"""
Data Converter Module
Handles conversions: Excel ↔ CSV ↔ JSON
"""

import pandas as pd
import json
import yaml
import xmltodict
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from flask_babel import gettext as _


class DataConverter:
    """Handles all data format conversions"""
    
    @staticmethod
    def excel_to_csv(input_path, output_path, sheet_name=0):
        """Convert Excel to CSV"""
        try:
            df = pd.read_excel(input_path, sheet_name=sheet_name)
            df.to_csv(output_path, index=False, encoding='utf-8-sig')
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def csv_to_excel(input_path, output_path):
        """Convert CSV to Excel with formatting"""
        try:
            df = pd.read_csv(input_path, encoding='utf-8-sig')
            
            # Create Excel writer
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Data')
                
                # Get workbook and worksheet
                workbook = writer.book
                worksheet = writer.sheets['Data']
                
                # Format header row
                header_fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
                header_font = Font(bold=True, color='FFFFFF')
                
                for cell in worksheet[1]:
                    cell.fill = header_fill
                    cell.font = header_font
                
                # Auto-adjust column widths
                for column in worksheet.columns:
                    max_length = 0
                    column_letter = column[0].column_letter
                    
                    for cell in column:
                        try:
                            if len(str(cell.value)) > max_length:
                                max_length = len(str(cell.value))
                        except:
                            pass
                    
                    adjusted_width = min(max_length + 2, 50)
                    worksheet.column_dimensions[column_letter].width = adjusted_width
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def json_to_excel(input_path, output_path):
        """Convert JSON to Excel"""
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Handle different JSON structures
            if isinstance(data, list):
                df = pd.DataFrame(data)
            elif isinstance(data, dict):
                # If it's a dict of lists/dicts, try to convert
                if all(isinstance(v, (list, dict)) for v in data.values()):
                    df = pd.DataFrame(data)
                else:
                    # Single record
                    df = pd.DataFrame([data])
            else:
                return False, _("Unsupported JSON structure")
            
            # Write to Excel with formatting
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Data')
                
                workbook = writer.book
                worksheet = writer.sheets['Data']
                
                # Format header
                header_fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
                header_font = Font(bold=True, color='FFFFFF')
                
                for cell in worksheet[1]:
                    cell.fill = header_fill
                    cell.font = header_font
                
                # Auto-adjust columns
                for column in worksheet.columns:
                    max_length = 0
                    column_letter = column[0].column_letter
                    
                    for cell in column:
                        try:
                            if len(str(cell.value)) > max_length:
                                max_length = len(str(cell.value))
                        except:
                            pass
                    
                    adjusted_width = min(max_length + 2, 50)
                    worksheet.column_dimensions[column_letter].width = adjusted_width
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def excel_to_json(input_path, output_path, sheet_name=0):
        """Convert Excel to JSON"""
        try:
            df = pd.read_excel(input_path, sheet_name=sheet_name)
            
            # Convert to JSON
            json_data = df.to_dict(orient='records')
            
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(json_data, f, ensure_ascii=False, indent=2)
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def csv_to_json(input_path, output_path):
        """Convert CSV to JSON"""
        try:
            df = pd.read_csv(input_path, encoding='utf-8-sig')
            json_data = df.to_dict(orient='records')
            
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(json_data, f, ensure_ascii=False, indent=2)
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def json_to_csv(input_path, output_path):
        """Convert JSON to CSV"""
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Handle different JSON structures
            if isinstance(data, list):
                df = pd.DataFrame(data)
            elif isinstance(data, dict):
                if all(isinstance(v, (list, dict)) for v in data.values()):
                    df = pd.DataFrame(data)
                else:
                    df = pd.DataFrame([data])
            else:
                return False, _("Unsupported JSON structure")
            
            df.to_csv(output_path, index=False, encoding='utf-8-sig')
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def xml_to_json(input_path, output_path):
        """Convert XML to JSON"""
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                data_dict = xmltodict.parse(f.read())
            
            # Simplify structure if root has only one child (common in XML)
            if len(data_dict) == 1:
                key = list(data_dict.keys())[0]
                if isinstance(data_dict[key], (dict, list)):
                     # Keep root for now to be safe, or flatten?
                     # Let's keep it as is to preserve structure
                     pass

            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data_dict, f, ensure_ascii=False, indent=2)
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))

    @staticmethod
    def json_to_xml(input_path, output_path):
        """Convert JSON to XML"""
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Ensure there is a single root for XML
            if not isinstance(data, dict) or len(data) != 1:
                data = {'root': data}
            
            xml_content = xmltodict.unparse(data, pretty=True)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(xml_content)
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))

    @staticmethod
    def yaml_to_json(input_path, output_path):
        """Convert YAML to JSON"""
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))

    @staticmethod
    def json_to_yaml(input_path, output_path):
        """Convert JSON to YAML"""
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                yaml.dump(data, f, allow_unicode=True, default_flow_style=False)
            
            return True, _("Conversion successful")
        except Exception as e:
            return False, _("Error: {}").format(str(e))
    
    @staticmethod
    def convert(input_path, output_path, input_ext, output_ext):
        """Main conversion dispatcher"""
        input_ext = input_ext.lower()
        output_ext = output_ext.lower()
        
        # Helper to get indirect execution path via JSON
        def indirect_via_json(func_to_json, func_from_json):
            temp_json = str(Path(output_path).parent / f"{Path(input_path).stem}_temp.json")
            success, msg = func_to_json(input_path, temp_json)
            if not success:
                return False, msg
            success, msg = func_from_json(temp_json, output_path)
            if Path(temp_json).exists():
                Path(temp_json).unlink()
            return success, msg

        # Excel conversions
        if input_ext in ('xlsx', 'xls') and output_ext == 'csv':
            return DataConverter.excel_to_csv(input_path, output_path)
        elif input_ext in ('xlsx', 'xls') and output_ext == 'json':
            return DataConverter.excel_to_json(input_path, output_path)
        elif input_ext in ('xlsx', 'xls') and output_ext == 'xml':
             return indirect_via_json(DataConverter.excel_to_json, DataConverter.json_to_xml)
        elif input_ext in ('xlsx', 'xls') and output_ext == 'yaml':
             return indirect_via_json(DataConverter.excel_to_json, DataConverter.json_to_yaml)
        
        # CSV conversions
        elif input_ext == 'csv' and output_ext in ('xlsx', 'xls'):
            return DataConverter.csv_to_excel(input_path, output_path)
        elif input_ext == 'csv' and output_ext == 'json':
            return DataConverter.csv_to_json(input_path, output_path)
        elif input_ext == 'csv' and output_ext == 'xml':
            return indirect_via_json(DataConverter.csv_to_json, DataConverter.json_to_xml)
        elif input_ext == 'csv' and output_ext == 'yaml':
            return indirect_via_json(DataConverter.csv_to_json, DataConverter.json_to_yaml)
        
        # JSON conversions
        elif input_ext == 'json' and output_ext in ('xlsx', 'xls'):
            return DataConverter.json_to_excel(input_path, output_path)
        elif input_ext == 'json' and output_ext == 'csv':
            return DataConverter.json_to_csv(input_path, output_path)
        elif input_ext == 'json' and output_ext == 'xml':
            return DataConverter.json_to_xml(input_path, output_path)
        elif input_ext == 'json' and output_ext == 'yaml':
            return DataConverter.json_to_yaml(input_path, output_path)

        # XML conversions
        elif input_ext == 'xml' and output_ext == 'json':
            return DataConverter.xml_to_json(input_path, output_path)
        elif input_ext == 'xml' and output_ext == 'yaml':
             return indirect_via_json(DataConverter.xml_to_json, DataConverter.json_to_yaml)
        elif input_ext == 'xml' and output_ext == 'csv':
             return indirect_via_json(DataConverter.xml_to_json, DataConverter.json_to_csv)
        elif input_ext == 'xml' and output_ext in ('xlsx', 'xls'):
             return indirect_via_json(DataConverter.xml_to_json, DataConverter.json_to_excel)

        # YAML conversions
        elif input_ext == 'yaml' and output_ext == 'json':
            return DataConverter.yaml_to_json(input_path, output_path)
        elif input_ext == 'yaml' and output_ext == 'xml':
             return indirect_via_json(DataConverter.yaml_to_json, DataConverter.json_to_xml)
        elif input_ext == 'yaml' and output_ext == 'csv':
             return indirect_via_json(DataConverter.yaml_to_json, DataConverter.json_to_csv)
        elif input_ext == 'yaml' and output_ext in ('xlsx', 'xls'):
             return indirect_via_json(DataConverter.yaml_to_json, DataConverter.json_to_excel)
        
        else:
            return False, _("Conversion from {} to {} is not supported").format(input_ext, output_ext)
