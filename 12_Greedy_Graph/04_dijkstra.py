import heapq


# 1. 다익스트라 알고리즘 (최단 경로, 방향 그래프)
def dijkstra(vertices, edges, start):
    # 1-1. 인접 리스트 만들기 (edges: (가중치, 시작 정점, 도착 정점))
    adj = {v: [] for v in vertices}

    for w, u, v in edges:
        adj[u].append((w, v))

    # 1-2. 시작 정점까지의 거리는 0, 나머지는 무한대로 초기화
    d = {v: float("inf") for v in vertices}
    prev = {v: None for v in vertices}

    d[start] = 0

    visited = set()
    pq = [(0, start)]

    # 1-3. 아직 확정되지 않은 정점 중 거리가 가장 짧은 정점 꺼내기
    while pq:
        dist, u = heapq.heappop(pq)

        if u in visited:
            continue

        visited.add(u)

        # 1-4. 인접 정점들의 거리 갱신 (더 짧은 경로를 찾으면 바꾸기)
        for w, v in adj[u]:
            if v not in visited and d[u] + w < d[v]:
                d[v] = d[u] + w
                prev[v] = u
                heapq.heappush(pq, (d[v], v))

    return d, prev


# 2. 이전 정점을 거꾸로 따라가서 경로 만들기
def get_path(prev, end):
    path = []

    while end is not None:
        path.append(end)
        end = prev[end]

    return path[::-1]


# 3. 테스트
if __name__ == "__main__":
    vertices = "ABCDEFGHI"

    edges = [
        (35, "B", "A"), (126, "B", "C"), (150, "B", "F"),
        (247, "A", "E"), (117, "C", "D"), (162, "C", "F"), (220, "C", "G"),
        (82, "F", "E"), (154, "F", "G"), (120, "F", "H"),
        (98, "E", "H"), (106, "G", "I")
    ]

    d, prev = dijkstra(vertices, edges, "B")

    for v in vertices:
        print(v, d[v])

    # A 35, B 0, C 126, D 243, E 232, F 150, G 304, H 270, I 410

    print(get_path(prev, "I"))   # ['B', 'F', 'G', 'I']