def input_3x3_matrix(name):
    print(f"\n--- {name} 필터 입력 (0 또는 1 입력) ---")
    matrix = []
    for i in range(3):
        while True:
            row_input = input(f"{i+1}행 데이터를 공백으로 구분하여 입력 (예: 0 1 0): ").split()
            if len(row_input) == 3:
                # 숫자로 변환하여 리스트에 추가
                matrix.append([int(x) for x in row_input])
                break
            print("[오류] 반드시 3개의 숫자를 입력해야 합니다.")
    return matrix

def calculate_mac(pattern, filter_data):
    """
    두 행렬의 MAC(Multiply-Accumulate) 연산을 수행합니다.
    """
    size = len(pattern) # 행렬의 크기 (3, 5, 13 등)
    total_score = 0
    
    # 행(i)과 열(j)을 돌며 각 위치의 값을 곱하고 누적합니다.
    for i in range(size):
        for j in range(size):
            # 같은 위치의 값을 곱함
            product = pattern[i][j] * filter_data[i][j]
            # 결과값에 누적해서 더함
            total_score += product
            
    return total_score

def main():
    print("=== Mini NPU Simulator ===")
    # 1. 필터 A, B 입력받기
    filter_a = input_3x3_matrix("A")
    filter_b = input_3x3_matrix("B")
    
    input_pattern = input_3x3_matrix("Input Pattern")

    score_a = calculate_mac(input_pattern, filter_a)
    score_b = calculate_mac(input_pattern, filter_b)

    print(f"\n[결과 분석]")
    print(f"- 필터 A와의 유사도 점수: {score_a}")
    print(f"- 필터 B와의 유사도 점수: {score_b}")

    if score_a > score_b:
        print("=> 최종 판정: 필터 A와 더 유사합니다. (PASS)")
    elif score_b > score_a:
        print("=> 최종 판정: 필터 B와 더 유사합니다. (PASS)")
    else:
        print("=> 최종 판정: 판정 불가 (점수가 동일합니다)")

if __name__ == "__main__":
    main()