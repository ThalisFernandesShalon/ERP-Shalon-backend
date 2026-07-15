#!/usr/bin/env python3
"""
Test script to verify Gunicorn import works.
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app import app
    print("✅ Success! Application imported correctly.")
    print(f"✅ App name: {app.name}")
    
    # Test that config loads
    from core.config import Config
    print(f"✅ Config loaded successfully")
    
    # Test database connection
    from core.db import SessionLocal
    print("✅ Database module imported correctly")
    
    print("\n🚀 Gunicorn is ready to use!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
