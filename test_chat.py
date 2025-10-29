import requests

def test_chat():
    # Test question about the Tanhaji game
    question = "What is Tanhaji The Lion Maratha Warrior about?"
    
    try:
        response = requests.post(
            "http://localhost:8000/chat",
            json={"message": question}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"Question: {question}")
            print(f"Answer: {result['response']}")
        else:
            print(f"Error: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_chat()