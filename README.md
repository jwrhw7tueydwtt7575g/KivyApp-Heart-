# Heart Attack Risk Prediction Kivy App

This project is a cross-platform desktop/mobile application built with Kivy and KivyMD for predicting heart attack risk using a machine learning model. It features user authentication, history tracking, and uses MongoDB for cloud data storage (with optional SQLite fallback).

## Features
- User registration and login (with password hashing)
- Heart attack risk prediction using a trained ML model
- History of predictions per user
- Modern Material Design UI (KivyMD)
- Uses MongoDB for cloud storage (with optional SQLite fallback)

## Requirements
- Python 3.8+
- See `requirements.txt` for all dependencies

## Installation
1. **Clone the repository or copy the project files.**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Set up MongoDB (optional):**
   - Create a `.env` file with your MongoDB URI:
     ```
     MONGO_URI="your_mongo_uri_here"
     ```
   4. **MongoDB is used for user and history storage.**
   5. **Ensure your ML model is saved as `heart_attack_model.pkl` using `joblib` and placed in the project directory.**

## Usage
Run the app with:
```bash
python main.py
```

## File Structure
- `main.py` - Main KivyMD app logic and UI flow
- `kivy_app.kv` - KivyMD UI layout
- `model.py` - Loads the ML model and provides prediction logic
- `db.py` - SQLite database functions
- `mongo_client.py` - MongoDB database functions
- `requirements.txt` - All Python dependencies
- `user_data.db` - Local SQLite database file
- `heart_attack_model.pkl` - Trained ML model (joblib format)
- `.env` - (Optional) MongoDB connection string

## Model Training (Optional)
If you want to train your own model, use scikit-learn and save it with joblib:
```python
from sklearn.ensemble import RandomForestClassifier
import joblib
# ... train your model ...
joblib.dump(model, 'heart_attack_model.pkl')
```

## Notes
- The app will fall back to a simple heuristic if the ML model cannot be loaded.
- Passwords are hashed when using MongoDB, but plain in SQLite (for demo purposes only).
- For mobile packaging, see Kivy documentation for buildozer or PyInstaller for desktop.

## License
MIT License

## Author
Vivek Chaudhari
