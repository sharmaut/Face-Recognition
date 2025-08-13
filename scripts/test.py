import requests
import pymongo
import certifi
import os

# Replace with your actual connection string from MongoDB Atlas
CONNECTION_STRING = os.getenv("MONGO_DB_URI")

# Connect to MongoDB using certifi
client = pymongo.MongoClient(CONNECTION_STRING, tlsCAFile=certifi.where())

# Check connection
db = client['face_recognition_db']
collection = db['known_faces']
print("Connected to MongoDB Atlas successfully.")

# Define your Azure Face API endpoint and subscription key
api_key = os.getenv("AZURE_FACE_API_KEY")
AZURE_FACE_API_ENDPOINT = "https://apiname.cognitiveservices.azure.com/"

def test_face_api():
    url = f"{AZURE_FACE_API_ENDPOINT}face/v1.0/detect"
    headers = {
        'Content-Type': 'application/octet-stream',
        'Ocp-Apim-Subscription-Key': api_key
    }
    params = {
        'returnFaceId': 'true'  # Only return the FaceId for detection
    }

    # Load image file
    with open("/Users/utsavsharma/Desktop/Sample.JPG", "rb") as image_file:
        response = requests.post(url, headers=headers, params=params, data=image_file)

    if response.status_code == 200:
        face_data = response.json()
        print("Face Detected:", face_data)

        if len(face_data) > 0:  # Ensure there's at least one detected face
            face_id = face_data[0]["faceId"]

            # Store the faceId into MongoDB with additional info
            face_info = {
                "name": "Jane Smith",  # Example data
                "azure_face_id": face_id,
                "context": "Graphic designer and artist.",
                "consent": True
            }

            # Insert data into MongoDB
            collection.insert_one(face_info)
            print("Face data inserted into MongoDB")
        else:
            print("No faces detected in the image.")
    else:
        print(f"Error: {response.status_code}, {response.text}")

# Call the function to test the Face API
test_face_api()
