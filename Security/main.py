mypass = input("Enter password: ")

def char_list():
    
    charlist = [' ','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z',
    'A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','0','1','2','3','4','5','6','7','8','9',
    '!','@','#','$','%','^','&','*','(',')','-','_','=','+','[',']','{','}',',',';',':','.','<','>','?','/','\\','|']
    
    return charlist

def setting_charlist(mypass):

    numch = len(char_list())
    mypass_list_int = [0] * len(mypass)
    num_list = [0] * numch
    les_pass= len(mypass)
    for j in range(les_pass):
    
        for i in range(numch):
        
        
            if mypass[j] == char_list()[i]:
                
                num_list[i] = i
                mypass_list_int[j] = i
                
                break
            
        
    return mypass_list_int
joe=setting_charlist(mypass)
print(joe)

def math_encrypt(joe):
    
    math_joe = [0] * len(joe)
    secret_key = 42 # Example secret key
    for i in range(len(joe)):

        math_joe[i] = joe[i] * 437
    return math_joe

def hex_Math_joe():
    
    math_joe = math_encrypt(joe)
    hex_math_joe = [hex(num) for num in math_joe]
    new_hex_joe = [h[2:].upper() for h in hex_math_joe]
    return new_hex_joe

def stringify(mypass):
    len_p=len(mypass)
    len_h=[0]*len_p
    hex_list = hex_Math_joe()
    for i in range(len(hex_list)):
        len_h[i]=len(hex_list[i])
        


    
    print(len_h)
    run=''.join(map(str, len_h))
    running = ''.join(map(str, hex_list))
    running = running+str(len_p)
    result =str(run)+running
    return result


result = stringify(mypass)


print(result)


#decrypt function 

decr_pass = input("Enter encrypted password: ")

def de_find_len(decr_pass):
    len_decr = len(decr_pass)
    decr_list = list(decr_pass)
    ls_num = int(decr_list[len_decr - 1])
    len_org_pass=0
    if ls_num < 8:
        lsf_num = decr_list[len_decr - 2]
        len_org_pass = int(str(lsf_num) + str(ls_num))
        x=len_org_pass
    else:
        len_org_pass = ls_num
        x=len_org_pass
    
    return x

x=de_find_len(decr_pass)

def de_int_pass(decr_pass,x):
    decr_list = list(decr_pass)
    nubing=decr_list[:x]
    return nubing



nub_x=de_int_pass(decr_pass,x)
print(nub_x)
print(x)
def de_hex_pass(decr_pass,x):
    all_pass=list(decr_pass)
    
    pass_wo_num_x=all_pass[x:]
    x=str(x)
    u=len(x)
    real_pass_hex_list=pass_wo_num_x[:-u]
    
    
    
    
    return real_pass_hex_list

hex_decr_pass=de_hex_pass(decr_pass,x)
print(hex_decr_pass)

def com_hex_decr_pass(hex_decr_pass,x,nub_x):
    reconstructed_hex_list = [] 
    cur_pos = 0
    for i in range(x):
        length = int(nub_x[i])
        hex_chunk_list = hex_decr_pass[cur_pos : cur_pos + length]
        reconstructed_hex_list.append("".join(hex_chunk_list))
        cur_pos += length
    return reconstructed_hex_list
    

de_find_len(decr_pass)
new_hex=com_hex_decr_pass(hex_decr_pass,x,nub_x)
print(new_hex)

def de_math_encrypt(new_hex):
    math_joe = [0] * len(new_hex)
    for i in range(len(new_hex)):
        math_joe[i] = int(new_hex[i], 16) // 437
    return math_joe

decrypted_math = de_math_encrypt(new_hex)
print(decrypted_math)

def de_char_list(char_list, decrypted_math):
    decrypted_pass = [''] * len(decrypted_math)
    for j in range(len(decrypted_math)):
        for i in range(len(char_list)):
            if decrypted_math[j] == i:
                decrypted_pass[j] = char_list[i]
                break
    return ''.join(decrypted_pass)

final_decrypted_pass = de_char_list(char_list(), decrypted_math)
print("Decrypted password:", final_decrypted_pass)
