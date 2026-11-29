##Problem 1.
#Count Lakes->  O(m*n)
"""Mark ocean water starting from boundaries.
Remaining water cells are lakes.
Count connected components of remaining water."""
#Eg.
    #Input: grid = [
    #    [0, 1, 0, 0],
    #    [1, 0, 1, 0],
    #    [0, 1, 0, 1],
    #    [0, 0, 1, 0]
    #]
    # 0-> water, 1-> land
       
from collections import deque
  
def count_lakes(grid):
    if not grid: return 0
    n = len(grid)
    m = len(grid[0])
    visited = set()

    def bfs(r, c):
        queue = deque([(r, c)])
        visited.add((r, c))

        while queue:
            x, y = queue.popleft()
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] == 0 and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append((nx, ny))

    #Mark ocean and boundary-connected water cells as visited
    for i in range(n):
        for j in range(m):
            if (i == 0 or i == n-1 or j == 0 or j == m-1) and grid[i][j] == 0 and (i, j) not in visited:
                bfs(i, j)

     
    lakes = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 0 and (i, j) not in visited:
                bfs(i, j)
                lakes += 1
    return lakes


######################################################################################################

##Problem 2.
#Island Perimiter-> O(m*n)
"""
Every land contributes 4 edges.
Eg. grid = [1,1] ans = 6 (4 for first cell, 4 for second cell, but they share 2 edges so subtract 2)
Subtract 2 whenever neighboring land exists.
"""
def islandPerimeter(grid):
    rows = len(grid)
    cols = len(grid[0])
    perimeter = 0
    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == 1:
                perimeter += 4

                if r > 0 and grid[r - 1][c] == 1:
                    perimeter -= 2

                if c > 0 and grid[r][c - 1] == 1:
                    perimeter -= 2
    return perimeter

######################################################################################################
##Problem 3.
#Number of Enclaves -> O(m*n)
"""
Remove all land connected to boundary.
Remaining land cells are enclaves.
"""
from collections import deque

def numEnclaves(grid):
    if not grid: return 0
    n = len(grid)
    m = len(grid[0])

    def bfs(r, c):
        q = deque([(r, c)])
        grid[r][c] = 0  # Mark as visited by sinking the land

        while q:
            x, y = q.popleft()
            dirs = [0, 1, 0, -1, 0]
            for i in range(len(dirs)):
                nx, ny = x + dirs[i], y + dirs[i + 1]
                if nx >= 0 and nx < n and ny >= 0 and ny < m and grid[nx][ny] == 1:
                    grid[nx][ny] = 0  # Mark as visited
                    q.append((nx, ny))

    for i in range(n):
        for j in range(m):
            if i == 0 or i == n - 1 or j == 0 or j == m - 1:
                if grid[i][j] == 1:
                    bfs(i, j)

    return sum(sum(row) for row in grid)


######################################################################################################
##Problem 4.
#Number of Closed Islands -> O(m * n)
"""Mark all boundary connected land as water, count remaining land cells"""
"""Eg.  grid = [
    [1,1,1,1,1,1,1,0],
    [1,0,0,0,0,1,1,0],
    [1,0,1,0,1,1,1,0],
    [1,0,0,0,0,1,0,1],
    [1,1,1,1,1,1,1,0]
    ]
    0->land, 1-> water
    Ans = 2 """
from collections import deque

def closedIsland(grid):
    if not grid: return 0
    n = len(grid)
    m = len(grid[0])
    def bfs(r, c):
        q = deque([(r, c)])
        grid[r][c] = 1  #Mark as visited by filling with water
        while q:
            x, y = q.popleft()
            dirs = [0, 1, 0, -1, 0]
            for i in range(len(dirs)):
                nx, ny = x + dirs[i], y + dirs[i + 1]
                if nx >= 0 and nx < n and ny >= 0 and ny < m and grid[nx][ny] == 0:
                    grid[nx][ny] = 1  # Mark as visited
                    q.append((nx, ny))

    for i in range(n):
        for j in range(m):
            if (i == 0 or i == n - 1 or j == 0 or j == m - 1) and grid[i][j] == 0:
                bfs(i, j)

    closed_islands = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 0:
                bfs(i, j)
                closed_islands += 1
    return closed_islands


######################################################################################################
##Problem 5.
"""
Given a huge grid and a coordinate that belongs to an island, count the number of lakes inside that island only.
1 = Land
0 = Water

0 0 0 0 0 0 0 0 0
0 1 1 1 1 1 1 1 0
0 1 0 0 1 0 0 1 0
0 1 0 0 1 0 0 1 0
0 1 1 1 1 1 1 1 0
0 1 0 0 1 0 0 1 0
0 1 0 0 1 0 0 1 0
0 1 1 1 1 1 1 1 0
0 0 0 0 0 0 0 0 0

1111111
1000001
1011101
1010101
1011101
1000001
1111111

(1,1)

I = size of island
W = water regions touching island

Time:
O(I + W)

Space:
O(I + W)
"""

from collections import deque

def count_lakes_in_island(grid, start_r, start_c):
    rows = len(grid)
    cols = len(grid[0])

    #Step 1: BFS to find all land cells in the island
    island = set()

    q = deque([(start_r, start_c)])
    island.add((start_r, start_c))
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while q:
        r, c = q.popleft()
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in island:
                island.add((nr, nc))
                q.append((nr, nc))

    
    #Step 2: Count lakes (connected water components) within the island
    visited_water = set()
    lakes = 0

    for r, c in island:
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in visited_water: #find water nearby
                water_q = deque([(nr, nc)])
                visited_water.add((nr, nc))
                enclosed = True #assume it's a lake until we find otherwise

                while water_q:
                    wr, wc = water_q.popleft()

                    if wr == 0 or wr == rows - 1 or wc == 0 or wc == cols - 1: #if water touches boundary, it's not a lake
                        enclosed = False

                    for wdr, wdc in dirs:#check nearby to the water cell
                        wnr, wnc = wr + wdr, wc + wdc
                        if not (0 <= wnr < rows and 0 <= wnc < cols): 
                            continue 
                        if grid[wnr][wnc] == 0 and (wnr, wnc) not in visited_water:
                            visited_water.add((wnr, wnc))
                            water_q.append((wnr, wnc))
                        if grid[wnr][wnc] == 1 and (wnr, wnc) not in island: #if water touches land outside the island, it's not a lake
                            enclosed = False
                
                if enclosed:
                    lakes += 1

    return lakes
                    

######################################################################################################
#Problem 6:
#Minimum Height Trees
#Remove leaves layer by layer (Topological Sort).
from collections import defaultdict, deque

def findMinHeightTrees(n, edges):
    if n == 1:
        return [0]

    graph = defaultdict(list)
    degree = [0] * n
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
        degree[u] += 1
        degree[v] += 1

    q = deque()
    for i in range(n):
        if degree[i] == 1:
            q.append(i)

    remaining = n
    while remaining > 2:
        size = len(q)
        remaining -= size
        for _ in range(size):
            leaf = q.popleft()
            for nei in graph[leaf]:
                degree[nei] -= 1
                if degree[nei] == 1:
                    q.append(nei)

    return list(q)


######################################################################################################
#Problem 7:
#Accounts Merge
from collections import defaultdict

def accountsMerge(accounts):
    n = len(accounts)
    parent = [i for i in range(n)]
    rank = [1] * n

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    
    def union(x, y):
        px = find(x)
        py = find(y)
        if px == py: return
        if rank[px] < rank[py]:
            px, py = py, px
        parent[py] = px
        rank[px] += rank[py]

    emailsToIdx = {}
    for i in range(n):
        name = accounts[i][0]
        for email in accounts[i][1:]:
            if email in emailsToIdx:
                union(i, emailsToIdx[email])
            else:
                emailsToIdx[email] = i

    accountToEmails = defaultdict(list)
    for email, idx in emailsToIdx.items():
        accountToEmails[find(idx)].append(email)

    return [[accounts[userId][0]] + sorted(emails) for userId, emails in accountToEmails.items()]


######################################################################################################
#Problem 8:
#Cheapest Flight Within K Stops
#Eg. n = 4, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 1
#(Using BFS) ->most optimized 
from collections import deque, defaultdict

def findCheapestPrice(n, flights, src, dst, k):
    graph = defaultdict(list)

    for u, v, w in flights:
        graph[u].append((v, w))

    q = deque([(src, 0, 0)]) # (current_node, current_cost, stops))
    cost = [float("inf")] * n
    cost[src] = 0

    while q:
        node, cost, stops = q.popleft()
        if stops > k: continue 
        
        for nei, w in graph[node]:
            new_cost = w + cost 
            if new_cost < cost[nei]:
                cost[nei] = new_cost
                q.append((nei, new_cost, stops + 1))

    return cost[dest] if cost[dest] != float("inf") else -1

#2nd solution->
import heapq
def findCheapestPrice(n, flights, src, dst, k):
    graph = defaultdict(list)

    for u, v, w in flights:
        graph[u].append((v, w))

    pq = [(0, src, 0)] # (current_cost, current_node, stops)
    dist = {} # (node, stops) -> min_cost

    while pq:
        cost, node, stops = heapq.heappop(pq)

        if node == dst: return cost 
        if stops > k: continue

        for nei, w in graph[node]:
            new_cost = w + cost
            new_state = (nei, stops + 1)
            if new_state not in dist or new_cost < dist[new_state]:
                dist[new_state] = new_cost
                heapq.heappush(pq, (new_cost, nei, stops + 1))

    return -1   



######################################################################################################
#Problem 9:
#Word Ladder 0(26 * L * N)
#Eg.    beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"] => ans = 5 (hit -> hot -> dot -> dog -> cog)
#Shortest path by BFS
from collections import defaultdict, deque

def ladderLength(beginWord, endWord, wordList):
    words = set(wordList)
    if endWord not in words: return 0

    q = deque([(beginWord, 1)])

    while q:
        word, level = q.popleft()
        if word == endWord: return level

        chars[i] = list(word)
        for i in range(len(word)):
            original = word[i]
            for ch in 'abcdefghijklmnopqrstuvwxyz':
                if ch == original: continue
                chars[i] = ch
                new_word = "".join(chars)
                if new_word in words:
                    words.remove(new_word)
                    q.append((new_word, level + 1))
            chars[i] = original 

    return 0


######################################################################################################
#Problem 10:
#Word Ladder 2->
#Eg.    beginWord = "hit", endWord = "cog", 
#wordList = ["hot","dot","dog","lot","log","cog"] => ans = [["hit","hot","dot","dog","cog"],["hit","hot","lot","log","cog"]]
from collections import deque, defaultdict

class Solution:
    def __init__(self):
        self.ans = []
        self.level = {}  # Stores the level of each word
        self.graph = defaultdict(list)  # Directed Graph (DAG): child -> parents
        self.start_word = ""

    def _backtrack(self, word: str, path: list[str]):
        if word == self.start_word:
            self.ans.append(path[::-1])
            return
        # Backtrack to parent nodes
        for parent in self.graph[word]:
            path.append(parent)
            self._backtrack(parent, path)
            path.pop()


    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        st = set(wordList)
        if endWord not in st:
            return []

        q = deque([beginWord])
        self.level[beginWord] = 1
        self.start_word = beginWord
        word_len = len(beginWord)

        while q:
            word = q.popleft()
            if word == endWord:
                break
                
            original = word
            word_list_chars = list(word)

            for i in range(word_len):
                temp = word_list_chars[i]
                for ch in 'abcdefghijklmnopqrstuvwxyz':
                    if ch == temp:
                        continue
                    word_list_chars[i] = ch
                    next_word = "".join(word_list_chars)

                    if next_word in st:
                        # If word found for the first time
                        if next_word not in self.level:
                            self.level[next_word] = self.level[original] + 1
                            q.append(next_word)
                            self.graph[next_word].append(original)
                        # If word was found at the same shortest level from another parent
                        elif self.level[next_word] == self.level[original] + 1:
                            self.graph[next_word].append(original)
                            
                word_list_chars[i] = temp

        if endWord in self.level:
            self._backtrack(endWord, [endWord])

        return self.ans

######################################################################################################
#Problem 11:
#Evaluate Division => 
##Eg. equations = [["a","b"],["b","c"]], values = [2.0,3.0], 
##queries = [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]] => ans = [6.0,0.5,-1.0,1.0,-1.0]

#Approach 1-> BFS => Build weighted graph and do BFS => 0(n + q * (v + e))

from collections import defaultdict, deque

class Solution:
    def calcEquation(self, equations: list[list[str]], values: list[float], queries: list[list[str]]) -> list[float]:
        graph = defaultdict(list)
        for i in range(len(equations)):
            a, b = equations[i][0], equations[i][1]
            value = values[i]
            graph[a].append((b, value))
            graph[b].append((a, 1.0 / value))
            
        res = []
        
        for src, dest in queries:
            ans = -1.0

            if src in graph and dest in graph:
                q = deque([(src, 1.0)])
                vis = {src}
                
                while q:
                    node, val = q.popleft()
                    if node == dest:
                        ans = val
                        break
                        
                    for nbr, edge_weight in graph[node]:
                        if nbr not in vis:
                            vis.add(nbr)
                            q.append((nbr, val * edge_weight))
                            
            res.append(ans)
        return res


#Approach 2-> Union Find => Build Union-Find structure to store connected components and their ratios => 0(n + q)
class Solution:
    def calcEquation(self, equations: list[list[str]], values: list[float], queries: list[list[str]]) -> list[float]:
        parent = {}
        weight = {}  # weight[x] stores the value of (x / parent[x])

        def find(x: str) -> tuple[str, float]:
            """Finds the root of x and updates its weight relative to the root."""
            if x not in parent or parent[x] == x:
                parent[x] = x
                weight[x] = 1.0
                return x, 1.0
            
            # Path compression with recursive weight updates
            root, root_weight = find(parent[x])
            parent[x] = root
            weight[x] *= root_weight
            return parent[x], weight[x]

        def union(x: str, y: str, val: float):
            """Connects the components of x and y with a given value (x / y = val)."""
            root_x, weight_x = find(x)
            root_y, weight_y = find(y)
            
            if root_x != root_y:
                # Merge root of x under root of y
                parent[root_x] = root_y
                # New weight represents (root_x / root_y)
                weight[root_x] = (val * weight_y) / weight_x

        # Step 1: Populate the DSU structure using known equations
        for (a, b), val in zip(equations, values):
            union(a, b, val)

        res = []
        for a, b in queries:
            if a not in parent or b not in parent:
                res.append(-1.0)
                continue
                
            root_a, weight_a = find(a)
            root_b, weight_b = find(b)
            
            if root_a != root_b:
                res.append(-1.0)  # Variables belong to different components
            else:
                # (a / root) / (b / root) = a / b
                res.append(weight_a / weight_b)
                
        return res



######################################################################################################
#Problem 12:
#Maximize Conversion Rates
from collections import defaultdict, deque
class Solution:
    def bellman(self, best: dict, pairs: list[list[str]], rates: list[float]) -> None:
        for _ in range(len(pairs)):
            for i in range(len(pairs)):
                u, v = pairs[i][0], pairs[i][1]
                rate = rates[i]
                
                best[v] = max(best.get(v, 0.0), best.get(u, 0.0) * rate)
                if best.get(v, 0.0) > 0:
                    best[u] = max(best.get(u, 0.0), best.get(v, 0.0) / rate)

    def getMaxRate(self, initialCurrency: str, pairs: list[list[str]], rates: list[float]) -> dict:
        graph = defaultdict(list)
        for i in range(len(pairs)):
            u, v = pairs[i][0], pairs[i][1]
            rate = rates[i]
            graph[u].append((v, rate))
            graph[v].append((u, 1.0 / rate))

        queue = deque([(initialCurrency, 1.0)])
        max_rates = defaultdict(float)
        max_rates[initialCurrency] = 1.0

        while queue:
            node, rate = queue.popleft()
            if rate < max_rates[node]:
                continue
                
            for nbr, next_rate in graph[node]:
                next_value = next_rate * rate
                if next_value > max_rates[nbr]:
                    max_rates[nbr] = next_value
                    queue.append((nbr, next_value))
                    
        return max_rates

    def maxAmount(self, initialCurrency: str, pairs1: list[list[str]], rates1: list[float], pairs2: list[list[str]], rates2: list[float]) -> float:
        """max_rate2 = 1.0
        day1_rates = self.getMaxRate(initialCurrency, pairs1, rates1)
        for currency, convert_rate in day1_rates.items():
            day2_rates = self.getMaxRate(currency, pairs2, rates2)
            if initialCurrency in day2_rates:
                current_total_rate = 1.0 * convert_rate * day2_rates[initialCurrency]
                max_rate2 = max(max_rate2, current_total_rate)
                
        return max_rate2"""

        # Using the Bellman-Ford approach active in your C++ code
        best = {initialCurrency: 1.0}
        self.bellman(best, pairs1, rates1)
        self.bellman(best, pairs2, rates2)
        return best[initialCurrency]

######################################################################################################
#Problem 13:
#Alien Dictionary
from collections import defaultdict, deque
def alienOrder(words):
    graph = defaultdict(set)
    indegree = {c : 0 for word in words for c in word}

    for i in range(len(words)-1):
        w1 = words[i]
        w2 = words[i+1]
        minLen = min(len(w1), len(w2))
        if (len(w1) > len(w2) and w1[:minLen] == w2[:minLen]):
            return ""

        for j in range(minLen):
            if w1[j] != w2[j]:
                if w2[j] not in graph[w1[j]]:
                    graph[w1[j]].add(w2[j])
                    indegree[w2[j]] += 1
                break

    q = deque()
    for ch in indegree:
        if indegree[ch] == 0:
            q.append(ch)

    result = []
    while q:
        ch = q.popleft()
        result.append(ch)
        for nei in graph[ch]:
            indegree[nei] -= 1
            if indegree[nei] == 0:
                q.append(nei)

    return "".join(result) if len(result) == len(indegree) else ""

######################################################################################################
#Problem 14:
#Vertical Order Traversal of a Binary Tree
from collections import deque, defaultdict
class Solution:
    def verticalTraversal(self, root: TreeNode):
        if not root:
            return []
        
        node_map = defaultdict(lambda: defaultdict(list))
        queue = deque([(root, 0, 0)])
        while queue:
            node, col, row = queue.popleft()
            
            if node:
                node_map[col][row].append(node.val)
                
                if node.left:
                    queue.append((node.left, col - 1, row + 1))
                if node.right:
                    queue.append((node.right, col + 1, row + 1))
                    
        result = []
        for col in sorted(node_map.keys()):
            current_col_nodes = []
            for row in sorted(node_map[col].keys()):
                current_col_nodes.extend(sorted(node_map[col][row]))
            result.append(current_col_nodes)
            
        return result


#######################################################################################################
#Problem 15:
#Design Search Autocomplete System
"""Design Search Autocomplete System - LeetCode (Problem 642)
Goal: Design a search autocomplete system that returns the top 3 most frequent "hot" sentences matching a typed prefix.
Rules: Sentences are ranked by frequency (descending); ties are broken by ASCII/lexicographical order (ascending). 
Using the '#' character commits/saves the sentence with an incremented frequency."""

from typing import List, Optional

class TrieNode:
    def __init__(self):
        # 26 letters + 1 space character
        self.children = [None] * 27
        self.frequency = 0
        self.sentence = ''

    def insert(self, sentence: str, count: int) -> None:
        """Insert a sentence into the trie with its frequency count."""
        current_node = self
        for char in sentence:
            # Calculate index: 26 for space, 0-25 for 'a'-'z'
            index = 26 if char == ' ' else ord(char) - ord('a')
            # Create new node if path doesn't exist
            if current_node.children[index] is None:
                current_node.children[index] = TrieNode()
            current_node = current_node.children[index]
        # Update frequency and store the complete sentence at leaf node
        current_node.frequency += count
        current_node.sentence = sentence

    def search(self, prefix: str) -> Optional['TrieNode']:
        """Search for a prefix in the trie and return the ending node."""
        current_node = self
        for char in prefix:
            # Calculate index: 26 for space, 0-25 for 'a'-'z'
            index = 26 if char == ' ' else ord(char) - ord('a')
            # Prefix doesn't exist in trie
            if current_node.children[index] is None:
                return None
            current_node = current_node.children[index]
        return current_node


class AutocompleteSystem:
    def __init__(self, sentences: List[str], times: List[int]):
        # Initialize the trie root
        self.trie_root = TrieNode()
        # Insert all in the trie with their corresponding frequencies
        for sentence, frequency in zip(sentences, times):
            self.trie_root.insert(sentence, frequency)
        # store current input characters
        self.current_input = []

    def input(self, c: str) -> List[str]:
        """
        Process input character and return top 3 autocomplete suggestions.
        c: Input character (lowercase letter, space, or '#')
        Return list of top 3 sentences sorted by frequency (desc) and lexicographically
        """

        def dfs(node: Optional[TrieNode]) -> None:
            if node is None:
                return
            # leaf node with a valid sentence
            if node.frequency > 0:
                autocomplete_results.append((node.frequency, node.sentence))
            # search all children
            for child_node in node.children:
                dfs(child_node)

        if c == '#':#add current sentence to trie with frequency 1
            completed_sentence = ''.join(self.current_input)
            self.trie_root.insert(completed_sentence, 1)
            self.current_input = []
            return []

        self.current_input.append(c)
        # Search for current prefix in trie
        prefix_node = self.trie_root.search(''.join(self.current_input))

        if prefix_node is None:
            return []

        # Collect all sentences starting with current prefix
        autocomplete_results = []
        dfs(prefix_node)

        # Sort by frequency (descending) and then lexicographically return top 3 sentences
        autocomplete_results.sort(key=lambda x: (-x[0], x[1]))
        return [sentence for frequency, sentence in autocomplete_results[:3]]


# Your AutocompleteSystem object will be instantiated and called as such:
# obj = AutocompleteSystem(sentences, times)
# param_1 = obj.input(c)
