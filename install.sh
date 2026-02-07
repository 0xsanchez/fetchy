python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
pyinstaller --onefile --name fetchy --add-data 'ascii/:ascii/' main.py

deactivate

chmod +x dict/fetchy
sudo cp dist/fetchy /usr/bin/