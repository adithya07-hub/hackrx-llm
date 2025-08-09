# This is just a placeholder file.
# In real use, you’d preprocess and embed your documents here.

def load_data():
    # Example: loading FAQs from a text file
    with open("data.txt", "r") as f:
        return f.read()

if __name__ == "__main__":
    print("Data loaded:", load_data())
