# HELPER FUNCTIONS
def int2bin(n, bits):
    # Converts Integer n with d bits to binary in 2's compliment form. 
    s = bin(n & int("1"*bits, 2))[2:]
    return ("{0:0>%s}" % (bits)).format(s)

def bin2int(val, bits):
    # Converts 2's compliment form n to Integer n with d bits to binary in. 
    """compute the 2's complement of int value val"""
    if (val & (1 << (bits - 1))) != 0: 
        val = val - (1 << bits)        
    return val                         
def addressExtend(val,bits):
    # Performs the Function of Sign Extend Module in MIPS.
    return (32-bits)*"0"+val
class Register():
    def __init__(self):
          self.register = ["00000000000000000000000000000000"*31]
          self.read1 = "00000"
          self.read2 = "00000"
          self.write1 = "00000"
          self.write = "0"
          self.read = "0"
          self.read1_out = "00000000000000000000000000000000"
          self.read2_out = "00000000000000000000000000000000"
class ALU():
     def __init__(self):
          self.input1 = "00000000000000000000000000000000"
          self.input2 = "00000000000000000000000000000000"
          self.zero = "0"
          self.result = "00000000000000000000000000000000"

class DataMemory():
     def __init__(self,data):
          self.data = data
          self.address = "00000000000000000000000000000000"
          self.valuewritten = "00000000000000000000000000000000"
          self.read_output = "00000000000000000000000000000000"
class Processor():
    def __init__(self,instructions,data):       
        self.data = DataMemory(data)  #Intialize Components.
        self.ALU = ALU()
        self.register = Register()
        self.instructions = instructions 
        self.insMemStart = "00000000010000000000000000000000" #Address of first instruction location. 
        self.dataMemStart = "00010000000000010000000000000000" #Address of first data location
        self.PC = self.insMemStart #Address of the first instruction in memory.
        self.currentInstruction = "00000000000000000000000000000000"
        self.RegDst = "0"  #Initialize All Control Signals. 
        self.Branch = "0"
        self.PCSrc = "0"
        self.MemRead = "0"
        self.MemToReg = "0"
        self.ALUOP = "000"
        self.MemWrite = "0"
        self.ALUSrc = "0"
        self.RegWrite = "0"
    def Execute(self):
        while(bin2int(self.PC,32)-bin2int(self.insMemStart,32)<len(self.instructions)):
             self.IF()
             self.Control()
             self.ID()
             self.EX()
             self.MEM()
             self.WB()
             if (self.PCSrc == "0"):
                  self.PC = int2bin(bin2int(self.PC,32)+4,32)
             else:
                  self.PC =int2bin(bin2int(addressExtend(self.currentInstruction[32-i]),32)+4+bin2int(self.PC,32),32)
             
    def Control(self):
         print("RUNNING")
    def IF(self):
        print(bin2int(self.PC,32), type(self.PC))
        currentpos = bin2int(self.PC,32)-bin2int(self.PC,32)
        self.currentInstruction = self.instructions[currentpos]+self.instructions[currentpos+1]+self.instructions[currentpos+2]+self.instructions[currentpos+3]

    def ID(self):
        self.register.read1 = self.currentInstruction[6:11]
        self.register.read2 = self.currentInstruction[11:16]
        if (self.RegDst == "0"):
            self.register.write1 = self.currentInstruction[11:16]
        else:
            self.register.write1 = self.currentInstruction[16:21]
        if (self.RegWrite == "0"):
            self.register.read1_out = self.register.register[bin2int(self.register.read1,5)]
            self.register.read2_out = self.register.register[bin2int(self.register.read2,5)]
        
    def EX(self):
        print("RUNNING")
    def MEM(self):
        print("RUNNING")
    def WB(self):
        print("RUNNING")
         


# Get Binary Instructions/Data from Instruction File and Put it into Memory
instruction_file = open('instructions.txt', 'r')
i_file_content = instruction_file.readlines()
array_instruction_file = []
for i in i_file_content:
    array_instruction_file.append(i[0:8])
    array_instruction_file.append(i[8:16])
    array_instruction_file.append(i[16:24])
    array_instruction_file.append(i[24:32])

data_file = open('data.txt', 'r')
d_file_content = data_file.readlines()
array_data_file = []
for i in d_file_content:
    array_data_file.append(i[0:8])
    array_data_file.append(i[8:16])
    array_data_file.append(i[16:24])
    array_data_file.append(i[24:32])

# print(array_instruction_file,array_data_file)
# Create a Processor Instance.
A =Processor(array_instruction_file,array_data_file)