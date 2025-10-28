# Cosine Similary Lab

This script implements a text-based similarity by comparing descriptions of Tesco products, using TF-IDF vectorization and cosine similarity to find the most similar products.

## Steps

- Reads products from JSON array
- Cleans the descriptions with : removes HTML tags, uses lowercase for all words, removes stop words
- Computes TF-IDF vectors for all descriptions
- Prints top 5 similar pairs

## Result

1. Henri Wintermans Corona Sumatra Single WITH Leobancroft Kids 24 Pack Mini Band Pastel HAVE SIMILARITY: 1.00000
2. Tesco Numerical Candle 1 WITH Tesco Numerical Candle 3 HAVE SIMILARITY: 1.00000
3. Tesco Numerical Candle 1 WITH Tesco Numerical Candle 5 HAVE SIMILARITY: 1.00000
4. Tesco Numerical Candle 1 WITH Tesco Numerical Candle 6 HAVE SIMILARITY: 1.00000
5. Tesco Numerical Candle 3 WITH Tesco Numerical Candle 5 HAVE SIMILARITY: 1.00000
