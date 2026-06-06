import sys

class GhostFlowEngine:
    def __init__(self, raw_payload):
        self.payload = raw_payload

    def generate_befunge_maze(self):
        """Wraps the payload inside a 2D non-linear Befunge matrix path."""
        # Creating a 2D loop using arrows to confuse static binary analysis
        maze = " > v \n"
        maze += f" ^ {self.payload} < \n"
        maze += " v _ @ \n"
        return maze

    def generate_whitespace_shroud(self, data):
        """Converts text data into pure invisible Whitespace code (Spaces & Tabs)."""
        shroud = ""
        for char in data:
            # Get 8-bit binary representation of the character
            binary = format(ord(char), '08b')
            # Whitespace Rule: Space for '0', Tab for '1', LF (Line Feed) for instruction end
            for bit in binary:
                if bit == '0':
                    shroud += " "   # Space
                else:
                    shroud += "\t"  # Tab
            shroud += "\n"          # End of character packet
        return shroud

    def deploy_stealth_chain(self):
        print("[*] Initializing GHOST-FLOW Stealth Engine...")
        print("[+] Phase 1: Injecting payload into 2D Befunge Maze.")
        maze_output = self.generate_befunge_maze()
        
        print("[+] Phase 2: Shrouding data into invisible Whitespace vectors.")
        whitespace_output = self.generate_whitespace_shroud(maze_output)
        
        return maze_output, whitespace_output

if __name__ == "__main__":
    sensitive_signature = "ACCESS_GRANTED_00"
    
    engine = GhostFlowEngine(sensitive_signature)
    maze, shroud = engine.deploy_stealth_chain()
    
    print("\n[!] 2D BEFUNGE MATRIX GENERATED:\n" + maze)
    print("[!] WHITESPACE SHROUD GENERATED (RAW INVISIBLE STREAM):")
    # Displaying visible placeholders so we can see it in terminal
    visible_preview = shroud.replace(" ", "[SPACE]").replace("\t", "[TAB]").replace("\n", "[LF]\n")
    print(visible_preview[:300] + "...\n")
    
    # Save the invisible code directly into a payload file
    with open("payload.ws", "w") as f:
        f.write(shroud)
    print("[+] Invisible file 'payload.ws' successfully compiled locally!")