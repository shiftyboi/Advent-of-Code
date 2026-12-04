import sys

with open(sys.argv[1]) as f:
    barcodes = [code.strip() for code in f]

def part1(barcodes):
    total = 0
    for barcode in barcodes:
        for length in range(1,len(barcode)+1):
            substrings = [barcode[j:j+length] for j in range(0, len(barcode), length)] # Check if each substring length is valid

            substrings[-1] += "?" * (length - len(substrings[-1])) # Pad final with ? to length of other strings

            valid = True

            for i in range(length):
                letter_set = {"?"} # Maximum length to be valid is 2, a character and a ?
                for j in range(len(substrings)):
                    letter_set.add(substrings[j][i])
                if len(letter_set) > 2:
                    valid = False
                    break

            if valid:
                total += length
                break

    return total

def part2(barcodes): # That's it?
    return part1([''.join(barcodes)]) # Lmao that actually is it

print(part1(barcodes))
print(part2(barcodes))
