# -*- coding: utf-8 -*-
# llmx.py -- LLMX Compiler v0.3
# Usage: python llmx.py ctdate.llmx

import re, sys, os
from os.path import basename, splitext, exists
from os import makedirs

# Directive -> stdlib call mapping
TRANSPILE_MAP = {
    "Y.CTDATE"     : "Y.CTDATE(fmt={fmt})",
    "Y.NAME"       : "Y.NAME()",
    "Y.VERSION"    : "Y.VERSION()",
    "FINANCE.VaR"  : "FINANCE.VaR(ticker={arg0}, confidence={arg1}, lookback={arg2})",
    "FINANCE.GREEKS": "FINANCE.GREEKS(symbol={arg0}, expiry={arg1}, spot={arg2})",
}

class LLMXTranspiler:
    @staticmethod
    def parse_line(line: str) -> dict:
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("//"):
            return None

        # Parse: DIRECTIVE args fmt=xxx
        fmt_match = re.search(r'fmt=(\S+)', line)
        fmt = fmt_match.group(1) if fmt_match else "mm/dd/yy"

        # Strip fmt from line for directive parsing
        directive_line = re.sub(r'fmt=\S+', '', line).strip()

        # Extract directive and args
        parts = directive_line.split()
        directive = parts[0]
        args = parts[1:] if len(parts) > 1 else []

        return {"directive": directive, "args": args, "fmt": fmt}

    @staticmethod
    def transpile(filepath: str) -> str:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        calls = []
        for line in lines:
            parsed = LLMXTranspiler.parse_line(line)
            if not parsed:
                continue

            d   = parsed["directive"]
            args = parsed["args"]
            fmt  = parsed["fmt"]

            if d == "Y.CTDATE":
                calls.append(f'print(Y.CTDATE(fmt="{fmt}"))')
            elif d == "Y.NAME":
                calls.append(f'print(Y.NAME())')
            elif d == "Y.VERSION":
                calls.append(f'print(Y.VERSION())')
            elif d == "FINANCE.VaR" and args:
                confidence = args[1] if len(args) > 1 else "0.95"
                lookback   = args[2] if len(args) > 2 else "252"
                calls.append(f'print(FINANCE.VaR(ticker="{args[0]}", confidence={confidence}, lookback={lookback}))')
            elif d == "FINANCE.GREEKS" and len(args) >= 3:
                calls.append(f'print(FINANCE.GREEKS(symbol="{args[0]}", expiry="{args[1]}", spot={args[2]}))')
            else:
                calls.append(f'# UNKNOWN DIRECTIVE: {d}')

        body = "\n".join(f"    {c}" for c in calls)
        source = basename(filepath)

        return (
            "# -*- coding: utf-8 -*-\n"
            f"# DO NOT EDIT - transpiled by llmx.py from {source}\n\n"
            "import sys, os\n"
            "sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n"
            "from llmx_stdlib import Y, FINANCE, SYS\n\n"
            "def main():\n"
            f"{body}\n\n"
            'if __name__ == "__main__":\n'
            "    main()\n"
        )


class QueryProcessor:
    @staticmethod
    def execute(input_path):
        if not exists(input_path):
            print(f"[LLMX] Error: {input_path} not found")
            sys.exit(1)

        code = LLMXTranspiler.transpile(input_path)

        makedirs("generated", exist_ok=True)
        base     = splitext(basename(input_path))[0]
        out_path = f"generated/{base}_generated.py"

        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(code)

        print(f"[LLMX] Transpiled : {input_path} -> {out_path}")
        print(f"[LLMX] Run with   : python {out_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python llmx.py <file>.llmx")
        sys.exit(1)
    QueryProcessor.execute(sys.argv[1])
