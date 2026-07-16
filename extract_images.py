import json
import base64
import os

notebook_path = 'Hierarchical-Clustering-Height-Weight.ipynb'
images_dir = 'images'

if not os.path.exists(images_dir):
    os.makedirs(images_dir)

with open(notebook_path, 'r', encoding='utf-8') as f:
    notebook = json.load(f)

img_count = 0
for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        for output in cell.get('outputs', []):
            if 'data' in output and 'image/png' in output['data']:
                img_data = output['data']['image/png']
                
                # In Jupyter notebooks, the image data could be a single string or a list of strings.
                if isinstance(img_data, list):
                    img_data = "".join(img_data)
                    
                img_bytes = base64.b64decode(img_data)
                
                img_filename = f'plot_{img_count}.png'
                img_filepath = os.path.join(images_dir, img_filename)
                
                with open(img_filepath, 'wb') as img_file:
                    img_file.write(img_bytes)
                
                print(f"Extracted: {img_filepath}")
                img_count += 1

print(f"Total images extracted: {img_count}")
