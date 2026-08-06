"""Autocomplete engine providing fast prefix completion suggestions for search inputs."""

from typing import Dict, List, Set, Optional
from src.search.search_utils import normalize_query


class TrieNode:
    """Represents a node in the Autocomplete Trie structure."""

    def __init__(self):
        self.children: Dict[str, "TrieNode"] = {}
        self.is_end_of_word: bool = False
        self.suggestions: Set[str] = set()


class AutocompleteEngine:
    """Trie-backed autocomplete engine offering instant prefix suggestions."""

    def __init__(self):
        """Initializes empty trie root."""
        self.root = TrieNode()

    def insert(self, text: str) -> None:
        """Inserts a word or phrase into the autocomplete Trie index."""
        normalized = normalize_query(text)
        if not normalized:
            return

        node = self.root
        for char in normalized:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.suggestions.add(text)

        node.is_end_of_word = True

    def get_suggestions(self, prefix: str, limit: int = 5) -> List[str]:
        """Retrieves top suggestion strings matching the prefix."""
        normalized = normalize_query(prefix)
        if not normalized:
            return []

        node = self.root
        for char in normalized:
            if char not in node.children:
                return []
            node = node.children[char]

        results = sorted(list(node.suggestions), key=lambda x: (len(x), x))
        return results[:limit]

    def clear(self) -> None:
        """Clears all indexed autocomplete suggestions."""
        self.root = TrieNode()
