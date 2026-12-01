# 1. 분리 집합 (Disjoint Set, Union-Find)
class DisjointSet:
    def __init__(self, size):
        # 1-1. 처음에는 각 원소가 자기 자신을 대표(root)로 가짐
        self.parent = [i for i in range(size)]

    # 1-2. x가 속한 집합의 대표(root) 찾기
    def find(self, x):
        while x != self.parent[x]:
            x = self.parent[x]

        return x

    # 1-3. x가 속한 집합과 y가 속한 집합 합치기
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x != root_y:
            self.parent[root_y] = root_x


# 2. 테스트
if __name__ == "__main__":
    ds = DisjointSet(10)

    ds.union(1, 2)
    ds.union(2, 3)
    ds.union(3, 4)
    ds.union(5, 6)
    ds.union(6, 7)

    print(ds.find(2))   # 1
    print(ds.find(4))   # 1
    print(ds.find(7))   # 5
    print(ds.find(1) == ds.find(6))   # False