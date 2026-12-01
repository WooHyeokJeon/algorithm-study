# Algorithm Study Portfolio

알고리즘 수업 포트폴리오 - 전우혁

---

## 01. Python Review

Python 기본 문법과 객체지향 개념 복습

- `class_variable.py`: 클래스 변수와 인스턴스 변수
- `dict_iteration.py`: 딕셔너리 순회
- `mod1.py`, `module_test.py`: 모듈 작성과 불러오기
- `mutable_vs_immutable.py`: 가변 객체와 불변 객체
- `operator_overloading.py`: 연산자 오버로딩
- `point_class.py`: Point 클래스 구현
- `set_methods..py`: 집합(set) 메서드
- `shallow_vs_deep_copy.py`: 얕은 복사와 깊은 복사
- `sort_and_sorted.py`: `sort()`와 `sorted()` 비교
- `special_method_call.py`: 특수 메서드 호출
- `string_methods.py`: 문자열 메서드
- `string_type_methods.py`: 문자열 타입 판별 메서드

---

## 02. Data Structure

자료구조의 개념과 구현

- `01_list_copy.py`: 리스트 복사
- `02_doubly_linked_list.py`: 이중 연결 리스트
- `03_doubly_linked_list_headless.py`: 헤드 노드가 없는 이중 연결 리스트
- `04_bracket_check.py`: 괄호 짝 검사 (스택)
- `05_postfix_eval.py`: 후위 표기법 계산
- `06_infix_to_postfix.py`: 중위 표기법을 후위 표기법으로 변환
- `07_circular_queue.py`: 원형 큐
- `08_tree_to_array.py`: 트리를 배열로 표현
- `09_heap.py`: 힙 구현
- `10_priority_queue_heap.py`: 힙을 이용한 우선순위 큐
- `11_heapq_usage.py`: `heapq` 모듈 사용법

---

## 03. Algorithm Analysis

알고리즘 성능 분석과 시간 복잡도

- `01_algorithm_time.py`: 실행 시간 측정
- `02_sum_triangle.py`: 삼각형 합 계산
- `03_recurrence_sum.py`: 점화식 합 계산
- `04_recursive_selection_sort.py`: 재귀 선택 정렬
- `05_quick_sort_count.py`: 퀵 정렬 비교 횟수 측정
- `06_sort_compare.py`: 정렬 알고리즘 성능 비교

---

## 04. Sorting

정렬 알고리즘 구현과 비교

- `01_selection_sort.py`: 선택 정렬
- `02_bubble_sort.py`: 버블 정렬
- `03_insertion_sort.py`: 삽입 정렬
- `04_merge_sort.py`: 병합 정렬
- `05_quick_sort.py`: 퀵 정렬
- `06_heap_sort.py`: 힙 정렬
- `07_quick_select.py`: 퀵 셀렉트 (k번째 값 찾기)

---

## 05. Search

탐색 트리의 구현

- `01_binary_search_tree.py`: 이진 탐색 트리 탐색과 삽입
- `02_rotate.py`: 회전 연산
- `03_red_black_tree_insert.py`: 레드-블랙 트리 삽입
- `04_binary_search_tree_delete.py`: 이진 탐색 트리 삭제

---

## 06. B-Tree

B-Tree 삽입과 삭제 (차수 K=5)

- `01_b_tree_insert.py`: B-Tree 삽입
- `02_b_tree_delete.py`: B-Tree 삭제

---

## 07. Hash

해시 함수와 충돌 해결

- `01_open_addressing_linear_probing.py`: 개방 주소법 (선형 탐사)
- `02_chaining.py`: 체이닝
- `03_hash_function.py`: 해시 함수 (나눗셈, 곱셈, 접기)

---

## 08. String Matching

문자열 탐색 알고리즘

- `01_brute_force.py`: 브루트 포스
- `02_kmp_table.py`: KMP 실패 함수
- `03_kmp_search.py`: KMP 탐색
- `04_bad_character_table.py`: Bad Character 테이블
- `05_good_suffix_table.py`: Good Suffix 테이블
- `06_boyer_moore_search.py`: Boyer-Moore 탐색

---

## 09. Divide and Conquer

분할 정복을 이용한 알고리즘

- `01_power.py`: 거듭제곱
- `02_fibonacci_recursive.py`: 재귀 피보나치
- `03_thue_morse.py`: Thue-Morse 수열
- `04_matrix_fibonacci.py`: 행렬 거듭제곱을 이용한 피보나치

---

## 10. Dynamic Programming

부분 문제를 저장해서 재사용하는 알고리즘

- `01_fibonacci_tabulation.py`: 피보나치 (Tabulation)
- `02_fibonacci_memoization.py`: 피보나치 (Memoization)
- `03_matrix_path.py`: 격자 최소 경로
- `04_lcs_length.py`: LCS 길이
- `05_matrix_chain.py`: 행렬 연쇄 곱셈
- `06_lcs_string.py`: LCS 문자열 복원
- `07_prefix_sum_2d.py`: 2차원 누적합

---

## 11. Greedy

탐욕 알고리즘

- `01_coin_change_greedy.py`: 거스름돈 최소 개수 (그리디)
- `02_fractional_knapsack.py`: 분할 가능 배낭 문제
- `03_huffman_tree.py`: 허프만 트리
- `04_knapsack_dp.py`: 0/1 배낭 문제 (DP)

---

## 12. Greedy Graph

그래프 탐색과 최소 신장 트리, 최단 경로

- `01_disjoint_set.py`: 분리 집합 (Union-Find)
- `02_kruskal.py`: 크루스칼 알고리즘
- `03_prim.py`: 프림 알고리즘
- `04_dijkstra.py`: 다익스트라 알고리즘
- `05_dfs.py`: 깊이 우선 탐색 (DFS)
- `06_bfs.py`: 너비 우선 탐색 (BFS)
