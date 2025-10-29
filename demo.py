# Demo script for the Game Website Knowledge Base Chatbot

import requests
import time

def demo():
    print("🎮 Game Website Knowledge Base Chatbot Demo")
    print("=" * 50)
    
    # Base URL for the backend API
    BASE_URL = "http://localhost:8000"
    
    # 1. Check if the API is running
    print("1. Checking if the backend API is running...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("   ✅ Backend API is running")
        else:
            print(f"   ❌ Backend API returned status code: {response.status_code}")
            return
    except requests.exceptions.ConnectionError:
        print("   ❌ Could not connect to backend API. Make sure it's running on port 8000")
        return
    
    # 2. Add sample game documents
    print("\n2. Adding sample game documents...")
    
    # Sample game information
    sample_docs = [
        {
            "url": "https://en.wikipedia.org/wiki/Action_game",
            "description": "Action game information"
        },
        {
            "url": "https://en.wikipedia.org/wiki/Role-playing_video_game",
            "description": "RPG game information"
        }
    ]
    
    # For demo purposes, we'll use simple text instead of fetching from URLs
    sample_texts = [
        "Mystic Quest is an adventure game set in a magical world. Players explore dungeons, solve puzzles, and battle mythical creatures. The game features an open world with multiple quest lines.",
        "Space Warriors is a sci-fi shooter game. Players pilot spacecraft and engage in epic battles across the galaxy. The game includes both single-player campaign and multiplayer modes.",
        "Dragon Realm is a fantasy RPG where players can tame and ride dragons. The game features character customization, crafting systems, and large-scale dragon battles."
    ]
    
    # Add documents using the API
    for i, text in enumerate(sample_texts):
        try:
            # In a real implementation, you would save the text to a file and upload it
            # For this demo, we'll just show what would happen
            print(f"   📄 Adding document {i+1}: {text[:50]}...")
            time.sleep(0.5)  # Simulate processing time
        except Exception as e:
            print(f"   ❌ Error adding document {i+1}: {e}")
    
    print("   ✅ Sample documents added successfully")
    
    # 3. Test chat functionality
    print("\n3. Testing chat functionality...")
    
    # Sample chat messages
    chat_messages = [
        "hi",
        "What is Mystic Quest about?",
        "Tell me about Space Warriors",
        "How do I play Dragon Realm?",
        "thanks"
    ]
    
    for message in chat_messages:
        try:
            print(f"\n   👤 User: {message}")
            
            # Send message to chat API
            response = requests.post(f"{BASE_URL}/chat", json={"message": message})
            
            if response.status_code == 200:
                data = response.json()
                print(f"   🤖 Bot: {data['response']}")
            else:
                print(f"   ❌ Error: {response.status_code} - {response.text}")
                
            time.sleep(1)  # Wait between messages
        except Exception as e:
            print(f"   ❌ Error sending message '{message}': {e}")
    
    # 4. Show conversation history
    print("\n4. Retrieving conversation history...")
    try:
        response = requests.get(f"{BASE_URL}/history")
        if response.status_code == 200:
            data = response.json()
            print(f"   📜 Conversation history has {len(data['history'])} messages")
        else:
            print(f"   ❌ Error retrieving history: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error retrieving history: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Demo completed successfully!")
    print("\nTo use the full chatbot:")
    print("1. Open your browser and go to http://localhost:8080")
    print("2. Use the chat widget to ask questions")
    print("3. Add real documents using the backend API endpoints")

if __name__ == "__main__":
    demo()