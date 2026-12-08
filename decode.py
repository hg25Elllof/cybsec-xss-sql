ALPHABET = " ABCDEFGHIJKLMNOPQRSTUVWXYZÅÄÖ"

letter_values = {}

def main():
    
    decoded_message = ""
    key = input("Key: ").upper()

    if len(key) < 1:
        return print("The inputted key is too short.")

    message = input("Message: ").upper()

    for index in range(len(ALPHABET)):
        letter_values[ALPHABET[index]] = index
        
    print(letter_values)

    skipped_letters = 0

    for i in range(len(message)):
        if message[i] == " ": 
            skipped_letters += 1
            decoded_message += " "
            continue
        
        current_letter_value = letter_values[message[i]]
        print(f"{message[i]} : {current_letter_value}")
        print(i - skipped_letters)
        
        decoded_message += ALPHABET[((current_letter_value - letter_values[key[(i - skipped_letters) % len(key)]] ) % len(ALPHABET))]
    
    print(decoded_message)
    
if __name__ == "__main__":
    main()