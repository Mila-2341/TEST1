def grade_from_mark(mark: int) -> tuple[str, float]:
    
    """Accepts an integer mark between 0 and 100 and returns a tuple:(grade_code, GPA_value)"""

    if not isinstance(mark, int):
        raise ValueError("Mark must be an integer.")
    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100.")

    if 80 <= mark <= 100:
        return "HD", 4.0
    elif 70 <= mark <= 79:
        return "D", 3.0
    elif 60 <= mark <= 69:
        return "C", 2.0
    elif 50 <= mark <= 59:
        return "P", 1.0
    elif 45 <= mark <= 49:
        return "CP", 0.5  # Conceded Pass
    else:  # 0-44
        return "N", 0.0  # Fail

def main():
    try:
        raw = input("Enter final mark (0-100): ").strip()
        mark = int(raw)
        grade_code, gpa_value = grade_from_mark(mark)
        print(f"Final mark: {mark} -> Grade: {grade_code}, GPA value: {gpa_value}")
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
