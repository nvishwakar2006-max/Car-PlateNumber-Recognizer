from authKey import SECRET_KEY
import base64
import requests

IMAGE_PATH = 'dataset/6.jpg'

# Encode image (not strictly needed, but fine to keep)
with open(IMAGE_PATH, 'rb') as image_file:
    img_base64 = base64.b64encode(image_file.read()).decode('utf-8')

# Plate Recognizer API endpoint
url = "https://api.platerecognizer.com/v1/plate-reader/"

# Send the image to the API
response = requests.post(
    url,
    files=dict(upload=open(IMAGE_PATH, 'rb')),
    headers={"Authorization": f"Token {SECRET_KEY}"}
)

# Handle the API response
if response.status_code != 200 and response.status_code != 201:
    print(f"Error: API request failed with status code {response.status_code}")
    print("Response:", response.text)
else:
    result_json = response.json()

    # Extract and print only the detected plate number
    if "results" in result_json and len(result_json["results"]) > 0:
        number = result_json["results"][0]["plate"].upper()
        print("Detected Plate Number:", number)
    else:
        print("No plate detected in the image.")
