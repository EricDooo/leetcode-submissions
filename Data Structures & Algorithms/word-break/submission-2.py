class TrieNode:
        def __init__(self):
            self.children = {}
            self.is_word = False
    
class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_word = True

    def search(self, s, i, j):
        node = self.root
        for ind in range(i, j+1):
            if s[ind] not in node.children:
                return False
            node = node.children[s[ind]]
        return node.is_word

class Solution:

    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        trie = Trie()
        for word in wordDict:
            trie.insert(word)

        n = len(s)
        dp = [False] * (n + 1)
        dp[n] = True

        for start in range(n - 1, -1, -1):
            node = trie.root

            for end in range(start, n):
                node = node.children.get(s[end])
                if node is None:
                    break

                if node.is_word and dp[end + 1]:
                    dp[start] = True
                    break

        return dp[0]
            