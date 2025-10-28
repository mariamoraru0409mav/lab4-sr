import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from bs4 import BeautifulSoup


def load_data():
    with open("tesco_sample.json", "r", encoding="utf-8") as f:
        return json.load(f)


def get_similarity_matrix(products):
    descriptions = []

    # Preprocess descriptions
    for product in products:
        current_description = product["description"]
        current_description = BeautifulSoup(
            current_description, "html.parser"
        ).get_text()  # Remove HTML
        current_description = current_description.lower()  # Convert to lowercase
        descriptions.append(current_description)

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(descriptions)
    return cosine_similarity(tfidf_matrix)


def log_5_top_similar(products, sim_matrix):
    pairs = []
    for i in range(len(products)):
        for j in range(i + 1, len(products)):
            if products[i]["name"] != products[j]["name"]:
                pairs.append(
                    [sim_matrix[i][j], products[i]["name"], products[j]["name"]]
                )
    pairs.sort(key=lambda x: x[0], reverse=True)

    for i in range(5):
        print(f"{pairs[i][1]} WITH {pairs[i][2]} HAVE SIMILARITY: {pairs[i][0]:.5f}")


if __name__ == "__main__":
    products = load_data()
    sim_matrix = get_similarity_matrix(products)
    log_5_top_similar(products, sim_matrix)
