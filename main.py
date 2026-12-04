"""The Best One-Line Error Message Ever Written — writes the line to /output/entry.txt."""
import os

LINE = "Error 418: The server refused to brew coffee. After reading your code, it understands why the teapot gave up."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
