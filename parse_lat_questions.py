import json
import re
import os

def parse_lat_questions(file_path):
    """Parse LAT questions from text file"""
    questions = []

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split content into blocks (question + answer)
    lines = content.split('\n')

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # Skip empty lines, headers, and Part markers
        if not line or line.startswith('LAT') or line.startswith('Part') or line.startswith('Synonym') or line.startswith('Antonym') or line.startswith('Spelling') or line.startswith('Grammar') or line.startswith('Article') or line.startswith('Sentence') or line.startswith('Mixed') or line.startswith('Idiom') or line.startswith('One Word') or line.startswith('Active') or line.startswith('Direct') or line.startswith('Error') or line.startswith('Fill in') or line.startswith('Comprehension') or line.startswith('Tenses'):
            i += 1
            continue

        # Check if this line contains a question (doesn't start with A), B), C), D) or Answer:)
        if not line.startswith('A)') and not line.startswith('B)') and not line.startswith('C)') and not line.startswith('D)') and not line.startswith('Answer:') and not line.startswith('Error'):
            question_text = line
            options = []
            correct_answer = None

            # Read next lines for options
            i += 1
            if i < len(lines):
                options_line = lines[i].strip()

                # Parse options line (format: A) option1 B) option2 C) option3 D) option4)
                if 'A)' in options_line and 'B)' in options_line:
                    # Split by option markers
                    parts = re.split(r'([A-D]\))', options_line)
                    current_option = None

                    for part in parts:
                        part = part.strip()
                        if part in ['A)', 'B)', 'C)', 'D)']:
                            current_option = part
                        elif part and current_option:
                            options.append(part)
                            current_option = None

                # Read answer line
                i += 1
                if i < len(lines):
                    answer_line = lines[i].strip()
                    if answer_line.startswith('Answer:'):
                        # Extract answer (format: "Answer: B) Courageous" or "Answer: B")
                        answer_match = re.search(r'Answer:\s*([A-D])\)', answer_line)
                        if answer_match:
                            answer_letter = answer_match.group(1)
                            correct_answer = ord(answer_letter) - ord('A')  # Convert A->0, B->1, etc.

            # Only add if we have all required fields
            if question_text and len(options) == 4 and correct_answer is not None:
                questions.append({
                    "question": question_text,
                    "options": options,
                    "correctAnswer": correct_answer
                })

        i += 1

    return questions

# Parse all LAT files
lat_folder = r"Question bank\question bank LAT"
data_folder = r"app\data"

# Map LAT files to JSON files
file_mapping = {
    "English.txt": "english.json",
    "general knowledge.txt": "generalKnowledge.json",
    "Pakistan Studies.txt": "pakistanStudies.json",
    "Islamic Studies.txt": "islamiat.json",
    "General Mathematic.txt": "basicMath.json"
}

for txt_file, json_file in file_mapping.items():
    txt_path = os.path.join(lat_folder, txt_file)
    json_path = os.path.join(data_folder, json_file)

    if os.path.exists(txt_path):
        print(f"Parsing {txt_file}...")
        questions = parse_lat_questions(txt_path)

        # Load existing questions (for English - append, for others - replace)
        existing_questions = []
        if json_file == "english.json" and os.path.exists(json_path):
            try:
                with open(json_path, 'r', encoding='utf-8') as f:
                    existing_questions = json.load(f)
            except:
                existing_questions = []

        # Combine and save
        all_questions = existing_questions + questions

        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(all_questions, f, indent=2, ensure_ascii=False)

        print(f"[OK] Saved {len(questions)} questions to {json_file} (Total: {len(all_questions)})")
    else:
        print(f"[ERROR] File not found: {txt_file}")

print("\n[SUCCESS] LAT question parsing complete!")
