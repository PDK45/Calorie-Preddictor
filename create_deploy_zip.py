import zipfile
import os

def create_zip():
    exclude_files = ['model.pkl', '__pycache__', '.git', '.DS_Store']
    zip_filename = 'ui_update.zip'
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # Add templates/index.html
        zipf.write('templates/index.html')
        
        # Add static/css/style.css
        for root, dirs, files in os.walk('static'):
            for file in files:
                file_path = os.path.join(root, file)
                zipf.write(file_path)
                
    print(f"Created {zip_filename}")

if __name__ == '__main__':
    create_zip()
