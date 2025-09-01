# ==========================
# 字符串算法模板
# 包含：KMP + Trie
# ==========================

# --------------------------
# 1. KMP (字符串匹配)
# --------------------------
def build_kmp_table(pattern):
    n = len(pattern)
    lps = [0] * n
    length = 0
    i = 1
    while i < n:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    lps = build_kmp_table(pattern)
    i = j = 0
    res = []
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
        if j == len(pattern):
            res.append(i - j)
            j = lps[j - 1]
        elif i < len(text) and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return res

# --------------------------
# 2. Trie (字典树)
# --------------------------
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end

    def starts_with(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True

# --------------------------
# 示例
# --------------------------
if __name__ == "__main__":
    print("KMP:", kmp_search("ababcabcacbab", "abcac"))

    trie = Trie()
    trie.insert("apple")
    print(trie.search("apple"))    # True
    print(trie.starts_with("app")) # True
    print(trie.search("app"))      # False
