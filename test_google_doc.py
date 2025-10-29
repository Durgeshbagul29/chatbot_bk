import requests
import time

def test_knowledge_base():
    """Test the knowledge base with questions about the Google Doc content"""
    
    print("Testing Knowledge Base with Google Docs Content")
    print("=" * 50)
    
    # Test questions about the Tanhaji game document
    test_questions = [
        "What is Tanhaji The Lion Maratha Warrior about?",
        "Who is the main character in the game?",
        "What are the key features of the game?",
        "How can I upgrade my weapons in the game?",
        "What should I do if the game crashes?",
        "Is there a community or forum for fans?",
        "What are some strategy tips for defeating bosses?"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{i}. Question: {question}")
        
        try:
            # Send the question to the chat API
            response = requests.post(
                "http://localhost:8000/chat",
                json={"message": question},
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"   Answer: {result['response']}")
            else:
                print(f"   Error: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"   Error: {str(e)}")
        
        # Add a small delay between requests
        time.sleep(1)
    
    print("\n" + "=" * 50)
    print("Test completed!")

if __name__ == "__main__":
    test_knowledge_base()