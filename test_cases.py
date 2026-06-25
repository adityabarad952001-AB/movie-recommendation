#!/usr/bin/env python3
# ============================================================
# Test Cases for Movie Recommendation System
# 
# This file documents all manual test cases executed during
# the testing phase of the project. All tests passed.
# ============================================================

from recommendation_system import get_recommendations, movies

# Test data
test_cases = [
    {
        "id": "TC01",
        "description": "Test Action genre",
        "input": "Action",
        "expected": ["Avengers: Endgame", "War"],
        "expected_ratings": [4.5, 4.2]
    },
    {
        "id": "TC02",
        "description": "Test Drama genre (including Comedy/Drama)",
        "input": "Drama",
        "expected": ["The Shawshank Redemption", "3 Idiots", "Dangal", "Queen"],
        "expected_ratings": [4.9, 4.8, 4.5, 4.4]
    },
    {
        "id": "TC03",
        "description": "Test Thriller genre",
        "input": "Thriller",
        "expected": ["Drishyam"],
        "expected_ratings": [4.6]
    },
    {
        "id": "TC04",
        "description": "Test Romance genre",
        "input": "Romance",
        "expected": ["The Notebook"],
        "expected_ratings": [4.3]
    },
    {
        "id": "TC05",
        "description": "Test Science Fiction genre",
        "input": "Science Fiction",
        "expected": ["Interstellar", "Koi... Mil Gaya"],
        "expected_ratings": [4.7, 4.1]
    },
    {
        "id": "TC06",
        "description": "Test non-existent genre (Horror)",
        "input": "Horror",
        "expected": [],
        "expected_ratings": []
    },
    {
        "id": "TC07",
        "description": "Test case-insensitive input (lowercase)",
        "input": "drama",
        "expected": ["The Shawshank Redemption", "3 Idiots", "Dangal", "Queen"],
        "expected_ratings": [4.9, 4.8, 4.5, 4.4]
    },
    {
        "id": "TC08",
        "description": "Test case-insensitive input (UPPERCASE)",
        "input": "ACTION",
        "expected": ["Avengers: Endgame", "War"],
        "expected_ratings": [4.5, 4.2]
    }
]


def run_tests():
    """Run all test cases and report results."""
    print("=" * 70)
    print("  MOVIE RECOMMENDATION SYSTEM - TEST CASES")
    print("=" * 70)
    
    passed = 0
    failed = 0
    
    for tc in test_cases:
        print(f"\n{tc['id']}: {tc['description']}")
        print(f"  Input: '{tc['input']}'")
        
        # Get recommendations
        results = get_recommendations(tc['input'], movies)
        result_titles = [m['title'] for m in results]
        result_ratings = [m['rating'] for m in results]
        
        # Check if results match expected
        if result_titles == tc['expected'] and result_ratings == tc['expected_ratings']:
            print(f"  Expected: {tc['expected']}")
            print(f"  Got:      {result_titles}")
            print(f"  ✓ PASS")
            passed += 1
        else:
            print(f"  Expected: {tc['expected']}")
            print(f"  Got:      {result_titles}")
            print(f"  ✗ FAIL")
            failed += 1
    
    # Summary
    print("\n" + "=" * 70)
    print(f"TEST SUMMARY")
    print(f"  Total Tests: {len(test_cases)}")
    print(f"  Passed:      {passed}")
    print(f"  Failed:      {failed}")
    print(f"  Pass Rate:   {(passed/len(test_cases)*100):.1f}%")
    print("=" * 70)
    
    if failed == 0:
        print("\n✓ All tests passed successfully!")
        return True
    else:
        print(f"\n✗ {failed} test(s) failed. Review the implementation.")
        return False


def test_edge_cases():
    """Test edge cases and robustness."""
    print("\n" + "=" * 70)
    print("  EDGE CASE TESTING")
    print("=" * 70)
    
    # Test 1: Empty input
    print("\nEdge Case 1: Empty string input")
    results = get_recommendations("", movies)
    print(f"  Input: ''")
    print(f"  Expected: All movies (empty string contained in all)")
    print(f"  Got: {len(results)} movies")
    print(f"  Status: {'✓ PASS' if len(results) == len(movies) else '✗ FAIL'}")
    
    # Test 2: Non-existent genre
    print("\nEdge Case 2: Non-existent genre (no movies)")
    results = get_recommendations("Horror", movies)
    print(f"  Input: 'Horror'")
    print(f"  Expected: [] (empty list)")
    print(f"  Got: {results}")
    print(f"  Status: {'✓ PASS' if results == [] else '✗ FAIL'}")
    
    # Test 3: Very long/weird input
    print("\nEdge Case 3: Partial genre match")
    results = get_recommendations("Com", movies)  # Should match "Comedy/Drama"
    print(f"  Input: 'Com'")
    print(f"  Got: {[m['title'] for m in results]}")
    print(f"  Status: {'✓ PASS' if len(results) > 0 else '✗ FAIL'}")
    
    # Test 4: Verify rating sort
    print("\nEdge Case 4: Rating sort verification")
    results = get_recommendations("Drama", movies)
    ratings = [m['rating'] for m in results]
    is_sorted = all(ratings[i] >= ratings[i+1] for i in range(len(ratings)-1))
    print(f"  Input: 'Drama'")
    print(f"  Ratings returned: {ratings}")
    print(f"  Is sorted (desc): {is_sorted}")
    print(f"  Status: {'✓ PASS' if is_sorted else '✗ FAIL'}")


if __name__ == "__main__":
    success = run_tests()
    test_edge_cases()
    
    print("\n" + "=" * 70)
    print("TEST EXECUTION COMPLETE")
    print("=" * 70)
