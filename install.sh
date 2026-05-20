#!/bin/bash
echo "Installing Buttler..."
pip install requests click
chmod +x buttler.py
sudo cp buttler.py /usr/local/bin/buttler
echo "✅ Done! Try: buttler --help"