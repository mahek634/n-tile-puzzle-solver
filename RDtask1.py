####################################################
#
# TASK 1: Cipher Machine
# Please fill in your 8-digit Student Registration Number below
SRN='24108199'
####################################################

####################################################
def obscure (message,alphabet,initial_offset,decrement=None) :
    
    if decrement is None:
        decrement = 0

    cipher_text = ""
    alphabet_length = len(alphabet)

    for i in range(len(message)):
        pc = message[i]
        position = alphabet.index(pc)
        offset = initial_offset - (i * decrement)
        new_position = (position + offset) % alphabet_length
        cipher_text = cipher_text + alphabet[new_position]

    return cipher_text[::-1]


def clarify (obscured_message,alphabet,initial_offset,decrement=None) :

    if decrement is None:
        decrement = 0

    message = ""
    alphabet_length = len(alphabet)

    reversed_message = obscured_message[::-1]

    for i in range(len(reversed_message)):
        cc = reversed_message[i]
        position = alphabet.index(cc)
        offset = initial_offset - (i * decrement)
        original_position = (position - offset) % alphabet_length
        message = message + alphabet[original_position]

    return message


def verify (message,alphabet) :
    
    if type(message) != str:
        return False

    if type(alphabet) != str:
        return False

    for char in alphabet:
        if alphabet.count(char) > 1:
            return False

    for char in message:
        if char not in alphabet:
            return False

    return True



def checksum (message) :
    
    product = 1

    for char in message:
        product = product * ord(char)

    value = product * 18793
    quotient, remainder = divmod(value, int(SRN))

    q_hex = hex(quotient)[2:]
    r_hex = hex(remainder)[2:]

    q_part = q_hex[-4:].zfill(4)
    r_part = r_hex[-6:].zfill(6)

    return '0x' + (q_part + r_part).upper()


