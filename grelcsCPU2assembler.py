import sys
import pickle


filepath = "code2bf.asm"
outfile = "mem.bin"
debug = "debug.dat"

try:
    filepath = sys.argv[1]
except IndexError:
    print("no input file specified!!!!!!!!!!!!!!!!!!!!!")

try:
    outfile = sys.argv[2]
except IndexError:
    print("no output file specified!!!!!!!!!!!!!!!!!!!!!")

try:
    debug = sys.argv[3]
except IndexError:
    print("no debug file specified!!!!!!!!!!!!!!!!!!!!!")

inputfile = open(filepath, encoding="utf-8")

code = inputfile.read()

inputfile.close()

word = 256

output = []
outputasm = []

varss = []

def var(var): # don't worry about why there are 2 of the same function...
    global varss
    global word
    for varl in varss:
        if(varl[0] == var):
            result = varl[1]
            return([int((result / word)) % word, result % word])

def label(label):
    global varss
    global word
    for labell in varss:
        if(labell[0] == label):
            result = labell[1]
            return([int((result / word)) % word, result % word])
        
def removeWhitespace(string):
    start = 0
    output = ""
    for char in string:
        if(start == 1):
            output = output + char
        else:
            if(char != " " and char != "\t"):
                start = 1
                output = char
    return(output)

pos = -1

for line in code.split("\n"): # loop to find out where the labels refer to
    words = removeWhitespace(line).lower().split(" ")
    
    if(words[0] == "var"):
        pos = pos + 1; outputasm.append(line)
    if(words[0] == "array"):
        pos = pos + int(words[1])
        for sdfhj in range(int(words[1])):
            outputasm.append(line)
        
    if(words[0] == "label"):
        varss.append([words[1], pos + 1])

    if(words[0] == "nop"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "lda"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "ldb"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "add"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "sub"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "clc" or words[0] == "clrcf"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "jmp"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "jaz" or words[0] == "jmpaz"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "jbz" or words[0] == "jmpbz"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "jnz" or words[0] == "jmpanz"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "jcf"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "laa" or words[0] == "ldadra"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "lab" or words[0] == "ldadrb"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "sta"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "stb"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "saa" or words[0] == "stadra"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "sab" or words[0] == "stadrb"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "adr" or words[0] == "setadr"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "gsb" or words[0] == "gosub"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "rsb" or words[0] == "return"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "cmp" or words[0] == "comp"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "jrl" or words[0] == "jmprel"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "swp" or words[0] == "swap"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "and"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "orr" or words[0] == "or"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "xor"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "jad" or words[0] == "jmpadr"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "int"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "ins" or words[0] == "inta"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "ina" or words[0] == "inca"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "inb" or words[0] == "incb"):
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "lia" or words[0] == "ldia"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "lib" or words[0] == "ldib"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
    elif(words[0] == "varloc"):
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)
        pos = pos + 1; outputasm.append(line)

for line in code.split("\n"): # the actual assembling!
    words = removeWhitespace(line).lower().split(" ")
    
    if(words[0] == "var"):
        if(words[2].isdigit()):
            output.append(int(words[2]))
        else:
            output.append(label(words[2])[2])
        varss.append([words[1], len(output) - 1])

    if(words[0] == "array"):
        for i in range(int(words[1])):
            output.append(0)

    if(words[0] == "nop"):
        output.append(int("0x20", 16))
    elif(words[0] == "lda"):
        output.append(int("0x21", 16))
        varr = var(words[1])
        output.append(varr[0])
        output.append(varr[1])
    elif(words[0] == "ldb"):
        output.append(int("0x22", 16))
        varr = var(words[1])
        output.append(varr[0])
        output.append(varr[1])
    elif(words[0] == "add"):
        output.append(int("0x23", 16))
    elif(words[0] == "sub"):
        output.append(int("0x24", 16))
    elif(words[0] == "clc" or words[0] == "clrcf"):
        output.append(int("0x25", 16))
    elif(words[0] == "jmp"):
        output.append(int("0x26", 16))
        lab = label(words[1])
        output.append(lab[0])
        output.append(lab[1])
    elif(words[0] == "jaz" or words[0] == "jmpaz"):
        output.append(int("0x27", 16))
        lab = label(words[1])
        output.append(lab[0])
        output.append(lab[1])
    elif(words[0] == "jbz" or words[0] == "jmpbz"):
        output.append(int("0x28", 16))
        lab = label(words[1])
        output.append(lab[0])
        output.append(lab[1])
    elif(words[0] == "jnz" or words[0] == "jmpanz"):
        output.append(int("0x29", 16))
        lab = label(words[1])
        output.append(lab[0])
        output.append(lab[1])
    elif(words[0] == "jcf"):
        output.append(int("0x2a", 16))
        lab = label(words[1])
        output.append(lab[0])
        output.append(lab[1])
    elif(words[0] == "laa" or words[0] == "ldadra"):
        output.append(int("0x2b", 16))
    elif(words[0] == "lab" or words[0] == "ldadrb"):
        output.append(int("0x2c", 16))
    elif(words[0] == "sta"):
        output.append(int("0x2d", 16))
        varr = var(words[1])
        output.append(varr[0])
        output.append(varr[1])
    elif(words[0] == "stb"):
        output.append(int("0x2e", 16))
        varr = var(words[1])
        output.append(varr[0])
        output.append(varr[1])
    elif(words[0] == "saa" or words[0] == "stadra"):
        output.append(int("0x2f", 16))
    elif(words[0] == "sab" or words[0] == "stadrb"):
        output.append(int("0x30", 16))
    elif(words[0] == "adr" or words[0] == "setadr"):
        output.append(int("0x31", 16))
    elif(words[0] == "gsb" or words[0] == "gosub"):
        output.append(int("0x32", 16))
        lab = label(words[1])
        output.append(lab[0])
        output.append(lab[1])
    elif(words[0] == "rsb" or words[0] == "return"):
        output.append(int("0x33", 16))
    elif(words[0] == "cmp" or words[0] == "comp"):
        output.append(int("0x34", 16))
    elif(words[0] == "jrl" or words[0] == "jmprel"):
        output.append(int("0x35", 16))
        output.append(int(words[1]))
    elif(words[0] == "swp" or words[0] == "swap"):
        output.append(int("0x36", 16))
    elif(words[0] == "and"):
        output.append(int("0x37", 16))
    elif(words[0] == "orr" or words[0] == "or"):
        output.append(int("0x38", 16))
    elif(words[0] == "xor"):
        output.append(int("0x39", 16))
    elif(words[0] == "jad" or words[0] == "jmpadr"):
        output.append(int("0x3a", 16))
    elif(words[0] == "int"):
        output.append(int("0x3b", 16))
        output.append(int(words[1]))
    elif(words[0] == "ins" or words[0] == "inta"):
        output.append(int("0x3c", 16))
    elif(words[0] == "ina" or words[0] == "inca"):
        output.append(int("0x3d", 16))
    elif(words[0] == "inb" or words[0] == "incb"):
        output.append(int("0x3e", 16))
    elif(words[0] == "lia" or words[0] == "ldia"):
        output.append(int("0x3f", 16))
        output.append(int(words[1]))
    elif(words[0] == "lib" or words[0] == "ldib"):
        output.append(int("0x40", 16))
        output.append(int(words[1]))
    elif(words[0] == "varloc"):
        varr = var(words[1])
        output.append(int("0x3f", 16)) #ldia
        output.append(varr[0])
        output.append(int("0x40", 16)) #ldib
        output.append(varr[1])
    
    
    
    

#print(output)

with open(outfile, 'wb') as file:

    file.write(bytes(output))

    #file.close()

with open(debug, "wb")as file:
    pickle.dump(outputasm, file)
