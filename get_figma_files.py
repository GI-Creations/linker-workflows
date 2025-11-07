import requests
import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv('FIGMA_TOKEN')

print("🔍 Getting your Figma files...\n")

# Get user info first
headers = {'X-Figma-Token': token}
response = requests.get('https://api.figma.com/v1/me', headers=headers)

if response.status_code == 200:
    user_data = response.json()
    print(f"👤 User: {user_data.get('email', 'Unknown')}")
    print(f"🆔 User ID: {user_data.get('id', 'Unknown')}")
    
    # Get team files if team exists
    if 'team_id' in user_data:
        team_id = user_data['team_id']
        print(f"\n👥 Team ID: {team_id}")
        
        # Get projects in team
        projects_response = requests.get(f'https://api.figma.com/v1/teams/{team_id}/projects', headers=headers)
        if projects_response.status_code == 200:
            projects = projects_response.json()
            print(f"\n📁 Found {len(projects.get('projects', []))} projects:")
            
            for i, project in enumerate(projects.get('projects', []), 1):
                print(f"\n{i}. 📂 Project: {project['name']}")
                print(f"   ID: {project['id']}")
                
                # Get files in each project
                files_response = requests.get(f'https://api.figma.com/v1/projects/{project["id"]}/files', headers=headers)
                if files_response.status_code == 200:
                    files = files_response.json()
                    file_list = files.get('files', [])
                    print(f"   📄 Files: {len(file_list)}")
                    
                    for j, file in enumerate(file_list, 1):
                        print(f"     {j}. {file['name']}")
                        print(f"        🔑 Key: {file['key']}")
                        print(f"        📅 Modified: {file['last_modified']}")
                        print(f"        🔗 URL: https://www.figma.com/file/{file['key']}")
                else:
                    print(f"   ❌ Error getting files: {files_response.status_code}")
        else:
            print(f"❌ Error getting projects: {projects_response.status_code}")
    else:
        print("\n⚠️  No team found - checking for personal files...")
        
        # Try to get recent files (this might not work for personal accounts without team)
        print("Note: Personal files without a team may not be accessible via this API endpoint.")
        
else:
    print(f"❌ Error getting user info: {response.status_code}")
    print(f"Response: {response.text}")

print("\n✅ Done!")
