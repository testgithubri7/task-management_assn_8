import os
import zipfile

def zipdir(path, ziph):
    # ziph is zipfile handle
    for root, dirs, files in os.walk(path):
        # Exclude node_modules, .git, and __pycache__
        if 'node_modules' in dirs:
            dirs.remove('node_modules')
        if '.git' in dirs:
            dirs.remove('.git')
        if '__pycache__' in dirs:
            dirs.remove('__pycache__')
            
        for file in files:
            if file.endswith('.zip') or file == 'zip_project.py':
                continue
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, os.path.dirname(path))
            ziph.write(file_path, arcname)

if __name__ == '__main__':
    project_dir = r"c:\Users\satwi\OneDrive\Desktop\assignment_8(full_stack)\Assignment8_FullStack"
    zip_path = r"c:\Users\satwi\OneDrive\Desktop\assignment_8(full_stack)\Lastname_Firstname_FullStack_Project.zip"
    
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipdir(project_dir, zipf)
    print(f"Created ZIP file at {zip_path}")
