import requests
import json
import os
from dotenv import load_dotenv

# Extract file key from URL
file_key = 'EvNV6xLbD7uOxqLUwypSLY'

print('🔍 Analyzing Figma file: RUSHH-1.0')
print(f'File Key: {file_key}')
print()

# Load token
load_dotenv()
token = os.getenv('FIGMA_TOKEN')

if not token:
    print('❌ FIGMA_TOKEN not found in environment')
    exit(1)

# Get file information directly
headers = {'X-Figma-Token': token}
url = f"https://api.figma.com/v1/files/{file_key}"

try:
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        result = response.json()
        
        print('✅ File retrieved successfully!')
        print(f'📄 File Name: {result.get("name", "Unknown")}')
        print(f'👤 Last Modified By: {result.get("last_modified", {}).get("user", {}).get("handle", "Unknown")}')
        print(f'📅 Modified: {result.get("last_modified", {}).get("date", "Unknown")}')
        print(f'🔗 Thumbnail URL: {result.get("thumbnail_url", "N/A")}')
        
        # Get document structure
        document = result.get('document', {})
        print(f'\n📋 Document Structure:')
        print(f'   Canvas Count: {len(document.get("children", []))}')
        
        # Analyze canvases
        for i, canvas in enumerate(document.get('children', []), 1):
            print(f'\n{i}. 🎨 Canvas: {canvas.get("name", "Unnamed")}')
            print(f'   Type: {canvas.get("type", "Unknown")}')
            print(f'   Elements: {len(canvas.get("children", []))}')
            
            # Analyze main elements
            for j, element in enumerate(canvas.get('children', [])[:5], 1):  # Show first 5 elements
                print(f'     {j}. {element.get("type", "Unknown")}: {element.get("name", "Unnamed")}')
                if element.get('type') == 'FRAME':
                    bbox = element.get('absoluteBoundingBox', {})
                    print(f'        Size: {bbox.get("width", 0)}x{bbox.get("height", 0)}')
                    print(f'        Position: ({bbox.get("x", 0)}, {bbox.get("y", 0)})')
                elif element.get('type') == 'TEXT':
                    print(f'        Text: {element.get("characters", "")[:50]}...')
            
            if len(canvas.get('children', [])) > 5:
                print(f'     ... and {len(canvas.get("children", [])) - 5} more elements')
        
        # Save detailed analysis to file
        with open('figma_analysis.json', 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        print(f'\n💾 Detailed analysis saved to: figma_analysis.json')
        
    else:
        print(f'❌ Error: {response.status_code} - {response.text}')
        
except Exception as e:
    print(f'❌ Error during analysis: {e}')
