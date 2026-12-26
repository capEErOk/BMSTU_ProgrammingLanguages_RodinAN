"""Интерпретатор дерева (эталон семантики для проверки и замеров)."""
from ast_nodes import (Assign, BinOp, Block, Bool, Call, Declare, ExprStmt,
                       Function, If, Number, Print, Return, String, UnaryOp,
                       Variable, While)
from compiler import DEFAULTS, local_names
from vm import BINARY, show
from compiler import BINARY as NAMES


class _Return(Exception):
    def __init__(self, value):
        self.value = value


class Interpreter:
    def __init__(self, out=print):
        self.out = out
        self.globals: dict = {}
        self.functions: dict = {}

    def run(self, body: list):
        self.functions = {n.name: n for n in body if isinstance(n, Function)}
        try:
            for node in body:
                if not isinstance(node, Function):
                    self.execute(node, self.globals, set())
        except _Return:
            pass

    def evaluate(self, node, env, locals_):
        match node:
            case Number(value) | Bool(value) | String(value):
                return value
            case Variable(name):
                return env[name] if name in locals_ else self.lookup(env, name)
            case UnaryOp(op, operand):
                value = self.evaluate(operand, env, locals_)
                return -value if op == "-" else not value
            case BinOp(op, left, right):
                first = self.evaluate(left, env, locals_)
                if op == "&&":
                    return first and self.evaluate(right, env, locals_)
                if op == "||":
                    return first or self.evaluate(right, env, locals_)
                return BINARY[NAMES[op]](first, self.evaluate(right, env, locals_))
            case Call(name, args):
                func = self.functions[name]
                frame = dict(zip(func.params,
                                 [self.evaluate(a, env, locals_) for a in args]))
                own = set(func.params) | set(local_names(func.body))
                try:
                    for stmt in func.body:
                        self.execute(stmt, frame, own)
                except _Return as result:
                    return result.value
                return 0

    def lookup(self, env, name):
        return env[name] if env is self.globals else self.globals[name]

    def execute(self, node, env, locals_):
        match node:
            case Declare(name, type_name, expr):
                env[name] = (DEFAULTS[type_name] if expr is None
                             else self.evaluate(expr, env, locals_))
            case Assign(name, expr, op):
                value = self.evaluate(expr, env, locals_)
                if op == "+=":
                    value = env[name] + value
                elif op == "-=":
                    value = env[name] - value
                env[name] = value
            case Print(args):
                self.out(" ".join(show(self.evaluate(a, env, locals_))
                                  for a in args))
            case ExprStmt(expr):
                self.evaluate(expr, env, locals_)
            case Block(body):
                for stmt in body:
                    self.execute(stmt, env, locals_)
            case If(condition, then_body, else_body):
                branch = (then_body if self.evaluate(condition, env, locals_)
                          else else_body)
                for stmt in branch:
                    self.execute(stmt, env, locals_)
            case While(condition, body):
                while self.evaluate(condition, env, locals_):
                    for stmt in body:
                        self.execute(stmt, env, locals_)
            case Return(expr):
                raise _Return(0 if expr is None
                              else self.evaluate(expr, env, locals_))
