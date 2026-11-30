# 1. 0/1 배낭 문제 (Dynamic Programming)
def knapsack(weights, benefits, W):
    n = len(weights)

    # 1-1. B[i][w]: 총 무게 w에서 i번째 물건까지 고려했을 때 최대 이익
    B = [[0] * (W+1) for _ in range(n+1)]

    for i in range(1, n+1):
        for w in range(1, W+1):
            # 1-2. i번째 물건이 들어갈 수 있으면 넣는 경우와 안 넣는 경우 중 큰 값
            if weights[i-1] <= w:
                B[i][w] = max(B[i-1][w], benefits[i-1] + B[i-1][w-weights[i-1]])
            else:
                B[i][w] = B[i-1][w]

    # 2. 실제로 담긴 물건 찾기 (오른쪽 아래에서 거슬러 올라가기)
    items = []
    k = W

    for i in range(n, 0, -1):
        if B[i][k] != B[i-1][k]:
            items.append(i)
            k -= weights[i-1]

    items.reverse()

    return B[n][W], items


# 3. 테스트
if __name__ == "__main__":
    weights = [2, 3, 4, 5]
    benefits = [3, 4, 5, 6]

    print(knapsack(weights, benefits, 5))   # (7, [1, 2])