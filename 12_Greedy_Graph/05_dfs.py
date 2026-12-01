# 1. 깊이 우선 탐색 (DFS, 재귀 함수)
def dfs(graph, v, visited):
    # 1-1. 현재 정점을 방문 표시하고 출력
    visited[v] = True
    print(v, end=" ")

    # 1-2. 인접 정점 중 아직 방문하지 않은 정점으로 재귀 호출
    for w in graph[v]:
        if not visited[w]:
            dfs(graph, w, visited)


# 2. 테스트
if __name__ == "__main__":
    graph = {
        1: [2, 3],
        2: [4, 5],
        3: [4, 6],
        4: [5, 7],
        5: [7],
        6: [7],
        7: []
    }

    visited = {v: False for v in graph}

    dfs(graph, 1, visited)   # 1 2 4 5 7 3 6
    print()