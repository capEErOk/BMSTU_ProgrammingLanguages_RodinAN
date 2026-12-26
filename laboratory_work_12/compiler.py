"""Компилятор AST в стековый байткод. Вариант 17: локальные переменные и CALL/RET."""
import operator
from dataclasses import dataclass, field

from ast_nodes import (Assign, BinOp, Block, Bool, Call, Declare, ExprStmt,
                       Function, If, Number, Print, Return, String, UnaryOp,
                       Variable, While)
from instruction import Instruction

BINARY = {"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV", "%": "MOD",
          "==": "EQ", "!=": "NE", "<": "LT", ">": "GT", "<=": "LE", ">=": "GE"}
FOLD = {"+": operator.add, "-": operator.sub, "*": operator.mul}
DEFAULTS = {"целое": 0, "цел": 0, "вещ": 0.0, "вещественное": 0.0, "строка": ""}


class CompileError(Exception):
    pass


@dataclass
class FunctionInfo:
    name: str
    nparams: int
    address: int = 0
    names: dict = field(default_factory=dict)   # имя -> номер локального слота


def local_names(body: list):
    """Имена, которые объявляются или присваиваются в теле функции."""
    for node in body:
        if isinstance(node, (Declare, Assign)):
            yield node.name
        elif isinstance(node, If):
            yield from local_names(node.then_body)
            yield from local_names(node.else_body)
        elif isinstance(node, (While, Block)):
            yield from local_names(node.body)


class Compiler:
    def __init__(self, fold: bool = True):
        self.fold = fold                      # свёртка констант
        self.code: list[Instruction] = []
        self.consts: list = []
        self.names: dict[str, int] = {}       # глобальные переменные
        self.functions: list[FunctionInfo] = []
        self.function_ids: dict[str, int] = {}
        self.current: FunctionInfo | None = None

    def emit(self, op: str, arg: int | None = None) -> int:
        self.code.append(Instruction(op, arg))
        return len(self.code) - 1

    def patch(self, position: int):
        self.code[position].arg = len(self.code)

    def const(self, value):
        for i, item in enumerate(self.consts):
            if type(item) is type(value) and item == value:
                break
        else:
            i = len(self.consts)
            self.consts.append(value)
        self.emit("LOAD_CONST", i)

    def load(self, name: str):
        if self.current and name in self.current.names:
            self.emit("LOAD_VAR", self.current.names[name])
        else:
            index = self.names.setdefault(name, len(self.names))
            self.emit("LOAD_GLOBAL" if self.current else "LOAD_VAR", index)

    def store(self, name: str):
        table = self.current.names if self.current else self.names
        self.emit("STORE_VAR", table.setdefault(name, len(table)))

    def compile_program(self, body: list):
        """Основной код, HALT, затем тела функций."""
        functions = [n for n in body if isinstance(n, Function)]
        for node in functions:
            if node.name in self.function_ids:
                raise CompileError(f"функция {node.name!r} объявлена дважды")
            self.function_ids[node.name] = len(self.functions)
            info = FunctionInfo(node.name, len(node.params))
            for name in [*node.params, *local_names(node.body)]:
                info.names.setdefault(name, len(info.names))
            self.functions.append(info)
        for node in body:
            if not isinstance(node, Function):
                self.compile_stmt(node)
        self.emit("HALT")
        for node in functions:
            self.current = self.functions[self.function_ids[node.name]]
            self.current.address = len(self.code)
            for stmt in node.body:
                self.compile_stmt(stmt)
            self.const(0)          # возврат по умолчанию
            self.emit("RET")
            self.current = None

    def constant_value(self, node):
        """(True, значение), если поддерево состоит только из чисел."""
        if isinstance(node, Number):
            return True, node.value
        if isinstance(node, BinOp) and node.op in FOLD:
            ok_left, left = self.constant_value(node.left)
            ok_right, right = self.constant_value(node.right)
            if ok_left and ok_right:
                return True, FOLD[node.op](left, right)
        return False, None

    def compile_expr(self, node):
        if self.fold and isinstance(node, BinOp):
            ok, value = self.constant_value(node)
            if ok:
                self.const(value)
                return
        match node:
            case Number(value) | Bool(value) | String(value):
                self.const(value)
            case Variable(name):
                self.load(name)
            case UnaryOp(op, operand):
                self.compile_expr(operand)
                self.emit("UMINUS" if op == "-" else "NOT")
            case BinOp("&&" | "||" as op, left, right):
                self.compile_expr(left)
                jump = self.emit("JUMP_IF_FALSE_OR_POP" if op == "&&"
                                 else "JUMP_IF_TRUE_OR_POP")
                self.compile_expr(right)
                self.patch(jump)
            case BinOp(op, left, right):
                self.compile_expr(left)
                self.compile_expr(right)
                self.emit(BINARY[op])
            case Call(name, args):
                if name not in self.function_ids:
                    raise CompileError(f"неизвестная функция {name!r}")
                index = self.function_ids[name]
                expected = self.functions[index].nparams
                if len(args) != expected:
                    raise CompileError(f"{name!r}: ожидается аргументов "
                                       f"{expected}, передано {len(args)}")
                for arg in args:
                    self.compile_expr(arg)
                self.emit("CALL", index)
            case _:
                raise CompileError(f"неизвестный узел: {node!r}")

    def compile_body(self, body: list):
        for stmt in body:
            self.compile_stmt(stmt)

    def compile_stmt(self, node):
        match node:
            case Declare(name, type_name, expr):
                if expr is None:
                    self.const(DEFAULTS[type_name])
                else:
                    self.compile_expr(expr)
                self.store(name)
            case Assign(name, expr, op):
                if op == "=":
                    self.compile_expr(expr)
                else:
                    self.load(name)
                    self.compile_expr(expr)
                    self.emit("ADD" if op == "+=" else "SUB")
                self.store(name)
            case Print(args):
                for arg in args:
                    self.compile_expr(arg)
                self.emit("PRINT", None if len(args) == 1 else len(args))
            case ExprStmt(expr):
                self.compile_expr(expr)
                self.emit("POP")
            case Block(body):
                self.compile_body(body)
            case If(condition, then_body, else_body):
                self.compile_expr(condition)
                to_else = self.emit("JUMP_IF_FALSE")
                self.compile_body(then_body)
                to_end = self.emit("JUMP_FWD")
                self.patch(to_else)
                self.compile_body(else_body)
                self.patch(to_end)
            case While(condition, body):
                start = len(self.code)
                self.compile_expr(condition)
                to_end = self.emit("JUMP_IF_FALSE")
                self.compile_body(body)
                self.emit("LOOP", start)
                self.patch(to_end)
            case Return(expr):
                if self.current:
                    if expr is None:
                        self.const(0)
                    else:
                        self.compile_expr(expr)
                    self.emit("RET")
                else:                      # возврат в основной программе
                    if expr is not None:
                        self.compile_expr(expr)
                        self.emit("POP")
                    self.emit("HALT")
            case _:
                raise CompileError(f"неизвестный оператор: {node!r}")
