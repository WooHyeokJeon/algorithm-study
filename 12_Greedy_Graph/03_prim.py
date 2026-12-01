import heapq


# 1. 프림 알고리즘 (Minimum Spanning Tree)
def prim(vertices, edges, start):
    # 1-1. 인접 리스트 만들기 (무방향 그래프, edges: (가중치, 정점, 정점))
    adj = {v: [] for v in vertices}

    for w, u, v in edges:
        adj[u].append((w, v))
        adj[v].append((w, u))

    visited = set()
    mst = []
    total = 0

    # 1-2. 우선순위 큐에 (비용, 정점, 연결된 정점) 넣기, 시작 정점의 비용은 0
    pq = [(0, start, None)]

    # 1-3. MST에 아직 없는 정점 중 비용이 가장 작은 정점을 꺼내서 추가
    while pq and len(visited) < len(vertices):
        w, u, parent = heapq.heappop(pq)

        if u in visited:
            continue

        visited.add(u)
        total += w

        if parent is not None:
            mst.append((parent, u, w))

        # 1-4. 새로 추가된 정점의 인접 정점들을 큐에 넣기
        for cost, v in adj[u]:
            if v not in visited:
                heapq.heappush(pq, (cost, v, u))

    return total, mst


# 2. 테스트
if __name__ == "__main__":
    vertices = "ABCDEFGHI"

    edges = [
        (35, "A", "B"), (82, "E", "F"), (98, "E", "H"), (106, "G", "I"),
        (117, "C", "D"), (120, "F", "H"), (126, "B", "C"), (150, "B", "F"),
        (154, "F", "G"), (162, "C", "F"), (220, "C", "G"), (247, "A", "E")
    ]

    total, mst = prim(vertices, edges, "B")

    for u, v, w in mst:
        print(u, v, w)

    print(total)   # 868