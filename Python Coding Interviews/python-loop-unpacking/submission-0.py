from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    score = 0
    for i in scores:
        name, score_s = i
        if score<score_s:
            score=score_s
            h_name = name
    return h_name


# do not modify below this line
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 100)]))
print(best_student([("Alice", 90), ("Bob", 100), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 90), ("Charlie", 80), ("David", 100)]))
