#!/usr/bin/env python3
"""
Test Hugging Face API Connection
Simple connection test for the Llama model.
"""

import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# Load environment variables
load_dotenv()


def test_connection():
    """Test the Hugging Face API connection."""
    try:
        # Initialize client
        client = InferenceClient(token=os.getenv('HF_TOKEN'))
        
        # Test chat completion
        response = client.chat_completion(
            model="meta-llama/Llama-3.2-3B-Instruct",
            messages=[{"role": "user", "content": "Hello, are you working?"}],
            max_tokens=50
        )
        
        # Extract response content
        content = response.choices[0].message.content
        
        print("✅ API Connection Successful!")
        print(f"Response: {content}")
        return True
        
    except Exception as error:
        print(f"❌ Connection Failed: {str(error)}")
        return False


if __name__ == '__main__':
    test_connection()