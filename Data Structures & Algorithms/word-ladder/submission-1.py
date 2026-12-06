class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # do bfs. complexity: keep track of parents

        ord_a = ord('a')
        visited=set()

        queue=deque([beginWord])
        level=0
        entries_this_level=1

        while queue:
            word = queue.popleft()
            # print("popped word", word)
            if word == endWord:
                return level+1
            
            # options: change first letter, if in wordlist and not visited, then change second, etc
            for letter_idx in range(len(word)):
                new_word_l = list(word)
                ord_l = ord(word[letter_idx])
                for delta in range(1, 26):
                    new_letter = chr(ord_a + (((ord_l - ord_a) + delta) % 26))
                    new_word_l[letter_idx] = new_letter
                    new_word = "".join(new_word_l)
                    # print(f"\tnew_word:{new_word}, ord_l={ord_l}, ord_a={ord_a}, delta={delta}, ((ord_l - ord_a) + delta) % 26={((ord_l - ord_a) + delta) % 26}")
                    if new_word in wordList and new_word not in visited:
                        visited.add(new_word)
                        queue.append(new_word)
            
            # if this was the last item at the current level, increment
            entries_this_level -= 1
            if entries_this_level == 0:
                level +=1
                entries_this_level = len(queue)

        return 0




