import os

INPUT_FOLDER = "input_data"
OUTPUT_FOLDER = "output"

def read_file(filepath):
    with open(filepath, "r") as file:
        return file.read()

def analyze_text(text):
    words = text.split()
    lines = text.split("\n")
    return {
        "lines": len(lines),
        "words": len(words),
        "characters": len(text)
    }

def write_summary(filename, analysis):
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    output_path = os.path.join(OUTPUT_FOLDER, f"summary_{filename}")
    with open(output_path, "w") as file:
        for key, value in analysis.items():
            file.write(f"{key.capitalize()}: {value}\n")

def process_files():
    for filename in os.listdir(INPUT_FOLDER):
        filepath = os.path.join(INPUT_FOLDER, filename)
        if os.path.isfile(filepath):
            text = read_file(filepath)
            analysis = analyze_text(text)
            write_summary(filename, analysis)
            print(f"Processed {filename}")

if __name__ == "__main__":
    process_files()
