def process_content(original_lines):
    """Process file content with transformation logic"""
    # Simple transformation: Uppercase conversion
    return [line.upper() for line in original_lines]

def main_processor():
    """Main program workflow"""
    # Get user input
    source_file = input("Enter source filename: ")
    
    try:
        # Read phase
        with open(source_file, 'r') as file:
            original_content = file.readlines()
        
        # Processing phase
        processed_content = process_content(original_content)
        
        # Generate output filename
        output_file = f"processed_{source_file}"
        
        # Write phase
        with open(output_file, 'w') as file:
            file.writelines(processed_content)
            
        print(f"Success! Processed file created: {output_file}")
    
    # Error handling hierarchy
    except FileNotFoundError:
        print(f"Error: File '{source_file}' not found")
    except PermissionError:
        print("Error: Insufficient file permissions")
    except IsADirectoryError:
        print("Error: Specified path is a directory")
    except UnicodeDecodeError:
        print("Error: File contains binary/unreadable data")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")

if __name__ == "__main__":
    main_processor()