#!/usr/bin/env python3
"""
Test script to verify Venther Workpad setup
"""

def test_imports():
    """Test all required imports"""
    print("Testing imports...")
    
    # Core dependencies
    import fastapi
    import uvicorn
    import httpx
    import gspread
    import reportlab
    import pydantic
    print("✅ Core dependencies imported")
    
    # LangChain
    from langchain_openai import ChatOpenAI
    from langchain_ollama import ChatOllama
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain_core.prompts import ChatPromptTemplate
    print("✅ LangChain components imported")
    
    # App modules
    from app.utils import looks_urdu
    from app.sheets import get_products, get_policies
    print("✅ App modules imported")

def test_sample_data():
    """Test sample data loading"""
    print("\nTesting sample data...")
    
    from app.sheets import get_products, get_policies
    
    products = get_products()
    policies = get_policies()
    
    print(f"✅ Loaded {len(products)} products")
    print(f"✅ Loaded {len(policies)} policies")
    
    if products:
        print(f"   Sample product: {products[0]['name']} - {products[0]['price']} {products[0]['currency']}")

def test_utils():
    """Test utility functions"""
    print("\nTesting utilities...")
    
    from app.utils import looks_urdu
    
    # Test Urdu detection
    urdu_text = "سلام علیکم"
    english_text = "Hello world"
    
    assert looks_urdu(urdu_text) == True
    assert looks_urdu(english_text) == False
    print("✅ Urdu detection working")

if __name__ == "__main__":
    print("🧪 Testing Venther Workpad Setup")
    print("=" * 40)
    
    try:
        test_imports()
        test_sample_data()
        test_utils()
        
        print("\n" + "=" * 40)
        print("🎉 All tests passed! Setup is complete.")
        print("\nNext steps:")
        print("1. Copy env.example to .env")
        print("2. Add your API keys to .env")
        print("3. Run: uvicorn app.main:app --reload --port 8000")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
