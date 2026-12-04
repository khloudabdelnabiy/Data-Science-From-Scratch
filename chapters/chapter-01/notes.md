# Chapter 01 — Introduction

## 1. What is data science?

The chapter introduces data science through a practical definition: **a data scientist extracts insights from messy data**.

The role is interdisciplinary. Depending on the problem, it can involve:
- programming and software engineering,
- statistics and mathematical reasoning,
- machine learning,
- understanding the real-world subject being studied,
- communicating findings so that people can make decisions.

The important idea is not simply to run an algorithm. It is to start with a question, understand the available data, organize it, analyze it, and interpret the result.

## 2. The DataSciencester scenario

The chapter uses a fictional social network for data scientists called DataSciencester. We are asked to explore questions about its users.

This scenario introduces several common data-science tasks:
- Who is important in the network?
- Who might a user want to connect with?
- Do people with more experience earn higher salaries?
- Which users might pay for an account?
- Which topics are popular?

Each question requires a different way of organizing or summarizing data.

## 3. Finding key connectors

### Data representation

A user is represented by a dictionary containing an ID and a name. A friendship is represented by a pair of user IDs.

A list of friendship pairs is easy to store, but repeatedly searching the entire list to find one user's friends is inefficient.

### Adjacency representation

We can transform the pairs into a dictionary:

- key: a user ID
- value: a list of that user's friend IDs

This is an adjacency-list representation of a graph.

Because friendship is mutual in this example, each pair `(a, b)` adds `b` to `a`'s friends and `a` to `b`'s friends.

### Degree and degree centrality

A user's degree is the number of direct connections they have.

For this small network:

\[
\text{degree}(u) = |\text{friends}(u)|
\]

The average number of connections is:

\[
\text{average degree} =
\frac{\text{total degrees across users}}{\text{number of users}}
\]

In an undirected network, each friendship contributes two to the total degree count because it appears in both users' friend lists.

**Interpretation caution:** a high degree is one simple measure of network importance. It does not capture every possible meaning of being central. A person with fewer connections may still occupy a strategically important position in the network.

## 4. Data Scientists You May Know

A natural recommendation idea is **friends of friends**.

For a target user:
1. Visit each direct friend.
2. Visit each friend's connections.
3. Exclude the target user.
4. Exclude people who are already direct friends.
5. Count repeated appearances to measure the number of mutual friends.

A `Counter` is useful because it stores each candidate and the number of times that candidate appears.

The chapter then introduces a second recommendation signal: **shared interests**.

### Reverse indexes

Suppose interests are stored as `(user_id, interest)` pairs. Searching the full list for every query requires scanning all records repeatedly.

We can build two indexes:

- `users_by_interest`: interest → users who have it
- `interests_by_user`: user → interests they have

These indexes make it easier to find users who share interests and to count how often another user appears across the target user's interests.

A practical recommender could combine multiple signals, such as mutual friends and shared interests. The chapter presents the ingredients, not a fully evaluated production recommendation system.

## 5. Salaries and experience

The chapter explores a small dataset containing salary and years of experience.

The first idea is to group salaries by exact experience value. That is not useful when every observation has a different experience value: each group contains only one person.

### Bucketing

Instead, create meaningful experience ranges (buckets), then calculate the average salary in each group.

For example:
- less than 2 years,
- from 2 to less than 5 years,
- 5 years or more.

For each bucket:

\[
\text{group mean} =
\frac{\text{sum of salaries in the group}}{\text{number of salaries in the group}}
\]

The result can reveal a pattern in this small sample. However, the selected bucket boundaries are arbitrary, and the data is too limited to establish a general causal claim.

**Key lesson:** grouping can make data easier to interpret, but the choices made during grouping affect the result.

## 6. Paid accounts

The chapter next considers a binary outcome: whether an account is paid or unpaid.

A simple rule assigns a label based on experience ranges. This is a basic example of a rule-based classifier.

However:
- the thresholds were chosen by visually inspecting a tiny dataset,
- the sample is too small to evaluate reliability,
- the rule does not produce a calibrated probability,
- performance on unseen users has not been measured.

A real predictive model requires more data, a clear evaluation strategy, and validation on observations not used to create the model.

## 7. Topics of interest

The final example counts popular words in users' interests.

The workflow is:
1. Convert each interest string to lowercase.
2. Split it into words.
3. Count each word.
4. Inspect the most frequent terms.

`Counter` is a convenient tool for frequency counting.

This is a simple text-analysis technique. It is useful for an initial overview, but it does not understand context or meaning. For example, splitting text into words may not always preserve multi-word concepts.

## 8. Big-picture takeaways

- Data science begins with questions, not algorithms.
- Data representation affects how efficiently questions can be answered.
- Dictionaries and indexes can make repeated lookups easier.
- A simple metric is useful, but it may not capture the whole concept.
- Grouping numeric data can reveal patterns, while arbitrary boundaries can distort interpretation.
- A rule that looks plausible is not automatically a reliable predictive model.
- Frequency counts are a starting point for text analysis, not a complete understanding of language.

## 9. Key Python tools used

| Tool | Role in this chapter |
|---|---|
| `list` | Store users, pairs, and collections |
| `tuple` | Represent a pair of IDs or values |
| `dict` | Map user IDs to records or connections |
| `set` | Check membership and avoid duplicates |
| `Counter` | Count repeated items |
| `defaultdict` | Build grouped collections without manual initialization |
| `sum()` | Aggregate numeric values |
| `sorted()` | Rank users or groups |
| list comprehensions | Transform and filter collections |

## 10. Questions to test your understanding

1. Why is an adjacency dictionary more convenient than scanning every friendship pair for each lookup?
2. Why does the sum of degrees equal twice the number of undirected friendship edges?
3. Why should a friend-of-friend recommendation exclude existing friends?
4. What does the count of mutual friends represent?
5. Why did grouping by exact experience fail to provide a useful summary?
6. How can bucket boundaries change the interpretation of salary data?
7. Why is the paid-account rule not enough to claim that we have a reliable machine-learning model?
8. What information is lost when interests are reduced to individual word counts?
