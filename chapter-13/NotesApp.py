# Mini project - save and load notes safely
import os.path

def save_note(text, filename="notes.txt"):
    outfile = open(filename, "a")
    outfile.write(text + "\n")
    outfile.close()

def load_notes(filename="notes.txt"):
    try:
        infile = open(filename, "r")
        notes = [line.strip() for line in infile]
        infile.close()
        return notes
    except IOError:
        return []

if __name__ == "__main__":
    save_note("Review chapter 13")
    save_note("Practice pickle")
    notes = load_notes()
    for i, note in enumerate(notes, 1):
        print(i, note)
    print("missing file ->", load_notes("nope.txt"))
