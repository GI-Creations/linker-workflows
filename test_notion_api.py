import os
from dotenv import load_dotenv
import requests
import json

load_dotenv()

def test_notion_api():
    """Test Notion API and find available databases"""
    
    notion_api_key = os.getenv("NOTION_API_KEY", "your_notion_api_key_here")
    
    print("🔍 Testing Notion API")
    print("="*50)
    print(f"API Key: {notion_api_key[:20]}...")
    print()
    
    headers = {
        "Authorization": f"Bearer {notion_api_key}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
    
    # Test 1: Search for databases
    print("📊 Searching for databases...")
    search_payload = {
        "filter": {
            "value": "database",
            "property": "object"
        }
    }
    
    try:
        response = requests.post(
            "https://api.notion.com/v1/search",
            headers=headers,
            json=search_payload,
            timeout=10
        )
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            databases = data.get("results", [])
            
            if databases:
                print(f"\n✅ Found {len(databases)} database(s):\n")
                for i, db in enumerate(databases, 1):
                    db_id = db.get("id", "")
                    db_title = ""
                    if "title" in db:
                        title_parts = db["title"]
                        if title_parts:
                            db_title = title_parts[0].get("plain_text", "Untitled")
                    
                    print(f"{i}. {db_title}")
                    print(f"   ID: {db_id}")
                    print(f"   URL: {db.get('url', 'N/A')}")
                    print()
                
                # Return first database ID
                return databases[0].get("id", "")
            else:
                print("⚠️  No databases found")
                print("\nLet's try to search for pages instead...")
                
                # Test 2: Search for pages
                page_search = {
                    "filter": {
                        "value": "page",
                        "property": "object"
                    },
                    "page_size": 5
                }
                
                page_response = requests.post(
                    "https://api.notion.com/v1/search",
                    headers=headers,
                    json=page_search,
                    timeout=10
                )
                
                if page_response.status_code == 200:
                    page_data = page_response.json()
                    pages = page_data.get("results", [])
                    
                    if pages:
                        print(f"\n✅ Found {len(pages)} page(s):\n")
                        for i, page in enumerate(pages, 1):
                            page_id = page.get("id", "")
                            page_title = ""
                            if "properties" in page and "title" in page["properties"]:
                                title_prop = page["properties"]["title"]
                                if "title" in title_prop and title_prop["title"]:
                                    page_title = title_prop["title"][0].get("plain_text", "Untitled")
                            
                            print(f"{i}. {page_title}")
                            print(f"   ID: {page_id}")
                            print(f"   URL: {page.get('url', 'N/A')}")
                            print()
                        
                        print("\n💡 You can use any of these page IDs as a parent to create child pages")
                        return pages[0].get("id", "")
                    else:
                        print("⚠️  No pages found either")
                else:
                    print(f"❌ Page search failed: {page_response.status_code}")
                    print(f"Response: {page_response.text}")
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code == 401:
                print("\n❌ Authentication failed. Please check:")
                print("   1. API key is correct")
                print("   2. Integration has access to the workspace")
            elif response.status_code == 403:
                print("\n❌ Forbidden. The integration may not have the required permissions.")
                
    except Exception as e:
        print(f"❌ Error: {e}")
    
    return None

if __name__ == "__main__":
    result = test_notion_api()
    
    if result:
        print(f"\n✅ You can use this ID: {result}")
        print("\nAdd this to your .env file:")
        print(f"NOTION_DATABASE_ID={result}")
    else:
        print("\n⚠️  Could not find any databases or pages.")
        print("\nPlease:")
        print("1. Make sure the Notion integration is installed in your workspace")
        print("2. Share at least one database or page with the integration")
        print("3. Check that the API key is correct")
