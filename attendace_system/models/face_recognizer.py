from deepface import DeepFace
import os
import pickle

DATASET_PATH = "dataset/face_data"
EMBEDDINGS_FILE = "embeddings/embeddings.pkl"

def generate_embeddings():

    embeddings = []

    for user_name in os.listdir(DATASET_PATH):

        user_folder = os.path.join(DATASET_PATH, user_name)

        if os.path.isdir(user_folder):

            for image_name in os.listdir(user_folder):

                image_path = os.path.join(user_folder, image_name)

                try:

                    embedding = DeepFace.represent(
                        img_path=image_path,
                        model_name='Facenet',
                        enforce_detection=False
                    )

                    embeddings.append({
                        "name": user_name,
                        "embedding": embedding[0]["embedding"]
                    })

                    print(f"Processed: {image_path}")

                except Exception as e:
                    print("Error:", e)

    os.makedirs("embeddings", exist_ok=True)

    with open(EMBEDDINGS_FILE, "wb") as f:
        pickle.dump(embeddings, f)

    print("Embeddings saved successfully!")