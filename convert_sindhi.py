import json
import re

# Read the sindhi.txt file
with open('Question bank/sindhi.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Split by question pattern
questions = re.split(r'Q\d+\.', content)
questions = [q.strip() for q in questions if q.strip()]

json_questions = []

for q_text in questions:
    lines = q_text.split('\n')
    lines = [l.strip() for l in lines if l.strip()]

    if len(lines) < 5:
        continue

    # First line is question
    question = lines[0]

    # Find options and correct answer
    options = []
    correct_answer = -1

    for i, line in enumerate(lines[1:], 1):
        # Check if it's an option (A), B), C), D))
        if re.match(r'^[A-D]\)', line):
            # Remove A), B), etc and ✅
            option_text = re.sub(r'^[A-D]\)\s*', '', line)
            option_text = option_text.replace('✅', '').strip()
            options.append(option_text)

            # Check if this is the correct answer
            if '✅' in line:
                correct_answer = len(options) - 1

    # Only add if we have all 4 options and a correct answer
    if len(options) == 4 and correct_answer != -1:
        json_questions.append({
            "question": question,
            "options": options,
            "correctAnswer": correct_answer
        })

# Save to JSON
with open('app/data/sindhi.json', 'w', encoding='utf-8') as f:
    json.dump(json_questions, f, ensure_ascii=False, indent=2)

print(f"Converted {len(json_questions)} Sindhi questions to JSON!")
