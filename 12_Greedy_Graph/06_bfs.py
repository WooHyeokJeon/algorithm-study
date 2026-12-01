from collections import deque


# 1. 너비 우선 탐색 (BFS, 큐 사용)
def bfs(graph, start):
    visited = {v: False for v in graph}
    queue = deque()

    # 1-1. 시작 정점을 방문 표시하고 큐에 넣기
    visited[start] = True
    queue.append(start)

    # 1-2. 큐가 빌 때까지 하나씩 꺼내서 출력하고, 아직 방문하지 않은 인접 정점을 큐에 넣기
    while queue:
        v = queue.popleft()
        print(v, end=" ")

        for w in graph[v]:
            if not visited[w]:
                visited[w] = True
                queue.append(w)

    print()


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

    bfs(graph, 1)   # 1 2 3 4 5 6 7