"""Day 12: Unfathomable Workshop."""

import heapq
from collections import deque

from common.aoc import AoCDay

EXPANSIONS = 8
# ports: 0=N, 1=S, 2=W, 3=E  (each the single centre opening of a side)
INF = float("inf")


class Day(AoCDay):
    def __init__(self, test=0):
        super().__init__(__name__, test)

    def _preprocess_input(self):
        # blocks come in triples: header, recursive name-grid, mundane #/. grid.
        # (rooms are separated by a blank line, so later headers carry a leading
        # empty line -- pick the actual "Room ..." line out of the block.)
        blocks = self._input_data
        self.rooms = {}
        for i in range(0, len(blocks), 3):
            header = next(line for line in blocks[i] if line.startswith("Room"))
            name = header.split('"')[1]
            self.rooms[name] = (blocks[i + 1], blocks[i + 2])
        self.size = len(self.rooms["T"][0])
        self.mid = self.size // 2

    def _base_matrix(self, mundane):
        """4x4 port distances inside one mundane room (BFS between openings)."""
        n = len(mundane)
        mid = self.mid
        ports = {0: (0, mid), 1: (n - 1, mid), 2: (mid, 0), 3: (mid, n - 1)}

        def bfs(src):
            dist = {src: 0}
            q = deque([src])
            while q:
                r, c = q.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if (
                        0 <= nr < n
                        and 0 <= nc < n
                        and mundane[nr][nc] == "."
                        and (nr, nc) not in dist
                    ):
                        dist[(nr, nc)] = dist[(r, c)] + 1
                        q.append((nr, nc))
            return dist

        mat = [[INF] * 4 for _ in range(4)]
        for a in range(4):
            dist = bfs(ports[a])
            for b in range(4):
                if ports[b] in dist:
                    mat[a][b] = dist[ports[b]]
        return mat

    def _lift(self, recursive, mats):
        """Combine a room's recursive grid of sub-blocks into its 4x4 matrix.

        Sub-blocks are 4-port nodes joined at their centre openings; the whole
        block's ports are the centre openings of its outer rows/columns.
        """
        g, mid = self.size, self.mid

        def nid(r, c, p):
            return (r * g + c) * 4 + p

        n = g * g * 4
        adj: list = [[] for _ in range(n)]

        def add(u, v, w):
            if w < INF:
                adj[u].append((v, w))
                adj[v].append((u, w))

        for r in range(g):
            for c in range(g):
                mat = mats[recursive[r][c]]
                for a in range(4):
                    for b in range(a + 1, 4):
                        add(nid(r, c, a), nid(r, c, b), mat[a][b])
                if c + 1 < g:  # east-west seam
                    add(nid(r, c, 3), nid(r, c + 1, 2), 1)
                if r + 1 < g:  # south-north seam
                    add(nid(r, c, 1), nid(r + 1, c, 0), 1)

        outer = {
            0: nid(0, mid, 0),
            1: nid(g - 1, mid, 1),
            2: nid(mid, 0, 2),
            3: nid(mid, g - 1, 3),
        }

        def dijkstra(src):
            dist = [INF] * n
            dist[src] = 0
            pq = [(0, src)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                for v, w in adj[u]:
                    if d + w < dist[v]:
                        dist[v] = d + w
                        heapq.heappush(pq, (d + w, v))
            return dist

        result = [[INF] * 4 for _ in range(4)]
        for a in range(4):
            dist = dijkstra(outer[a])
            for b in range(4):
                result[a][b] = dist[outer[b]]
        return result

    def _crossing(self, expansions):
        mats = {name: self._base_matrix(mg) for name, (rg, mg) in self.rooms.items()}
        for _ in range(expansions + 1):
            mats = {name: self._lift(rg, mats) for name, (rg, mg) in self.rooms.items()}
        return int(mats["T"][2][3])  # west -> east of the top-level room

    def _calculate_1(self):
        return self._crossing(EXPANSIONS)

    def _calculate_2(self):
        return 0
