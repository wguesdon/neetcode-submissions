from collections import defaultdict
from typing import List

class Solution:
    """Group words that are anagrams."""

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """Group words by their letter counts.

        Args:
            strs: Words made up of lowercase English letters.

        Returns:
            Groups of anagrams in any order.
        """
        # Each key maps to a list of original words.
        groups = defaultdict(list)

        for word in strs:
            # Start fresh for each word, with one count per letter.
            counts = [0] * 26
            for letter in word:
                # Map "a" to index 0, "b" to 1, and "z" to 25.
                counts[ord(letter) - ord("a")] += 1

            # A tuple can serve as a dictionary key, but a list cannot.
            # Append the original word, not its counts.
            groups[tuple(counts)].append(word)

        return list(groups.values())