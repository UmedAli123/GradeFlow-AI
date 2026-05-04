#!/bin/bash
python3 -m venv venv
source venv/bin/activate
pip3 install --upgrade pip
pip3 install -r requirements.txt
python3 -m spacy download en_core_web_sm
mkdir -p backend/models
mkdir -p frontend/static
mkdir -p frontend/templates
touch backend/__init__.py
touch backend/models/__init__.py
