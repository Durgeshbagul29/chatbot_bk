import requests
import time

def add_google_doc_to_knowledge_base():
    # The Google Docs URL you provided
    google_doc_url = "https://docs.google.com/document/d/1vibH14hvGjySd294gBbWAXodJ811yv7lyADQ_9qLgvc/edit?usp=sharing"
    
    # API endpoint
    api_url = "http://localhost:8000/add-document-url"
    
    print("Adding Google Docs content to knowledge base...")
    print(f"Document URL: {google_doc_url}")
    
    try:
        # Send POST request to add the document
        response = requests.post(
            api_url,
            json={"url": google_doc_url},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Success!")
            print(f"Message: {result['message']}")
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the backend server.")
        print("Make sure the backend server is running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_chat_with_document():
    """Test chatting with the added document"""
    print("\n" + "="*50)
    print("Testing chat with the added document...")
    
    test_questions = [
        "Hi",
        "What is this document about?",
        "What are the key points discussed?",
        "Thanks"
    ]
    
    for question in test_questions:
        try:
            print(f"\n👤 User: {question}")
            response = requests.post(
                "http://localhost:8000/chat",
                json={"message": question},
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"🤖 Bot: {result['response']}")
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                
            time.sleep(1)  # Small delay between requests
        except Exception as e:
            print(f"❌ Error sending message: {str(e)}")

if __name__ == "__main__":
    print("Google Docs Knowledge Base Adder")
    print("="*40)
    
    # Add the Google Doc
    success = add_google_doc_to_knowledge_base()
    
    if success:
        # Test chatting with the document
        test_chat_with_document()
        
        print("\n" + "="*50)
        print("🎉 Process completed successfully!")
        print("\nYou can now use the chat widget on the website to ask questions about the document.")
    else:
        print("\n❌ Process failed. Please check the errors above.")