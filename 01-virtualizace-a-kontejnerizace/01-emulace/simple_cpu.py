class SimpleEmulator:
    """Jednoduchy fiktivni procesor se dvema registry A a B."""

    def __init__(self):
        # --- HARDWARE STAV PROCESORU ---
        self.register_a = 0   # registr A (sem se uklada i vysledek vypoctu)
        self.register_b = 0   # registr B
        self.pc = 0           # Program Counter = na ktere pozici v pameti prave jsme
        self.running = True   # bezi procesor? (HALT ho nastavi na False)

    def run(self, memory):
        # Hlavni smycka procesoru: bezi, dokud nepotka HALT nebo konec pameti
        while self.running and self.pc < len(memory):
            # 1. FETCH - nacti instrukci (opcode) z pameti a posun se dal
            opcode = memory[self.pc]
            self.pc += 1

            # 2. DECODE + 3. EXECUTE - podle cisla instrukce udelej akci
            if opcode == 0x01:  # LOAD_A: dalsi cislo v pameti uloz do A
                self.register_a = memory[self.pc]
                self.pc += 1    # preskocime parametr, uz jsme ho precetli

            elif opcode == 0x02:  # LOAD_B: dalsi cislo v pameti uloz do B
                self.register_b = memory[self.pc]
                self.pc += 1

            elif opcode == 0x03:  # ADD: A = A + B
                self.register_a = self.register_a + self.register_b

            elif opcode == 0x04:  # PRINT: vypis obsah registru A
                print("VYSTUP:", self.register_a)

            # =====================================================
            # UKOL 1: nova instrukce SUB (0x05)
            # Odecte B od A a vysledek ulozi do A.
            # =====================================================
            elif opcode == 0x05:  # SUB: A = A - B
                self.register_a = self.register_a - self.register_b

            # =====================================================
            # UKOL 2: nova instrukce SWAP (0x06)
            # Prohodi hodnoty registru A a B (Python to umi na 1 radek).
            # =====================================================
            elif opcode == 0x06:  # SWAP: A <-> B
                self.register_a, self.register_b = self.register_b, self.register_a

            elif opcode == 0xFF:  # HALT: zastav procesor
                self.running = False


# =========================================================
# PROGRAMY (ROM) - posloupnosti instrukci pro kazdy ukol
# =========================================================

# UKOL 0: spocitej 50 + 50 -> vypise 100
rom0 = [
    0x01, 50,   # LOAD_A 50   -> A = 50
    0x02, 50,   # LOAD_B 50   -> B = 50
    0x03,       # ADD         -> A = 50 + 50 = 100
    0x04,       # PRINT       -> vypise 100
    0xFF,       # HALT
]

# UKOL 1: spocitej 50 - 20 pomoci nove instrukce SUB -> vypise 30
rom1 = [
    0x01, 50,   # LOAD_A 50   -> A = 50
    0x02, 20,   # LOAD_B 20   -> B = 20
    0x05,       # SUB         -> A = 50 - 20 = 30
    0x04,       # PRINT       -> vypise 30
    0xFF,       # HALT
]

# UKOL 2: otestuj SWAP -> musi vypsat 2 (ne 1)
rom2 = [
    0x01, 1,    # LOAD_A 1    -> A = 1
    0x02, 2,    # LOAD_B 2    -> B = 2
    0x06,       # SWAP        -> A = 2, B = 1
    0x04,       # PRINT       -> vypise 2
    0xFF,       # HALT
]

# UKOL 4: ROM Hacker - vysledek = (A + B) - A, po nacteni uz zadny LOAD
rom4 = [
    0x01, 10,   # LOAD_A 10   -> A = 10
    0x02, 5,    # LOAD_B 5    -> B = 5   (od ted zadny LOAD!)
    0x06,       # SWAP        -> A = 5,  B = 10  (puvodni A si schovame v B)
    0x03,       # ADD         -> A = 5 + 10 = 15 (to je A + B)
    0x05,       # SUB         -> A = 15 - 10 = 5 (odecteme puvodni A)
    0x04,       # PRINT       -> vypise 5
    0xFF,       # HALT
]


if __name__ == "__main__":
    # Spustime postupne vsechny programy, pokazde na novem procesoru
    for rom in [rom0, rom1, rom2, rom4]:
        SimpleEmulator().run(rom)
        print()
