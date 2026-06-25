#!/usr/bin/env python3
# ============================================================
# Movie Recommendation System
# Project: Enhancing User Experience in Mobile Application 
#          through Implementation of AI
# Author : Aditya Barad (UID: O23BCA110281)
# Mentor : Dr. Vandana Sivaraj
# Course : BCA Final Year | Chandigarh University (CU Online)
# Year   : 2025-26
# ============================================================

# Movie dataset - structured as list of dictionaries
movies = [
    {"title": "War",                       "genre": "Action",          "language": "Hindi",   "rating": 4.2},
    {"title": "3 Idiots",                  "genre": "Comedy/Drama",    "language": "Hindi",   "rating": 4.8},
    {"title": "Drishyam",                  "genre": "Thriller",        "language": "Hindi",   "rating": 4.6},
    {"title": "Interstellar",              "genre": "Science Fiction", "language": "English", "rating": 4.7},
    {"title": "Dangal",                    "genre": "Drama",           "language": "Hindi",   "rating": 4.5},
    {"title": "The Notebook",              "genre": "Romance",         "language": "English", "rating": 4.3},
    {"title": "Queen",                     "genre": "Drama",           "language": "Hindi",   "rating": 4.4},
    {"title": "Avengers: Endgame",         "genre": "Action",          "language": "English", "rating": 4.5},
    {"title": "The Shawshank Redemption",  "genre": "Drama",           "language": "English", "rating": 4.9},
    {"title": "Koi... Mil Gaya",           "genre": "Science Fiction", "language": "Hindi",   "rating": 4.1},
]


def get_recommendations(user_genre, movie_list):
    """
    Filters movie_list by matching user_genre (case-insensitive substring match).
    Returns results sorted by rating in descending order.
    
    Args:
        user_genre (str): Genre selected by the user
        movie_list (list): List of movie dictionaries
        
    Returns:
        list: Filtered and sorted list of matching movies
    """
    results = []
    
    # Iterate through all movies and match by genre
    for movie in movie_list:
        # Case-insensitive substring match
        # This allows "Drama" to match "Comedy/Drama"
        if user_genre.lower() in movie["genre"].lower():
            results.append(movie)
    
    # Sort matched movies by rating (highest first)
    # Using lambda function to extract rating as sort key
    results.sort(key=lambda x: x["rating"], reverse=True)
    
    return results


def display_results(recommendations):
    """
    Formats and displays recommendation results to the user.
    Shows a friendly message if no results are found.
    
    Args:
        recommendations (list): List of recommended movie dictionaries
    """
    if recommendations:
        print("\n  Recommended Movies:")
        print("  " + "-" * 46)
        for movie in recommendations:
            print(f"  Title    : {movie['title']}")
            print(f"  Genre    : {movie['genre']}")
            print(f"  Language : {movie['language']}")
            print(f"  Rating   : {movie['rating']} / 5.0")
            print("  " + "-" * 46)
    else:
        print("\n  No movies found for that genre.")
        print("  Try one of these genres:")
        print("  - Action")
        print("  - Drama")
        print("  - Comedy")
        print("  - Thriller")
        print("  - Romance")
        print("  - Science Fiction")


def main():
    """Main program flow - handles user interaction."""
    print("=" * 50)
    print("   Movie Recommendation System")
    print("   AI-Based Personalisation - BCA Project")
    print("=" * 50)
    print("\n  This system recommends movies based on your")
    print("  preferred genre. It uses content-based filtering")
    print("  to match your preferences with available movies.")
    print("\n  Available genres:")
    print("  Action | Drama | Comedy | Thriller | Romance | Science Fiction")
    
    user_genre = input("\n  Enter your preferred genre: ")
    
    # Get recommendations
    recommendations = get_recommendations(user_genre, movies)
    
    # Display results
    display_results(recommendations)
    
    print("\n  Thank you for using the recommendation system!")


if __name__ == "__main__":
    main()
