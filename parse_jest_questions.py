import json
import re
import os

def parse_jest_questions(file_path, subject_name):
    """
    Parse JEST question bank text files and convert to JSON format
    Supports two formats:
    1. Options with ✅ checkmark
    2. Options with "Answer: a)" line
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    questions = []
    # Split by question numbers (e.g., "1.", "2.", etc.)
    question_blocks = re.split(r'\n(?=\d+\.)', content.strip())

    for block in question_blocks:
        if not block.strip():
            continue

        lines = block.strip().split('\n')
        if len(lines) < 5:  # Need at least question + 4 options
            continue

        # Extract question text (first line, remove number)
        question_line = lines[0]
        question_match = re.match(r'^\d+\.\s*(.+)$', question_line)
        if not question_match:
            continue
        question_text = question_match.group(1).strip()

        # Extract options and find correct answer
        options = []
        correct_answer = -1
        answer_letter = None
        option_letters = []

        for i, line in enumerate(lines[1:]):
            line = line.strip()

            if not line:  # Skip empty lines
                continue

            # Check for "Answer: a)" format
            answer_match = re.match(r'^Answer:\s*([a-d])\)', line, re.IGNORECASE)
            if answer_match:
                answer_letter = answer_match.group(1).lower()
                continue

            # Match option pattern: a), b), c), d) with optional checkmark
            option_match = re.match(r'^([a-d])\)\s*(.+?)(\s*✅)?$', line)
            if option_match:
                option_letter = option_match.group(1).lower()
                option_text = option_match.group(2).strip()
                has_checkmark = option_match.group(3) is not None

                options.append(option_text)
                option_letters.append(option_letter)
                current_index = len(options) - 1

                # Mark correct answer if checkmark found
                if has_checkmark:
                    correct_answer = current_index

        # After processing all lines, match answer letter with option
        if answer_letter and answer_letter in option_letters:
            correct_answer = option_letters.index(answer_letter)

        # Only add question if we have all 4 options and a correct answer
        if len(options) == 4 and correct_answer != -1:
            questions.append({
                'question': question_text,
                'options': options,
                'correctAnswer': correct_answer,
                'subject': subject_name
            })

    return questions

# JEST subject files mapping - Using separate names to avoid conflict with MDCAT
jest_subjects = {
    'jestEnglish': 'Question bank/Question bank JEST/English.txt',
    'jestUrdu': 'Question bank/Question bank JEST/urdu.txt',
    'jestMathematics': 'Question bank/Question bank JEST/mathematic.txt',
    'jestGeneralScience': 'Question bank/Question bank JEST/general science .txt',
    'jestSocialStudies': 'Question bank/Question bank JEST/pakistan studies.txt',
    'jestIslamiat': 'Question bank/Question bank JEST/islamic studies.txt',
    'jestGeneralKnowledge': 'Question bank/Question bank JEST/general knowledge.txt',
    'jestCurrentAffairs': 'Question bank/Question bank JEST/current affairs.txt',
    'jestComputer': 'Question bank/Question bank JEST/computer.txt'
}

def main():
    print("Parsing JEST Question Bank files...")

    for subject_key, file_path in jest_subjects.items():
        if not os.path.exists(file_path):
            print(f"Warning: File not found - {file_path}")
            continue

        print(f"\nParsing {subject_key}...")
        questions = parse_jest_questions(file_path, subject_key)

        # Save to JSON in app/data/ directory
        output_dir = 'app/data'
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, f'{subject_key}.json')

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(questions, f, ensure_ascii=False, indent=2)

        print(f"[OK] Saved {len(questions)} questions to {output_file}")

    print("\n[SUCCESS] All JEST subjects parsed successfully!")

if __name__ == '__main__':
    main()
