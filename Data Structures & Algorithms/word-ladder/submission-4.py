class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # do bfs. complexity: keep track of parents

        ord_a = ord('a')
        visited=set({beginWord})
        word_list = set(wordList)

        queue=deque([(beginWord,0)])
        # level=0
        # entries_this_level=1

        while queue:
            word,level = queue.popleft()

            if word == endWord:
                return level+1
                # return level+1
            
            # options: change first letter, if in wordlist and not visited, then change second, etc
            for letter_idx in range(len(word)):
                new_word_l = list(word)
                ord_l = ord(word[letter_idx])
                for delta in range(1, 26):
                    new_letter = chr(ord_a + (((ord_l - ord_a) + delta) % 26))
                    new_word_l[letter_idx] = new_letter
                    new_word = "".join(new_word_l)

                    if new_word in word_list and new_word not in visited:
                        visited.add(new_word)
                        queue.append((new_word, level+1))
            
            # if this was the last item at the current level, increment
            # entries_this_level -= 1
            # if entries_this_level == 0:
            #     level +=1
            #     entries_this_level = len(queue)

        return 0




