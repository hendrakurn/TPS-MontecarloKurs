#!/bin/bash

# Script untuk menjalankan Dash App (Version 2 - Improved)

cd /home/hendra/Documents/TPS/finalProjek

# Deactivate any existing venv first
deactivate 2>/dev/null || true

# Activate venv yang sudah punya semua dependencies
source venv/bin/activate

echo "✓ Virtual environment activated"
echo "✓ Python: $(which python)"
echo "✓ Pip: $(which pip)"
echo ""
echo "🚀 Starting Dash App v2 (Improved)..."
echo "✨ Features:"
echo "  - Single-run animation (kurs + harga)"
echo "  - Ensemble paths Monte Carlo (paket makan)"
echo "  - Ensemble paths keranjang belanja"
echo "  - Statistik real-time"
echo ""
echo "📱 Visit: http://localhost:8050"
echo "⏹️  Press Ctrl+C to stop"
echo ""

python dash_app_v2.py
