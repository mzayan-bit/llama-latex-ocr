import ollama
import sys
import os 

def image_to_latex(image_path):
    
    if not os.path.exists(image_path):
        print(f"error: the file '{image_path}' does not exist.")
        return
    
    print(f"Processing {image_path}...")

    try:
        response = ollama.chat(
            model='llama3.2-vision',
            messages=[{
                'role': 'user',
                'content': "Convert the equation in this image to valid LaTeX code. Output ONLY the LaTeX code. Do not add any introductory text, markdown formatting (like ```latex), or explanations.",
                'images': [image_path]
            }]
        )

        latex_code = response['message']['content'].strip()
        print("\n--- Generated LaTeX ---\n")
        print(latex_code)
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Check if user provided an image path argument
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_image>")
    else:
        image_to_latex(sys.argv[1])
