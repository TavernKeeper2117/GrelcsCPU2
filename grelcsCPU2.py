import time
import sys
import pickle

filepath = "mem.bin"
debugpath = "debug.dat"

try:
    filepath = sys.argv[1]
except IndexError:
    print("no input file specified!!!!!!!!!!!!!!!!!!!!!")

try:
    debugpath = sys.argv[2]
except IndexError:
    print("no debug file specified, you may not be able to use ASM debug :(")    

file = open(filepath, 'rb')

memory = bytearray(file.read())
file.close()

word = 256

debug = False
asmDebug = False

try: # check for debug
    if("--asmdebug" in sys.argv):
        asmDebug = True
        with open(debugpath, "rb") as file2:
            outputasm = pickle.load(file2)
    if("--debug" in sys.argv):
        debug = True
except IndexError:
    pass

def xor(a, b):
    return (a and not b) or (not a and b)

def interrupt(value):
    global a
    global b
    global pc
    global addr
    global overflow
    if(value == 0):
        print(chr(a)) # output ascii
    elif(value == 1):
        a = ord(input()) # input ascii
    elif(value == 2):
        print(a) # output a number!

pc = 0
overflow = 0
a = 0
b = 0
addr = 0
stack = []
while True:
    inst = memory[pc]
    if(debug):
        print("    ", pc, inst)
    if(asmDebug):
        print(outputasm[pc])

    if(inst == int("0x20", 16)):
        if(debug):
            print("   nop")
        pc = pc + 1
    elif(inst == int("0x21", 16)):
        if(debug):
            print("   lda")
        a = memory[(memory[pc+1] * word) + memory[pc+2]]
        pc = pc + 3
    elif(inst == int("0x22", 16)):
        if(debug):
            print("   ldb")
        b = memory[(memory[pc+1] * word) + memory[pc+2]]
        pc = pc + 3
    elif(inst == int("0x23", 16)):
        if(debug):
            print("   add")
        result = (a + b) + overflow
        a = result % word
        if(result >= word):
            overflow = 1
        else:
            overflow = 0
        
        #print(memory[memory[pc+3]])
        pc = pc + 1
    elif(inst == int("0x24", 16)):
        if(debug):
            print("   sub")
        result = (a - b) - overflow
        a = result % word
        if(result < 0):
            overflow = 1
        else:
            overflow = 0
        #print(memory[memory[pc+3]])
        pc = pc + 1
    elif(inst == int("0x25", 16)):
        if(debug):
            print("   clc (clrcf)")
        overflow = 0
        pc = pc + 1
    elif(inst == int("0x26", 16)):
        if(debug):
            print("   jmp")
        if(True):
            pc = (memory[pc+1] * word) + (memory[pc+2])
        else:
            pc = pc + 3
    elif(inst == int("0x27", 16)):
        if(debug):
            print("   jaz (jmpaz)")
        if(a == 0):
            pc = (memory[pc+1] * word) + (memory[pc+2])
        else:
            pc = pc + 3
    elif(inst == int("0x28", 16)):
        if(debug):
            print("   jbz (jmpbz)")
        if(b == 0):
            pc = (memory[pc+1] * word) + (memory[pc+2])
        else:
            pc = pc + 3
    elif(inst == int("0x29", 16)):
        if(debug):
            print("   jnz (jmpanz)")
        if(a != 0):
            pc = (memory[pc+1] * word) + (memory[pc+2])
        else:
            pc = pc + 3
    elif(inst == int("0x2a", 16)):
        if(debug):
            print("   jcf")
        if(overflow != 0):
            pc = (memory[pc+1] * word) + (memory[pc+2])
        else:
            pc = pc + 3
    elif(inst == int("0x2b", 16)):
        if(debug):
            print("   laa (ldadra)")
        a = memory[addr]
        pc = pc + 1
    elif(inst == int("0x2c", 16)):
        if(debug):
            print("   lab (ldadrb)")
        b = memory[addr]
        pc = pc + 1
    elif(inst == int("0x2d", 16)):
        if(debug):
            print("   sta")
        memory[(memory[pc+1] * word) + memory[pc+2]] = a
        pc = pc + 3
    elif(inst == int("0x2e", 16)):
        if(debug):
            print("   stb")
        memory[(memory[pc+1] * word) + memory[pc+2]] = b
        pc = pc + 3
    elif(inst == int("0x2f", 16)):
        if(debug):
            print("   saa (stadra)")
        memory[addr] = a
        pc = pc + 1
    elif(inst == int("0x30", 16)):
        if(debug):
            print("   sab (stadrb)")
        memory[addr] = b
        pc = pc + 1
    elif(inst == int("0x31", 16)):
        if(debug):
            print("   adr (setadr)")
        addr = (a * word) + b
        pc = pc + 1
    elif(inst == int("0x32", 16)):
        if(debug):
            print("   gsb (gosub)")
        stack.append(pc + 3)
        pc = (memory[pc+1] * word) + (memory[pc+2])
    elif(inst == int("0x33", 16)):
        if(debug):
            print("   rsb (return)")
        pc = stack[-1]
        del(stack[-1])
    if(inst == int("0x34", 16)):
        if(debug):
            print("   cmp (comp)")
        if(a == b):
            a = 1
        else:
            a = 0
        pc = pc + 1
    if(inst == int("0x35", 16)):
        if(debug):
            print("   jrl (jmprel)")
        pc = pc + memory[pc+1]
    if(inst == int("0x36", 16)):
        if(debug):
            print("   swp (swap)")
        c = a
        a = b
        b = c
        pc = pc + 1
    if(inst == int("0x37", 16)):
        if(debug):
            print("   and")
        a = a & b
        pc = pc + 1
    if(inst == int("0x38", 16)):
        if(debug):
            print("   orr (or)")
        a = a | b
        pc = pc + 1
    if(inst == int("0x39", 16)):
        if(debug):
            print("   xor")
        a = xor(a, b)
        pc = pc + 1
    if(inst == int("0x3a", 16)):
        if(debug):
            print("   jad (jmpadr)")
        pc = addr
    if(inst == int("0x3b", 16)):
        if(debug):
            print("   int")
        interrupt(memory[pc+1])
        pc = pc + 2
    if(inst == int("0x3c", 16)):
        if(debug):
            print("   ins (inta)")
        interrupt(a)
        pc = pc + 1
    if(inst == int("0x3d", 16)):
        if(debug):
            print("   ina (inca)")
        a = (a + 1) % word
        pc = pc + 1
    if(inst == int("0x3e", 16)):
        if(debug):
            print("   inb (incb)")
        b = (b + 1) % word
        pc = pc + 1
    if(inst == int("0x3f", 16)):
        if(debug):
            print("   lia (ldia)")
        a = memory[pc+1]
        pc = pc + 2
    if(inst == int("0x40", 16)):
        if(debug):
            print("   lib (ldib)")
        b = memory[pc+1]
        pc = pc + 2
    
    #time.sleep(0.05)
        
