"""Generate data/books.csv and data/publishers.csv — a small, simple dataset for a beginner SQL
drill series. Variant of tasks/008_.../ (same skill ladder: WHERE -> CASE WHEN), new story.

Run from the task folder: `python data/generate_data.py`
"""
import numpy as np
import pandas as pd

SEED = 500


def main():
    rng = np.random.default_rng(SEED)

    publishers = pd.DataFrame({
        "publisher": ["Northwind Press", "Lighthouse Books", "Cedar & Pine", "Harbor House", "Quill & Ink"],
        "country": ["USA", "UK", "Canada", "USA", "UK"],
        "founded_year": [1988, 1975, 2002, 1963, 1994],
    })

    n = 40
    genres = ["Fiction", "Non-Fiction", "Sci-Fi", "Mystery", "Biography"]
    genre_probs = [0.3, 0.2, 0.2, 0.2, 0.1]

    titles = [f"Title {i:03d}" for i in range(1, n + 1)]
    authors = [f"Author_{a}" for a in rng.integers(1, 25, size=n)]

    book_id = np.arange(1, n + 1)
    genre = rng.choice(genres, size=n, p=genre_probs)
    price = np.round(rng.uniform(6, 42, size=n), 2)
    stock_quantity = rng.integers(0, 200, size=n)
    publisher = rng.choice(publishers["publisher"], size=n)
    published_year = rng.integers(1990, 2025, size=n)

    books = pd.DataFrame({
        "book_id": book_id,
        "title": titles,
        "author": authors,
        "genre": genre,
        "price": price,
        "stock_quantity": stock_quantity,
        "publisher": publisher,
        "published_year": published_year,
    })

    books.to_csv("data/books.csv", index=False)
    publishers.to_csv("data/publishers.csv", index=False)
    print(f"Wrote data/books.csv ({len(books)} rows), data/publishers.csv ({len(publishers)} rows)")


if __name__ == "__main__":
    main()
