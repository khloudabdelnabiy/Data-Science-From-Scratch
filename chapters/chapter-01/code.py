"""
Chapter 01 — Introduction
Independent practice implementation inspired by the topics in:
Joel Grus, Data Science from Scratch, 2nd Edition (2019).

Run:
    python code.py
"""

from collections import Counter, defaultdict


# ---------------------------------------------------------------------
# 1. Sample social network
# ---------------------------------------------------------------------

users = [
    {"id": 0, "name": "Hero"},
    {"id": 1, "name": "Dunn"},
    {"id": 2, "name": "Sue"},
    {"id": 3, "name": "Chi"},
    {"id": 4, "name": "Thor"},
    {"id": 5, "name": "Clive"},
    {"id": 6, "name": "Hicks"},
    {"id": 7, "name": "Devin"},
    {"id": 8, "name": "Kate"},
    {"id": 9, "name": "Klein"},
]

friendship_pairs = [
    (0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 4),
    (4, 5), (5, 6), (5, 7), (6, 8), (7, 8), (8, 9),
]

# Create an empty friend list for every known user.
friendships = {user["id"]: [] for user in users}

# Add each friendship in both directions because the network is undirected.
for user_a, user_b in friendship_pairs:
    friendships[user_a].append(user_b)
    friendships[user_b].append(user_a)


def number_of_friends(user_id):
    """Return the number of direct friends for one user."""
    return len(friendships[user_id])


def degree_ranking():
    """Return (user_id, degree) pairs from highest to lowest degree."""
    degrees = [
        (user["id"], number_of_friends(user["id"]))
        for user in users
    ]
    return sorted(degrees, key=lambda item: item[1], reverse=True)


total_connections = sum(number_of_friends(user["id"]) for user in users)
average_degree = total_connections / len(users)

print("\n1) NETWORK SUMMARY")
print("Total degree count:", total_connections)
print("Average degree:", average_degree)
print("Degree ranking:", degree_ranking())


# ---------------------------------------------------------------------
# 2. Friends of friends and mutual-friend counts
# ---------------------------------------------------------------------

def friends_of_friends(user_id):
    """
    Count candidate users reachable through a direct friend.

    Excludes the target user and people who are already direct friends.
    The Counter value is the number of mutual-friend paths found.
    """
    direct_friends = set(friendships[user_id])

    candidate_ids = (
        second_degree_id
        for friend_id in friendships[user_id]
        for second_degree_id in friendships[friend_id]
        if second_degree_id != user_id
        and second_degree_id not in direct_friends
    )

    return Counter(candidate_ids)


print("\n2) FRIEND-OF-FRIEND SUGGESTIONS")
for candidate_id, mutual_count in friends_of_friends(3).most_common():
    print(f"User {candidate_id}: {mutual_count} mutual friend(s)")


# ---------------------------------------------------------------------
# 3. Shared interests using reverse indexes
# ---------------------------------------------------------------------

interests = [
    (0, "Hadoop"), (0, "Big Data"), (0, "HBase"), (0, "Java"),
    (0, "Spark"), (0, "Storm"), (0, "Cassandra"),
    (1, "NoSQL"), (1, "MongoDB"), (1, "Cassandra"),
    (1, "HBase"), (1, "Postgres"),
    (2, "Python"), (2, "scikit-learn"), (2, "scipy"),
    (2, "numpy"), (2, "statsmodels"), (2, "pandas"),
    (3, "R"), (3, "Python"), (3, "statistics"),
    (3, "regression"), (3, "probability"),
    (4, "machine learning"), (4, "regression"),
    (4, "decision trees"), (4, "libsvm"),
    (5, "Python"), (5, "R"), (5, "Java"), (5, "C++"),
    (5, "Haskell"), (5, "programming languages"),
    (6, "statistics"), (6, "probability"), (6, "mathematics"),
    (6, "theory"),
    (7, "machine learning"), (7, "scikit-learn"),
    (7, "Mahout"), (7, "neural networks"),
    (8, "neural networks"), (8, "deep learning"),
    (8, "Big Data"), (8, "artificial intelligence"),
    (9, "Hadoop"), (9, "Java"), (9, "MapReduce"), (9, "Big Data"),
]

users_by_interest = defaultdict(list)
interests_by_user = defaultdict(list)

for user_id, interest in interests:
    users_by_interest[interest].append(user_id)
    interests_by_user[user_id].append(interest)


def users_with_interest(target_interest):
    """Find users who have an exact matching interest."""
    return users_by_interest[target_interest]


def shared_interest_counts(user_id):
    """Count how many interests each other user shares with user_id."""
    matching_users = (
        other_user_id
        for interest in interests_by_user[user_id]
        for other_user_id in users_by_interest[interest]
        if other_user_id != user_id
    )
    return Counter(matching_users)


print("\n3) SHARED INTERESTS")
print("Users interested in Python:", users_with_interest("Python"))
print("Users sharing interests with user 3:",
      shared_interest_counts(3).most_common())


# ---------------------------------------------------------------------
# 4. Salary and experience: grouping into buckets
# ---------------------------------------------------------------------

salaries_and_tenures = [
    (83000, 8.7), (88000, 8.1), (48000, 0.7),
    (76000, 6.0), (69000, 6.5), (76000, 7.5),
    (60000, 2.5), (83000, 10.0), (48000, 1.9),
    (63000, 4.2),
]


def experience_bucket(years):
    """Map years of experience to a readable category."""
    if years < 2:
        return "under 2 years"
    if years < 5:
        return "2 to under 5 years"
    return "5 years or more"


salary_by_bucket = defaultdict(list)

for salary, years in salaries_and_tenures:
    salary_by_bucket[experience_bucket(years)].append(salary)

average_salary_by_bucket = {
    bucket: sum(salaries) / len(salaries)
    for bucket, salaries in salary_by_bucket.items()
}

print("\n4) AVERAGE SALARY BY EXPERIENCE BUCKET")
for bucket, average_salary in average_salary_by_bucket.items():
    print(f"{bucket}: ${average_salary:,.2f}")


# ---------------------------------------------------------------------
# 5. A simple rule-based paid-account example
# ---------------------------------------------------------------------

def predict_paid_account(years_experience):
    """
    Demonstration rule only.

    These thresholds are illustrative and are not a trained or validated
    machine-learning model.
    """
    if years_experience < 3:
        return "paid"
    if years_experience < 8.5:
        return "unpaid"
    return "paid"


print("\n5) RULE-BASED EXAMPLE")
for years in [0.7, 4.2, 7.5, 10.0]:
    print(years, "years ->", predict_paid_account(years))


# ---------------------------------------------------------------------
# 6. Most common words in interests
# ---------------------------------------------------------------------

word_counts = Counter(
    word
    for _user_id, interest in interests
    for word in interest.lower().split()
)

print("\n6) MOST COMMON INTEREST WORDS")
for word, count in word_counts.most_common():
    if count > 1:
        print(f"{word}: {count}")


if __name__ == "__main__":
    print("\nChapter 01 walkthrough completed.")
