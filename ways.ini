import sys

# 재귀 한도 늘리기 (DFS 사용 시 필수)
sys.setrecursionlimit(10**6)
input = sys.stdin.readline

def solve():
    n, m = map(int, input().split())
    adj = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = map(int, input().split())
        adj[u].append(v)

    # 1. SCC (Tarjan's Algorithm)
    visited_step = [-1] * (n + 1)
    on_stack = [False] * (n + 1)
    stack = []
    scc_id = [-1] * (n + 1)
    scc_count = 0
    step = 0

    scc_members_count = [] # 각 SCC가 포함하는 원래 지점 수

    def find_scc(curr):
        nonlocal step, scc_count
        visited_step[curr] = low_link = step
        step += 1
        stack.append(curr)
        on_stack[curr] = True

        for neighbor in adj[curr]:
            if visited_step[neighbor] == -1:
                low_link = min(low_link, find_scc(neighbor))
            elif on_stack[neighbor]:
                low_link = min(low_link, visited_step[neighbor])

        if low_link == visited_step[curr]:
            members = 0
            while True:
                node = stack.pop()
                on_stack[node] = False
                scc_id[node] = scc_count
                members += 1
                if node == curr: break
            scc_members_count.append(members)
            scc_count += 1
        
        return low_link

    for i in range(1, n + 1):
        if visited_step[i] == -1:
            find_scc(i)

    # 2. SCC 기반 DAG 생성
    scc_adj = [set() for _ in range(scc_count)]
    in_degree = [0] * scc_count
    for u in range(1, n + 1):
        for v in adj[u]:
            if scc_id[u] != scc_id[v]:
                if scc_id[v] not in scc_adj[scc_id[u]]:
                    scc_adj[scc_id[u]].add(scc_id[v])
                    in_degree[scc_id[v]] += 1

    # 3. DP + 위상 정렬 (1번 지점이 속한 SCC부터 시작)
    # dp[i]는 i번째 SCC에 도달했을 때 모을 수 있는 최대 스탬프 수
    dp = [-1] * scc_count
    start_scc = scc_id[1]
    dp[start_scc] = scc_members_count[start_scc]

    # 위상 정렬을 위한 큐
    from collections import deque
    queue = deque()
    for i in range(scc_count):
        if in_degree[i] == 0:
            queue.append(i)

    while queue:
        curr = queue.popleft()
        
        for next_scc in scc_adj[curr]:
            # 이전 SCC가 도달 가능한 상태였다면 업데이트
            if dp[curr] != -1:
                dp[next_scc] = max(dp[next_scc], dp[curr] + scc_members_count[next_scc])
            
            in_degree[next_scc] -= 1
            if in_degree[next_scc] == 0:
                queue.append(next_scc)

    # 4. 결과 출력
    # 어떤 경로로든 n개를 모을 수 있는지 확인
    if max(dp) == n:
        print("YES")
    else:
        print("NO")

# 실행
solve()