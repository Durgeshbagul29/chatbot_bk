import requests
import time

def test_complete_flow():
    print("🧪 Complete Chatbot Test")
    print("=" * 40)
    
    # 1. Check if backend is running
    print("1. Checking backend status...")
    try:
        response = requests.get("http://localhost:8000/")
        if response.status_code == 200:
            print("   ✅ Backend is running")
        else:
            print(f"   ❌ Backend error: {response.status_code}")
            return
    except requests.exceptions.ConnectionError:
        print("   ❌ Backend is not running. Please start it with 'python main.py' in the backend directory")
        return
    
    # 2. Check if documents are in knowledge base
    print("2. Checking knowledge base...")
    try:
        response = requests.get("http://localhost:8000/documents")
        if response.status_code == 200:
            data = response.json()
            doc_count = len(data["documents"])
            print(f"   📚 Knowledge base has {doc_count} document chunks")
            if doc_count == 0:
                print("   ⚠️  Knowledge base is empty. Adding sample document...")
                # Add the Google Docs content
                add_response = requests.post(
                    "http://localhost:8000/add-document-url",
                    json={"url": "https://docs.google.com/document/d/1vibH14hvGjySd294gBbWAXodJ811yv7lyADQ_9qLgvc/edit?usp=sharing"}
                )
                if add_response.status_code == 200:
                    print("   ✅ Document added successfully")
                    # Check again
                    response = requests.get("http://localhost:8000/documents")
                    data = response.json()
                    doc_count = len(data["documents"])
                    print(f"   📚 Knowledge base now has {doc_count} document chunks")
                else:
                    print(f"   ❌ Failed to add document: {add_response.status_code}")
                    return
        else:
            print(f"   ❌ Error checking documents: {response.status_code}")
            return
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
        return
    
    # 3. Test chat functionality
    print("3. Testing chat functionality...")
    test_questions = [
        "Hi",
        "What is Tanhaji The Lion Maratha Warrior about?",
        "Who is the main character?",
        "Thanks"
    ]
    
    for question in test_questions:
        print(f"\n   👤 User: {question}")
        try:
            response = requests.post(
                "http://localhost:8000/chat",
                json={"message": question}
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"   🤖 Bot: {data['response'][:100]}{'...' if len(data['response']) > 100 else ''}")
            else:
                print(f"   ❌ Error: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"   ❌ Error: {str(e)}")
        
        time.sleep(1)
    
    print("\n" + "=" * 40)
    print("🎉 Test completed!")
    print("\nTo use the chatbot in the browser:")
    print("1. Make sure both backend and frontend servers are running")
    print("2. Open http://localhost:8080 in your browser")
    print("3. Use the chat widget at the bottom right")

if __name__ == "__main__":
    test_complete_flow()