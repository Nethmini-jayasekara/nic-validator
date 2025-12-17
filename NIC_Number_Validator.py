class NICValidator:
    
    def __init__(self):
        self.alphabet = set('0123456789VXvx')
        self.states = {
            'q0', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6', 
            'q7', 'q8', 'q9', 'q10', 'q11', 'q12','qReject'
        }
        self.start_state = 'q0'
        self.accept_states = { 'q12'}
        self.transitions = {}
        self._build_transition_table()
    
    def _build_transition_table(self):
        for digit in '0123456789':
            self.transitions[('q0', digit)] = 'q1'
        
        for i in range(1, 9):
            for digit in '0123456789':
                self.transitions[(f'q{i}', digit)] = f'q{i+1}'
        
        for letter in ['V', 'X', 'v', 'x']:
            self.transitions[('q9', letter)] = 'q12'
        for digit in '0123456789':
            self.transitions[('q9', digit)] = 'q10'
        
        for digit in '0123456789':
            self.transitions[('q10', digit)] = 'q11'
            self.transitions[('q11', digit)] = 'q12'
    
    def validate(self, nic):
        if not nic:
            return 'REJECT', ['q0']
        
        current_state = self.start_state
        state_trace = [current_state]
        
        for char in nic:
            if char not in self.alphabet:
                return 'REJECT', state_trace
            
            next_state = self.transitions.get((current_state, char), 'qReject')
            
            if next_state == 'qReject':
                state_trace.append('qReject')
                return 'REJECT', state_trace
            
            current_state = next_state
            state_trace.append(current_state)
        
        if current_state in self.accept_states:
            return 'ACCEPT', state_trace
        else:
            return 'REJECT', state_trace
    
    def validate_with_details(self, nic):
        result, trace = self.validate(nic)
        
        details = {
            'nic': nic,
            'result': result,
            'state_trace': ' → '.join(trace),
            'format': None,
            'length': len(nic),
            'valid_length': None
        }
        
        if result == 'ACCEPT':
            if len(nic) == 10:
                details['format'] = 'OLD (Pre-2016)'
                details['valid_length'] = True
                details['suffix'] = nic[-1].upper()
            elif len(nic) == 12:
                details['format'] = 'NEW (Post-2016)'
                details['valid_length'] = True
                year = nic[:4]
                day_num = nic[4:7]
                serial = nic[7:12]
                details['year'] = year
                details['day_number'] = day_num
                details['serial'] = serial
                
                day_int = int(day_num)
                if 1 <= day_int <= 366:
                    details['gender'] = 'Male'
                elif 501 <= day_int <= 866:
                    details['gender'] = 'Female'
                else:
                    details['gender'] = 'Invalid day number'
        else:
            details['valid_length'] = (len(nic) == 10 or len(nic) == 12)
        
        return details


def print_separator():
    print("=" * 80)


def print_validation_result(details):
    print(f"\nNIC Number: {details['nic']}")
    print(f"Result: {details['result']}")
    print(f"State Trace: {details['state_trace']}")
    
    if details['result'] == 'ACCEPT':
        print(f"Format: {details['format']}")
        if details['format'] == 'OLD (Pre-2016)':
            print(f"Suffix: {details['suffix']}")
        elif details['format'] == 'NEW (Post-2016)':
            print(f"Year: {details['year']}")
            print(f"Day Number: {details['day_number']}")
            print(f"Gender: {details['gender']}")
            print(f"Serial: {details['serial']}")
    else:
        print(f"Length: {details['length']} (Valid: {details['valid_length']})")


def run_test_suite():
    validator = NICValidator()
    
    print_separator()
    print("SRI LANKAN NIC VALIDATOR - DFA IMPLEMENTATION")
    print("Automata Theory Make-Up Assignment")
    print_separator()
    
    test_cases = [
        ("123456789V", "Valid old format - Standard NIC"),
        ("987654321X", "Valid old format - Special NIC (foreign national)"),
        ("850234567V", "Valid old format - Person born in 1985"),
        ("750123456v", "Valid old format - lowercase v"),
        ("650987654x", "Valid old format - lowercase x"),
        ("200012345678", "Valid new format - Born in year 2000, Male"),
        ("199556789012", "Valid new format - Born in 1995, Female (day 556)"),
        ("200250112345", "Valid new format - Female born in 2002 (day 501)"),
        ("201001298765", "Valid new format - Born in 2010, Male (day 12)"),
        ("198536543210", "Valid new format - Born in 1985, Female (day 365)"),
        ("12345V", "INVALID - Too short (only 6 characters)"),
        ("ABCDEFGHIJK", "INVALID - Contains non-digit characters"),
        ("1234567890", "INVALID - 10 digits without V/X suffix"),
        ("123456789Y", "INVALID - Invalid suffix (Y not allowed)"),
        ("123456789VV", "INVALID - Too long for old format"),
        ("20001234567", "INVALID - Too short for new format (11 digits)"),
        ("2000123456789", "INVALID - Too long (13 digits)"),
        ("", "INVALID - Empty string"),
        ("12 3456789V", "INVALID - Contains space"),
        ("123-456-789V", "INVALID - Contains hyphens"),
    ]
    
    print("\nTEST SUITE - Real-World Sri Lankan NIC Examples")
    print_separator()
    
    accept_count = 0
    reject_count = 0
    
    for nic, description in test_cases:
        print(f"\n📋 Test: {description}")
        details = validator.validate_with_details(nic)
        print_validation_result(details)
        
        if details['result'] == 'ACCEPT':
            accept_count += 1
        else:
            reject_count += 1
        
        print("-" * 80)
    
    print_separator()
    print(f"\nTEST SUMMARY:")
    print(f"Total Tests: {len(test_cases)}")
    print(f"Accepted: {accept_count}")
    print(f"Rejected: {reject_count}")
    print_separator()


def interactive_mode():
    validator = NICValidator()
    
    print("\n" + "=" * 80)
    print("INTERACTIVE NIC VALIDATION MODE")
    print("=" * 80)
    print("Enter NIC numbers to validate (type 'exit' to quit)")
    print()
    
    while True:
        nic = input("Enter NIC Number: ").strip()
        
        if nic.lower() == 'exit':
            print("\nExiting interactive mode. Thank you!")
            break
        
        if not nic:
            print("Please enter a valid NIC number.\n")
            continue
        
        details = validator.validate_with_details(nic)
        print_validation_result(details)
        print()


if __name__ == "__main__":
    run_test_suite()