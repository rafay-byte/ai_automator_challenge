#!/bin/bash
echo "============================================"
echo "  ShopMind AI — DigiBoost Challenge 2026"
echo "============================================"
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt -q
echo ""
echo "Starting Flask server..."
echo "Open your browser: http://localhost:5000"
echo ""
python app.py
