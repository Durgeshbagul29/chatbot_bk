import requests
import time

def verify_setup():
    print("✅ Verifying Chatbot Setup")
    print("=" * 30)
    
    # Check backend
    print("1. Checking backend...")
    try:
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code == 200:
            print("   ✅ Backend is running")
        else:
            print(f"   ❌ Backend error: {response.status_code}")
            return False
    except requests.exceptions.RequestException:
        print("   ❌ Backend is not accessible. Please start it with 'python main.py' in the backend directory")
        return False
    
    # Check documents
    print("2. Checking knowledge base...")
    try:
        response = requests.get("http://localhost:8000/documents", timeout=5)
        if response.status_code == 200:
            data = response.json()
            if len(data["documents"]) > 0:
                print(f"   ✅ Knowledge base has {len(data['documents'])} document chunks")
            else:
                print("   ⚠️  Knowledge base is empty")
                return False
        else:
            print(f"   ❌ Error checking documents: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Error checking documents: {e}")
        return False
    
    # Test chat
    print("3. Testing chat...")
    try:
        response = requests.post(
            "http://localhost:8000/chat",
            json={"message": "What is this game about?"},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            if "Tanhaji" in data["response"] or "Maratha" in data["response"]:
                print("   ✅ Chat is working correctly")
                print(f"   🤖 Sample response: {data['response'][:100]}...")
            else:
                print("   ⚠️  Chat responded but may not be using the correct knowledge base")
        else:
            print(f"   ❌ Chat error: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Chat error: {e}")
        return False
    
    print("\n" + "=" * 30)
    print("🎉 Setup verification complete!")
    print("\nYour chatbot is ready to use:")
    print("1. Open http://localhost:8080 in your browser")
    print("2. Click the chat widget at the bottom right")
    print("3. Ask questions about the Tanhaji game")
    print("\nExample questions:")
    print("  • What is Tanhaji The Lion Maratha Warrior about?")
    print("  • Who is the main character?")
    print("  • What are the key features of the game?")
    return True

if __name__ == "__main__":
    verify_setup()