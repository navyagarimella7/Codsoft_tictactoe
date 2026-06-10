movies = {
    1: {"title": "The Dark Knight",          "genres": ["Action", "Crime", "Drama"]},
    2: {"title": "Inception",                "genres": ["Action", "Sci-Fi", "Thriller"]},
    3: {"title": "Interstellar",             "genres": ["Adventure", "Drama", "Sci-Fi"]},
    4: {"title": "The Matrix",               "genres": ["Action", "Sci-Fi"]},
    5: {"title": "Pulp Fiction",             "genres": ["Crime", "Drama"]},
    6: {"title": "The Godfather",            "genres": ["Crime", "Drama"]},
    7: {"title": "Forrest Gump",             "genres": ["Drama", "Romance"]},
    8: {"title": "The Shawshank Redemption", "genres": ["Drama"]},
    9: {"title": "Avengers: Endgame",        "genres": ["Action", "Adventure", "Sci-Fi"]},
   10: {"title": "Parasite",                "genres": ["Drama", "Thriller"]},
}

# Each user has rated some movies (1-5 stars)
user_ratings = {
    "Alice": {1: 5, 2: 5, 4: 5, 9: 3},
    "Bob":   {5: 5, 6: 5, 8: 5, 10: 4},
    "Carol": {2: 4, 3: 5, 4: 4, 7: 5},
    "David": {6: 4, 7: 5, 8: 4, 10: 5},
}


# ── 1. Content-Based Filtering ─────────────────────────────────────────────
# Recommend movies similar to one the user liked, based on shared genres.

def content_based(movie_id, top_n=3):
    target_genres = set(movies[movie_id]["genres"])
    scores = []

    for mid, info in movies.items():
        if mid == movie_id:
            continue
        common = target_genres & set(info["genres"])
        score  = len(common) / len(target_genres | set(info["genres"]))  # Jaccard similarity
        scores.append((score, info["title"]))

    scores.sort(reverse=True)
    return scores[:top_n]


# ── 2. Collaborative Filtering ─────────────────────────────────────────────
# Find users with similar taste, then recommend what they liked.

def similar_users(username):
    my_ratings = user_ratings[username]
    similarities = []

    for other, their_ratings in user_ratings.items():
        if other == username:
            continue
        common = set(my_ratings) & set(their_ratings)
        if not common:
            continue
        # Agreement = rated within 1 star of each other
        agreements = sum(1 for m in common if abs(my_ratings[m] - their_ratings[m]) <= 1)
        score = agreements / len(common)
        similarities.append((score, other))

    similarities.sort(reverse=True)
    return similarities


def collaborative(username, top_n=3):
    my_ratings = user_ratings[username]
    similar    = similar_users(username)
    candidates = {}

    for sim_score, other in similar:
        for mid, rating in user_ratings[other].items():
            if mid not in my_ratings and rating >= 4:   # only their good picks
                candidates[mid] = candidates.get(mid, 0) + sim_score * rating

    ranked = sorted(candidates.items(), key=lambda x: x[1], reverse=True)
    return [(score, movies[mid]["title"]) for mid, score in ranked[:top_n]]


# ── Demo ───────────────────────────────────────────────────────────────────

print("=" * 50)
print("CONTENT-BASED: Movies similar to 'Inception'")
print("=" * 50)
for score, title in content_based(movie_id=2):
    print(f"  {title:35s}  (similarity: {score:.2f})")

print()
print("=" * 50)
print("COLLABORATIVE: Recommendations for Alice")
print("=" * 50)
for score, title in collaborative("Alice"):
    print(f"  {title:35s}  (score: {score:.2f})")

print()
print("=" * 50)
print("COLLABORATIVE: Recommendations for Bob")
print("=" * 50)
for score, title in collaborative("Bob"):
    print(f"  {title:35s}  (score: {score:.2f})")
