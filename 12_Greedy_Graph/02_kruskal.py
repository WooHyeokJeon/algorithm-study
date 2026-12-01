import importlib

# 01_disjoint_set.py 를 불러오기 (숫자로 시작하는 파일 이름이라 importlib 사용)
ds_module = importlib.import_module("01_disjoint_set")
DisjointSet = ds_module.DisjointSet


# 1. 크루스칼 알고리즘 (Minimum Spanning Tree)
def kruskal(vertices, edges):
    # 1-1. 정점 이름을 번호로 바꾸고, 분리 집합 만들기
    idx = {v: i for i, v in enumerate(vertices)}
    ds = DisjointSet(len(vertices))

    # 1-2. 간선을 가중치가 작은 순서로 정렬 (edges: (가중치, 정점, 정점))
    edges = sorted(edges)

    mst = []
    total = 0

    # 1-3. 작은 간선부터 차례대로 추가, 사이클이 생기면 건너뛰기
    for w, u, v in edges:
        if ds.find(idx[u]) != ds.find(idx[v]):
            ds.union(idx[u], idx[v])
            mst.append((u, v, w))
            total += w

    return total, mst


# 2. 테스트
if __name__ == "__main__":
    vertices = "ABCDEFGHI"

    edges = [
        (35, "A", "B"), (82, "E", "F"), (98, "E", "H"), (106, "G", "I"),
        (117, "C", "D"), (120, "F", "H"), (126, "B", "C"), (150, "B", "F"),
        (154, "F", "G"), (162, "C", "F"), (220, "C", "G"), (247, "A", "E")
    ]

    total, mst = kruskal(vertices, edges)

    for u, v, w in mst:
        print(u, v, w)

    print(total)   # 868