# Movie Recommendation System

**Enhancing User Experience in a Mobile Application through Implementation of AI**

## Project Information

- **Student**: Aditya Barad (UID: O23BCA110281)
- **Course**: BCA Final Year
- **University**: Chandigarh University (CU Online)
- **Mentor**: Dr. Vandana Sivaraj
- **Platform**: Qollabb
- **Academic Year**: 2025-26

## Project Overview

This project demonstrates how Artificial Intelligence can be used to improve user experience in mobile applications through personalization. Specifically, it implements a content-based movie recommendation system where users select their preferred genres and receive tailored movie suggestions sorted by rating.

## Problem Statement

Mobile applications often show the same content to every user regardless of individual preferences. This results in:
- Time wasted searching through irrelevant content
- Decision fatigue from too many undifferentiated options
- Lower user engagement

## Solution

A Python-based recommendation system that:
- Accepts user genre preferences
- Filters the movie database by matching genres
- Sorts results by rating (best first)
- Returns a ranked list of relevant movies

## How It Works

### Algorithm: Content-Based Filtering

1. **Input**: User selects a preferred genre
2. **Processing**: System filters all movies where the genre contains the user's selected genre (case-insensitive substring match)
3. **Ranking**: Filtered movies are sorted by rating in descending order
4. **Output**: Top recommendations are displayed to the user

### Example

```
User Input: "Drama"

System Process:
- Matches: 3 Idiots (Comedy/Drama), The Shawshank Redemption (Drama), Dangal (Drama), Queen (Drama)
- Sort by rating: Shawshank (4.9) → 3 Idiots (4.8) → Dangal (4.5) → Queen (4.4)

Output: User sees highest-rated drama movies first
```

## Installation

### Requirements
- Python 3.6 or higher
- No external libraries required

### Setup

```bash
# Clone the repository
git clone https://github.com/aditya-barad/movie-recommendation

# Navigate to directory
cd movie-recommendation

# Run the program
python3 recommendation_system.py
```

## Usage

```
$ python3 recommendation_system.py

==================================================
   Movie Recommendation System
   AI-Based Personalisation - BCA Project
==================================================

  Available genres:
  Action | Drama | Comedy | Thriller | Romance | Science Fiction

  Enter your preferred genre: Drama

  Recommended Movies:
  --------------------------------------------------
  Title    : The Shawshank Redemption
  Genre    : Drama
  Language : English
  Rating   : 4.9 / 5.0
  --------------------------------------------------
  Title    : 3 Idiots
  Genre    : Comedy/Drama
  Language : Hindi
  Rating   : 4.8 / 5.0
  --------------------------------------------------
  ...
```

## Project Structure

```
movie-recommendation/
├── recommendation_system.py    # Main recommendation engine
├── README.md                   # This file
├── requirements.txt            # Dependencies (empty - no external libs)
└── Project_Report.docx         # Full project report with diagrams
```

## Dataset

The system uses a dataset of 10 movies covering 6 genres in 2 languages:

| Movie | Genre | Language | Rating |
|-------|-------|----------|--------|
| The Shawshank Redemption | Drama | English | 4.9 |
| 3 Idiots | Comedy/Drama | Hindi | 4.8 |
| Interstellar | Science Fiction | English | 4.7 |
| Drishyam | Thriller | Hindi | 4.6 |
| Dangal | Drama | Hindi | 4.5 |
| Avengers: Endgame | Action | English | 4.5 |
| War | Action | Hindi | 4.2 |
| Queen | Drama | Hindi | 4.4 |
| The Notebook | Romance | English | 4.3 |
| Koi... Mil Gaya | Science Fiction | Hindi | 4.1 |

## Testing

All test cases passed successfully:

| Test Case | Input | Expected | Result |
|-----------|-------|----------|--------|
| TC01 | Action | War, Avengers | ✓ PASS |
| TC02 | Drama | Shawshank, 3 Idiots, Dangal, Queen | ✓ PASS |
| TC03 | Thriller | Drishyam | ✓ PASS |
| TC04 | Romance | The Notebook | ✓ PASS |
| TC05 | Science Fiction | Interstellar, Koi Mil Gaya | ✓ PASS |
| TC06 | Horror | No results message | ✓ PASS |
| TC07 | drama (lowercase) | Same as Drama | ✓ PASS |
| TC08 | ACTION (uppercase) | Same as Action | ✓ PASS |

## Key Features

✅ **Content-Based Filtering**: Matches user preferences with movie attributes  
✅ **Case-Insensitive Input**: "drama", "Drama", "DRAMA" all work  
✅ **Substring Matching**: Catches composite genres (e.g., "Drama" matches "Comedy/Drama")  
✅ **Rating-Based Sorting**: Best movies appear first  
✅ **Clean Code**: Well-structured, documented, easy to extend  
✅ **No External Dependencies**: Uses only Python standard library  

## Limitations & Future Scope

### Current Limitations
- Small dataset (10 movies)
- Single attribute matching (genre only)
- No user history tracking
- Command-line interface only

### Future Enhancements

1. **Collaborative Filtering**: Add user interaction data to recommend based on similar users' preferences
2. **Larger Dataset**: Integrate with TMDB API for thousands of real movies
3. **Mobile Frontend**: Build a Flutter-based UI for actual mobile app
4. **Machine Learning**: Implement neural collaborative filtering for better accuracy
5. **Real-Time Tracking**: Log user behavior to improve recommendations over time
6. **Multi-Criteria Filtering**: Add filters for language, year, minimum rating, etc.

## Technical Details

### Algorithm Complexity
- **Time**: O(n) where n = number of movies (single pass through dataset)
- **Space**: O(k) where k = number of matching movies (output size)

### Why Content-Based Filtering?
- No cold-start problem (works without user history)
- Simple to understand and implement
- Computationally efficient
- Good starting point for small systems

## Project Milestones

- ✅ **Week 1**: Literature Review - Study existing recommendation systems
- ✅ **Week 2**: System Analysis - Define requirements and scope
- ✅ **Week 3-4**: System Design - Create architecture, diagrams, database schema
- ✅ **Week 5-6**: Implementation - Write Python code and test
- ✅ **Week 7**: Testing - Execute test cases and document results
- ✅ **Week 8**: Documentation - Complete project report and prepare submission

## Learning Outcomes

This project demonstrates understanding of:
- Artificial Intelligence applications in mobile apps
- Recommendation system algorithms (content-based filtering)
- Software development lifecycle (analysis → design → implementation → testing)
- Database design and data structures
- Python programming and functional decomposition
- Testing and quality assurance

## References

1. Aggarwal, C. C. (2016). Recommender systems: The textbook. Springer.
2. Ricci, F., Rokach, L., & Shapira, B. (2015). Recommender systems handbook (2nd ed.). Springer.
3. Google. (2023). Content-based filtering. Machine Learning Crash Course.
4. Netflix Technology Blog. (2022). Recommendations and personalisation at Netflix.
5. IBM. (2023). What is a recommendation engine? IBM Think.

## Author

**Aditya Barad**  
BCA Final Year Student  
Chandigarh University (CU Online)  
Email: [your-email@university.ac.in]

## License

Academic use only. Part of BCA Final Year Project requirement.

---

**Project Submission Date**: June 2026  
**Status**: Complete ✓
