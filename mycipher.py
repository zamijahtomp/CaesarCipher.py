import sys

def main():
    # Requirement: Accept shift amount from sys.argv
    if len(sys.argv) < 2:
        return
    shift = int(sys.argv[1])

    # Read from Stdin
    processed_text = ""
    for line in sys.stdin:
        # Requirement: Convert to Uppercase
        upper_line = line.upper()
        
        for char in upper_line:
            # Requirement: Handle only 'A' thru 'Z'
            if 'A' <= char <= 'Z':
                # Shift logic: A=65 in ASCII
                shifted_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                processed_text += shifted_char

    # Requirement: Print in blocks of 5, 10 blocks per line
    count = 0
    for i in range(len(processed_text)):
        print(processed_text[i], end="")
        count += 1
        
        # Every 5 letters, add a space
        if count % 5 == 0 and i != len(processed_text) - 1:
            # Every 10 blocks (50 letters), add a newline
            if count % 50 == 0:
                print()
            else:
                print(" ", end="")
    print() # Final newline

if __name__ == "__main__":
    main()
