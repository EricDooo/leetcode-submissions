from collections import deque

class TrieNode():
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endOfWord = True

    def search(self, word: str) -> bool:
        stack = [(self.root, 0)]

        while stack:
            node, i = stack.pop()
            if i == len(word):
                if node.endOfWord:
                    return True
                continue
            char = word[i]
            if char == ".":
                for child in node.children.values():
                    stack.append((child, i + 1))
            else:
                child = node.children.get(char)
                if child is not None:
                    stack.append((child, i + 1))

        return False
        
