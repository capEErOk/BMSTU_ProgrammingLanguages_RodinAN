"""Дизассемблер байткода."""


def disasm(compiler) -> str:
    starts = {f.address: f for f in compiler.functions}
    gnames = {i: n for n, i in compiler.names.items()}
    local = gnames
    lines = []
    for index, instr in enumerate(compiler.code):
        if index in starts:
            info = starts[index]
            local = {i: n for n, i in info.names.items()}
            lines.append(f"--- функция {info.name} ---")
        op, arg = instr.op, instr.arg
        note = ""
        if op == "LOAD_CONST":
            note = repr(compiler.consts[arg])
        elif op in ("LOAD_VAR", "STORE_VAR"):
            note = local[arg]
        elif op == "LOAD_GLOBAL":
            note = gnames[arg]
        elif op == "CALL":
            note = compiler.functions[arg].name
        text = f"{index:3d}  {op:<22}{'' if arg is None else arg:<4}"
        lines.append(f"{text}; {note}" if note else text.rstrip())
    return "\n".join(lines)
