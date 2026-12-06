class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        m,n = len(board), len(board[0])
        found_words=[]
        word=[]
        visited = [[False]*n for _ in range(m)]

        moves = [[-1,0], [1,0], [0, -1], [0, 1]] # up, down, left, right

        trie = {}
        for w in words:
            root = trie
            for letter in w:
                if letter not in root:
                    root[letter] = {}
                root = root[letter]
            root["$"] = True

        def backtrack(r, c, trie_root):
            assert r>=0 and r<m and c>=0 and c<n

            if board[r][c] not in trie_root:
                return

            word.append(board[r][c])
            visited[r][c]=True
            trie_root = trie_root[board[r][c]]

            if "$" in trie_root:
                word_s = "".join(word)
                if word_s not in found_words:
                    found_words.append(word_s)

            for move in moves:
                r_next, c_next = (r+move[0], c+move[1])
                if r_next >=0 and r_next < m and c_next >=0 and c_next < n and board[r_next][c_next] in trie_root and not visited[r_next][c_next]:
                    backtrack(r_next, c_next, trie_root)
            
            word.pop()
            visited[r][c] = False
            # trie_root = old_trie_root
        
        for r in range(m):
            for c in range(n):
                backtrack(r,c, trie)
        
        return found_words
