####################################################
#
# TASK 1: Cipher Machine
# Please fill in your 8-digit Student Registration Number below
SRN='24108199'
####################################################

####################################################
def obscure (message,alphabet,initial_offset,decrement=None) :
    # this function implements a 'rolling' Caesar cipher, in which the
    # letter shift is specified by two parameters:
    # starting_offset and decrement
    #
    # message and alphabet are both character strings
    # all characters in message are drawn from alphabet
    # alphabet contains no repeated characters
    #
    # starting_offset is an integer
    # decrement is an optional parameter with default value None:
    #   if a decrement is supplied it will be an integer
    #   when the function is called without a decrement it behaves
    #   as if it had been called with a decrement of 0
    # 
    # each character, pc, in message is replaced by a character, cc,
    # drawn from the same alphabet, by taking the position of pc in alphabet
    # then adding an offset, and using the result as the position of the
    # replacement character. If position+offset is pointing beyond the end
    # of the alphabet it wraps around to the beginning of the alphabet, so
    # for an alphabet of 10 characters a character in position 6 with an
    # offset of 5 is replaced by the character in position 1, and the same
    # character with an offset of 17 is replaced by the character in position 2 
    # 
    # for the first character in message the offset is starting_offset
    # for the second character the offset is starting_offset - decrement
    # for the third character it is starting_offset - 2*decrement, and so on
    #
    # the resulting cipher text is reversed before it is returned
    #
    # for example, if
    #   alphabet is           ' zyxwvutsrqponmlkjihgfedcba'
    #   message is            'wave goodbye'
    #   starting_offset is     0
    #   and decrement is       0
    #   obscure returns       'eybdoog evaw'
    #   if starting_offset is  0
    #   and decrement is       2
    #   obscure returns       ' rttb qhkzcw'
    #   if starting_offset is  2
    #   and decrement is       0
    #   obscure returns       'cw bmmeyctzu'
    #   if starting_offset is  2
    #   and decrement is       2
    #   obscure returns       'yprr yofixau'
    #   if starting_offset is  20
    #   and decrement is       2
    #   obscure returns       'gy  igxorfjc'
    #
    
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
    # this function deciphers messages created by the function obscure
    # with the same values for alphabet, initial_offset and decrement
    #
    # obscured_message and alphabet are both character strings
    # initial_offset is an integer
    # decrement is an optional integer parameter with default value None
    #
    # all characters in obscured_message are drawn from alphabet
    # alphabet contains no repeated characters
    #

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
    # returns True when the following are all True:
    # 
    # 1 message and alphabet are both character strings
    # 2 alphabet does not contain any repeated characters
    # 3 all characters in message are in alphabet
    #
    # If any of these is False the function returns False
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
    # message is a character string
    #
    # the function returns a 9 digit hexadecimal value represented
    # as a 9 character string
    #
    # first multiply together the character codes of all the characters
    # in message (the code for a character may be obtained using the
    # ord function)
    # this will give you an integer product
    # multiply that product by 18793
    # then obtain the quotient and the remainder on dividing the
    # result by your 8 digit (decimal) student registration number
    #
    # this leaves you with two integer values, each of which can be
    # represented in hexadecimal (using the hex function)
    # combine them to give a single 9 character string of the form
    #    QQQRRRRRR
    #
    # the first 3 digits of the string returned, QQQ, should be 
    # a hexadecimal representation of the quotient
    # if the quotient is too small for 3 hex digits it should be padded
    # with leading zeros. if it is too large just use the 3 least
    # significant digits
    #
    # the last 6 digits of the string returned, RRRRRR, should be
    # a hexadecimal representation of the remainder
    # if the remainder is too small for 6 hex digits it should be padded
    # with leading zeros. if it is too large just use the 6 least
    # significant digits
    #
    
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


