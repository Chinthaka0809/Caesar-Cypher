alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 
'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")

text = input("Type your message: \n").lower()
shift = int(input("Type the shift number: \n"))

def caesar(text,shift,direction):
    caesar_text = ""
    for i in text:
        possition = alphabet.index(i)

        if(direction in "encode"):   
            new_possition = possition + shift
            new_text = alphabet[new_possition]
            caesar_text = caesar_text + new_text
              
        if(direction in "decode"):
            new_possition = possition - shift
            new_text = alphabet[new_possition]
            caesar_text = caesar_text + new_text

    print(f"Your encode text is : {caesar_text}")

caesar(text,shift,direction)



# def encrypt(plain_text,shift_amount):
#     ciper_text = ""
#     for i in plain_text:
#         x = alphabet.index(i)
#         x +=  shift_amount
#         new_text = alphabet[x]
#         ciper_text =   ciper_text + new_text
#     print(f"Encoded text is : {ciper_text}") 
#     return ciper_text
      
# def decrypt(ciper_text,shift_amount):
#     caeser_text = ""
#     for j in ciper_text:
#             j =  alphabet.index(j)
#             j = j - shift
#             new_text = alphabet[j]
#             caeser_text = caeser_text + new_text
#     print(f"You decode text :{caeser_text}") 

# if(direction in "encode"):
#     encrypt(plain_text = text,shift_amount = shift)
    
# if(direction in "decode"):
#     decrypt(ciper_text = text,shift_amount =shift)
  
    