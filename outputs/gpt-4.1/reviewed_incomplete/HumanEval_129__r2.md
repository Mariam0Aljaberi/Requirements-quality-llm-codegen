```python
def minPath(grid, k):
    # ASSUMPTION: grid is a list of lists of integers, square, N x N, N >= 2
    # ASSUMPTION: grid contains all integers from 1 to N*N exactly once
    # ASSUMPTION: k is a positive integer, 1 <= k <= N*N (though k > N*N is allowed since revisiting is allowed)
    # ASSUMPTION: The answer is guaranteed to be unique

    from collections import deque

    N = len(grid)
    dirs = [(-1,0),(1,0),(0,-1),(0,1)]  # up, down, left, right

    # For lex smallest path, we want to start at the cell with the smallest value
    min_val = float('inf')
    min_cells = []
    for i in range(N):
        for j in range(N):
            if grid[i][j] < min_val:
                min_val = grid[i][j]
                min_cells = [(i,j)]
            elif grid[i][j] == min_val:
                min_cells.append((i,j))

    # Since the answer is unique, we can just pick the first min cell
    start_i, start_j = min_cells[0]

    # BFS with priority queue (lex order) to find lex smallest path of length k
    import heapq

    # Each state: (path_so_far as tuple, i, j)
    # We use tuple for path_so_far for heapq ordering
    heap = []
    heapq.heappush(heap, ((grid[start_i][start_j],), start_i, start_j))

    visited = dict()  # (i,j,steps): path_so_far, to avoid revisiting worse paths

    while heap:
        path, i, j = heapq.heappop(heap)
        if len(path) == k:
            return list(path)
        for di, dj in dirs:
            ni, nj = i+di, j+dj
            if 0 <= ni < N and 0 <= nj < N:
                new_path = path + (grid[ni][nj],)
                key = (ni, nj, len(new_path))
                # Only proceed if this path is better than any previously found to (ni,nj) at this length
                if key not in visited or new_path < visited[key]:
                    visited[key] = new_path
                    heapq.heappush(heap, (new_path, ni, nj))
```