#!/usr/bin/env python3
"""
Test script to verify Supabase connection
"""
import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
load_dotenv()

print("=" * 60)
print("SUPABASE CONNECTION TEST")
print("=" * 60)

# Get credentials
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")

print(f"\n1. Environment Variables:")
print(f"   SUPABASE_URL: {supabase_url}")
print(f"   SUPABASE_KEY: {supabase_key[:50]}..." if supabase_key else "   SUPABASE_KEY: None")

if not supabase_url or not supabase_key:
    print("\n[ERROR] Missing credentials in .env file")
    exit(1)

print("\n2. Creating Supabase client...")
try:
    supabase: Client = create_client(supabase_url, supabase_key)
    print("   [OK] Client created successfully")
except Exception as e:
    print(f"   [ERROR] Failed to create client: {e}")
    exit(1)

print("\n3. Testing database connection...")
try:
    response = supabase.table('books').select('*').execute()
    print(f"   [OK] Connection successful!")
    print(f"   [OK] Found {len(response.data)} books in database")

    if response.data:
        print("\n4. Sample books:")
        for i, book in enumerate(response.data[:3], 1):
            print(f"   {i}. {book['title']} by {book['author']}")

    print("\n" + "=" * 60)
    print("[SUCCESS] ALL TESTS PASSED! Your Supabase connection works!")
    print("=" * 60)

except Exception as e:
    print(f"   [ERROR] Database query failed: {e}")
    print("\nPossible issues:")
    print("   - API key might be incorrect")
    print("   - Database tables not created (run schema.sql)")
    print("   - Project might be paused (check Supabase dashboard)")
    exit(1)
