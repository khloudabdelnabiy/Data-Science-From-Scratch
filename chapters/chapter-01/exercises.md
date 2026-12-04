# Chapter 01 — Exercises

Try to solve these independently before checking the book or other references. Add your solutions below each task or in a separate `solutions.py` file.

## A. Network structure

1. Write a function `get_friend_names(user_id)` that returns the names of a user's direct friends.
2. Find the user or users with the smallest degree.
3. Verify programmatically that every friendship is represented in both directions.
4. Explain why the sum of all degrees is twice the number of friendship pairs.

## B. Recommendations

5. Modify the friend-of-friend function so it returns candidate names rather than IDs.
6. For every user, find the candidate with the largest number of mutual friends.
7. Create a combined recommendation score:
   - 1 point for each mutual friend,
   - 1 point for each shared interest.

   State clearly that this is a simple heuristic, not a validated recommendation model.

## C. Interests

8. Write a function that returns all distinct interests for a given user.
9. Find the most popular exact interest (not individual words).
10. Compare exact-interest counting with word counting. Give one example where they answer different questions.

## D. Salary analysis

11. Calculate the median salary for each experience bucket.
12. Change the bucket boundaries and observe how the group averages change.
13. Explain why a relationship between experience and salary does not, by itself, prove that experience causes higher salary.

## E. Critical thinking

14. What additional data would you want before building a paid-account prediction model?
15. How would you split data into training and test sets if the data represented users collected over time?
16. What could go wrong if a recommendation system uses only mutual-friend counts?

## Mini-project

Create a small synthetic professional network with at least 15 users.

Your program should:
- store users and friendship edges,
- calculate each user's degree,
- identify friend-of-friend candidates,
- count shared interests,
- print the top three candidate recommendations for a selected user.

Include a short `README` explaining your data design, assumptions, and limitations.
