# Task 1.2: Create a book dictionary
book = {
    "title": "To Kill a Mockingbird",
    "author": "Harper Lee",
    "year_published": 1960
}
print(book)

# Task 2.1: Access the author
author_name = book["author"]
print(f"The author of the book is: {author_name}")

# Task 2.2: Update publication year
book["year_published"] = 1961
print("Updated year:", book["year_published"])
assert book["year_published"] == 1961

# Task 2.3: Add a new genre
book["genre"] = "Fiction"
print("Genre:", book["genre"])
assert "genre" in book
print("Keys:", list(book.keys()))
