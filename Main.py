
class Main:
    def __init__(self, path):
        self.curr_inst = None
        self.path = path
        self.fin = open(path, "r")
        self.comp_to_binary = {
            '0': '0101010',
            '1': '0111111',
            '-1': '0111010',
            'D': '0001100',
            'A': '0110000',
            '!D': '0001101',
            '!A': '0110001',
            '-D': '0001111',
            '-A': '0110011',
            'D+1': '0011111',
            'A+1': '0110111',
            'D-1': '0001110',
            'A-1': '0110010',
            'D+A': '0000010',
            'D-A': '0010011',
            'A-D': '0000111',
            'D&A': '0000000',
            'D|A': '0010101',
            'M': '1110000',
            '!M': '1110001',
            '-M': '1110011',
            'M+1': '1110111',
            'M-1': '1110010',
            'D+M': '1000010',
            'D-M': '1010011',
            'M-D': '1000111',
            'D&M': '1000000',
            'D|M': '1010101'
        }
        self.dest_to_binary = {
            'null': '000',
            '': '000',
            'M': '001',
            'D': '010',
            'DM': '011',
            'MD': '011',
            'A': '100',
            'AM': '101',
            'AD': '110',
            'ADM': '111'
        }
        self.jump_to_binary = {
            'null': '000',
            ''    : '000',
            'JGT': '001',
            'JEQ': '010',
            'JGE': '011',
            'JLT': '100',
            'JNE': '101',
            'JLE': '110',
            'JMP': '111'
        }
        self.symbol_table = {
            "R0": 0,
            "R1": 1,
            "R2": 2,
            "R3": 3,
            "R4": 4,
            "R5": 5,
            "R6": 6,
            "R7": 7,
            "R8": 8,
            "R9": 9,
            "R10": 10,
            "R11": 11,
            "R12": 12,
            "R13": 13,
            "R14": 14,
            "R15": 15,
            "SCREEN": 16384,
            "KBD": 24576,
            "SP": 0,
            "LCL": 1,
            "ARG": 2,
            "THIS": 3,
            "THAT": 4,
        }
        self.start()

    def start(self):
        instruction = self.fin.readline()
        pc = 0
        while instruction != "":
            instruction = instruction.strip()
            if instruction == "" or instruction[0] == "/":  # skip white space and comments
                instruction = self.fin.readline()
                continue

            if instruction[0] == "(":  # Label instruction
                label = instruction[1:-1]
                if label not in self.symbol_table:
                    self.symbol_table[label] = pc
                instruction = self.fin.readline()
                continue
            # A or C Instruction
            pc += 1
            instruction = self.fin.readline()

    def translate_A_instruction(self, num):
        return format(num, '016b')

    def comp(self, cmd):
        return cmd.split(";")[0].split("=")[-1]

    def dest(self, cmd):
        if "=" not in cmd:
            return ""
        return cmd.split("=")[0]

    def jump(self, cmd):
        if ";" not in cmd:
            return ""
        return cmd.split(";")[-1]

    def translate_c_instruction(self, cmd):
        binary = "111" + self.comp_to_binary[self.comp(cmd)]
        binary += self.dest_to_binary[self.dest(cmd)]
        binary += self.jump_to_binary[self.jump(cmd)]
        return binary

    def assemble(self):
        self.fin.seek(0)
        fout = open(self.path.replace(".asm",  ".hack"), "w")
        free_address = 16
        instruction = self.fin.readline()
        while instruction != "":
            instruction = instruction.strip()
            if instruction == "" or instruction[0] == "/" or instruction[0] == "(":  # skip white space and comments and Label instruction
                instruction = self.fin.readline()
                continue

            # A Instruction
            if instruction[0] == "@":
                address = instruction[1:]
                if not address.isnumeric():  # variable
                    variable = address
                    if variable not in self.symbol_table:
                        self.symbol_table[variable] = free_address
                        free_address += 1
                    address = self.symbol_table[variable]
                binary = format(int(address), '016b')

            # C Instruction
            else:
                instruction.replace(" ", "")
                binary = self.translate_c_instruction(instruction)
            fout.write(binary + "\n")
            instruction = self.fin.readline()
        fout.close()


if __name__ == "__main__":
    assembler = Main("Pong.asm")
    assembler.assemble()
