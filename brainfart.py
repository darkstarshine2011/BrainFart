#!/usr/bin/env python3
#!/usr/bin/env python3
"""
BrainFart Interpreter

This interpreter is based on the COW language interpreter originally written by DeepSeek (AI Assistant).
I (darkstarshine2011) have taken the original COW implementation and modified it to create the BrainFart
language, which replaces COW's cow-themed mnemonics with single-character commands (similar to Brainfuck).

Original COW interpreter: DeepSeek (AI Assistant)
BrainFart modifications and language adaptation: darkstarshine2011

BrainFart Commands (Brainfuck-like with extensions from COW):
    >  : Move pointer right (COW: moO)
    <  : Move pointer left  (COW: mOo)
    +  : Increment current cell (COW: MoO)
    -  : Decrement current cell (COW: MOo)
    ,  : Read a character from input (COW: oom)
    .  : Print current cell as ASCII (COW: OOM)
    [  : Loop start (COW: MOO)
    ]  : Loop end (COW: moo)
    ^  : Execute current cell as command (COW: mOO)
    !  : Zero current cell (COW: OOO)
    &  : Copy/paste register (COW: MMM)
    ;  : Conditional I/O (COW: Moo)

License: AGPLv3
"""

import argparse
import sys
from typing import List, Dict, Optional


class CowInterpreter:
    """Main interpreter class for COW language."""

    # List of all valid COW commands in order (index = command code)
    COMMANDS = [
        "]",   # 0: loop end
        "<",   # 1: move left
        ">",   # 2: move right
        "^",   # 3: execute cell as command
        ";",   # 4: conditional I/O
        "-",   # 5: decrement
        "+",   # 6: increment
        "[",   # 7: loop start
        "!",   # 8: zero cell
        "&",   # 9: copy/paste register
        ".",   # 10: print char
        ",",   # 11: read char
    ]

    def __init__(self, cell_count: int = 30000) -> None:
        """
        Initialize interpreter state.
        :param cell_count: number of memory cells (default 30000)
        """
        self.cells: List[int] = [0] * cell_count
        self.pointer: int = 0                 # index of current cell
        self.register: Optional[int] = None   # register for MMM command
        self.commands: List[int] = []         # compiled program (list of command codes)
        self.cmd_ptr: int = 0                 # program counter
        self.loop_pairs: Dict[int, int] = {}  # maps start -> end and end -> start for loops

    def load_code(self, code: str) -> None:
        self.commands = []
        for ch in code:
            if ch in self.COMMANDS:
                self.commands.append(self.COMMANDS.index(ch))
        self.cmd_ptr = 0
        self._find_loop_pairs()

    def _find_loop_pairs(self) -> None:
        """
        Find matching pairs of MOO (start) and moo (end) using a stack.
        Populates self.loop_pairs with both directions for fast jumps.
        """
        stack: List[int] = []
        self.loop_pairs = {}
        for idx, cmd in enumerate(self.commands):
            if cmd == 7:          # MOO = loop start
                stack.append(idx)
            elif cmd == 0:        # moo = loop end
                if not stack:
                    raise SyntaxError(f"Unmatched 'moo' at position {idx}")
                start = stack.pop()
                self.loop_pairs[start] = idx
                self.loop_pairs[idx] = start
        if stack:
            raise SyntaxError(f"Unmatched 'MOO' at position {stack[-1]}")

    def run(self) -> None:
        while self.cmd_ptr < len(self.commands):
            cmd = self.commands[self.cmd_ptr]
            self._execute(cmd)
            self.cmd_ptr += 1

    def _execute(self, cmd: int) -> None:
        """
        Dispatch a single command code to its handler.
        """
        if cmd == 0:
            self._handle_moo()
        elif cmd == 1:
            self._handle_mOo()
        elif cmd == 2:
            self._handle_moO()
        elif cmd == 3:
            self._handle_mOO()
        elif cmd == 4:
            self._handle_Moo()
        elif cmd == 5:
            self._handle_MOo()
        elif cmd == 6:
            self._handle_MoO()
        elif cmd == 7:
            self._handle_MOO()
        elif cmd == 8:
            self._handle_OOO()
        elif cmd == 9:
            self._handle_MMM()
        elif cmd == 10:
            self._handle_OOM()
        elif cmd == 11:
            self._handle_oom()
        else:
            raise RuntimeError(f"Invalid command code {cmd}")

    # ---------- Command handlers ----------

    def _handle_moO(self) -> None:
        """'>' : move pointer right."""
        self.pointer += 1

    def _handle_mOo(self) -> None:
        """'<' : move pointer left."""
        self.pointer -= 1

    def _handle_MoO(self) -> None:
        """'+' : increment current cell."""
        self.cells[self.pointer] += 1

    def _handle_MOo(self) -> None:
        """'-' : decrement current cell."""
        self.cells[self.pointer] -= 1

    def _handle_oom(self) -> None:
        """Read a character from stdin and store its ASCII value in current cell."""
        try:
            # Read one character (works with multi-byte but we take first byte)
            ch = sys.stdin.read(1)
            if ch == '':
                self.cells[self.pointer] = 0  # EOF -> 0 like Brainfuck
            else:
                self.cells[self.pointer] = ord(ch[0])
        except Exception:
            self.cells[self.pointer] = 0

    def _handle_OOM(self) -> None:
        """Print current cell as ASCII character."""
        sys.stdout.write(chr(self.cells[self.pointer] % 256))
        sys.stdout.flush()

    def _handle_MOO(self) -> None:
        """
        '[' : loop start.
        If current cell == 0, jump to matching moo (end).
        Otherwise, continue into the loop.
        """
        if self.cells[self.pointer] == 0:
            self.cmd_ptr = self.loop_pairs[self.cmd_ptr]  # jump to matching 'moo'
            # After jumping, the main loop will increment cmd_ptr, so we land after 'moo'
        else:
            # enter loop: just advance normally (will be done by run)
            pass

    def _handle_moo(self) -> None:
        """
        ']' : loop end.
        If current cell != 0, jump back to matching MOO (start).
        """
        if self.cells[self.pointer] != 0:
            self.cmd_ptr = self.loop_pairs[self.cmd_ptr]  # jump back to matching 'MOO'
            # The main loop will increment cmd_ptr, so we land after 'MOO'
        else:
            # exit loop: just advance normally
            pass

    def _handle_mOO(self) -> None:
        """
        Execute the value of the current cell as a COW command.
        If the value is out of range or equals 3 (itself), raise an error.
        """
        cmd = self.cells[self.pointer]
        if cmd == 3:
            raise RuntimeError("mOO: infinite recursion (cell value is mOO itself)")
        if cmd < 0 or cmd >= len(self.COMMANDS):
            raise RuntimeError(f"mOO: invalid command code {cmd}")
        # Execute the command (but be careful not to recurse infinitely)
        self._execute(cmd)

    def _handle_Moo(self) -> None:
        """
        Conditional I/O.
        If current cell == 0, perform 'oom' (read char).
        Otherwise, perform 'OOM' (print char).
        """
        if self.cells[self.pointer] == 0:
            self._handle_oom()
        else:
            self._handle_OOM()

    def _handle_OOO(self) -> None:
        """Zero the current cell."""
        self.cells[self.pointer] = 0

    def _handle_MMM(self) -> None:
        """
        Copy/Paste register.
        If register is empty (None), copy current cell value into register.
        Otherwise, paste register value into current cell and clear register.
        """
        if self.register is None:
            self.register = self.cells[self.pointer]
        else:
            self.cells[self.pointer] = self.register
            self.register = None


def main() -> None:
    """Parse command-line arguments and run the interpreter."""
    parser = argparse.ArgumentParser(
        description="Interpret COW language source files."
    )
    parser.add_argument(
        "input",
        help="Path to the .cow source file"
    )
    args = parser.parse_args()

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"Error: File '{args.input}' not found.", file=sys.stderr)
        sys.exit(1)
    except IOError as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)

    interpreter = CowInterpreter()
    try:
        interpreter.load_code(source)
        interpreter.run()
    except (SyntaxError, RuntimeError) as e:
        print(f"Runtime error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()