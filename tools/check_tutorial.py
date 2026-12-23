"""Checks the whole tutorial. Run it before pushing:  python tools/check_tutorial.py

It needs Python 3.11 or later and nothing else. It checks that
  - every task's solution passes its tests, and its starter code fails them, under the
    marking rules of both sites which use this tutorial (Python Sponge and Coder);
  - every example runs without an error;
  - programs follow the house style, and stay inside Edexcel's PLS unless the exercise
    is labelled "beyond PLS";
  - every item in the PLS is used in at least one example and at least one task;
  - no exercise that students may already have ticked has changed its id or file name.
"""
import ast
import contextlib
import io
import json
import math
import os
import re
import shutil
import sys
import tempfile
import time
import types

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEADINGS = ["# LIBRARY IMPORTS", "# CONSTANTS", "# GLOBAL VARIABLES", "# SUBPROGRAMS", "# MAIN"]
MAX_LINE = 100
MAX_STEPS = 200000

# what to type into the examples which ask for input
EXAMPLE_INPUTS = {
    "OIc03": "Ada", "vtacc03": "4\n7", "vtacc05": "Ada\n55", "suic01": "100", "suic03": "301",
    "msuic01": "Jack", "msuic03": "15", "smc01": "cat\ndog", "smc03": "fish", "smc06": "cat\nscatty dogs",
    "smc04": "cat\nscatty dogs", "vic01": "ab\nABC", "vic03": "x\n42", "vic05": "ab\nABC", "iuf2c01": "word",
    "ssc03": "chops", "sfc01": "Maths", "sfc03": "Ada\nLovelace\n4.5", "msm&fc01": "banana\na",
    "msm&fc03": "Ada\nLovelace", "swfudc03": "4\n6", "fpc03": "3\n2", "lagvc03": "Paris\nMilan",
    "awoacc03": "z", "maidoc03": "Y\n5", "ol01": "3", "ol02": "y\nn", "recc03": "Max",
    "fraw02": "Ann\nBob\nCy", "mfrw01": "Ann\nBob\nCy", "mfrw03": "Dee\n40",
}

BUILT_INS = {"print", "input", "int", "str", "float", "bool", "list", "range", "len", "chr", "ord", "round", "open"}
STRING_METHODS = {"find", "index", "isalpha", "isalnum", "isdigit", "replace", "split", "strip", "upper",
                  "lower", "isupper", "islower", "format"}
LIST_METHODS = {"append", "insert"}
FILE_METHODS = {"readline", "readlines", "write", "writelines", "close"}
TURTLE_METHODS = {"back", "forward", "hideturtle", "left", "right", "showturtle", "speed", "home", "reset",
                  "setheading", "setposition", "begin_fill", "end_fill", "fillcolor", "pencolor", "pendown",
                  "pensize", "penup", "circle", "setup"}
LIBRARY = {"random": {"randint", "random"}, "math": {"ceil", "floor", "sqrt", "pi"}, "time": {"sleep"},
           "turtle": {"Turtle", "Screen", "done", "mode"}}

# everything in the PLS that must be met in an example and in a task
REQUIRED = (
    {f"{name}()" for name in BUILT_INS - {"open"}}
    | {f".{name}()" for name in STRING_METHODS | LIST_METHODS | FILE_METHODS | TURTLE_METHODS}
    | {f"{lib}.{name}" for lib, names in LIBRARY.items() for name in names}
    | {'open "r"', 'open "w"', 'open "a"', "for line in file", "for item in list", "for character in string",
       "constant", "del", "if", "elif", "else", "nested if", "while", "for in range", "nested for",
       "range 1 argument", "range 2 arguments", "range 3 arguments", "range negative step",
       "procedure", "function", "parameters", "no parameters", "local variables", "return",
       "1D index", "2D index", "slice", "string index", "empty list", "line continuation",
       "find with start", "strip with character", "string * n", "concatenation", "circle with extent",
       "format <", "format >", "format ^", "format +", "format width", "format precision",
       "format s", "format d", "format f"}
    | set("+ - * / // % ** == != > >= < <= and or not".split())
)

problems = []


def problem(where, message):
    problems.append(f"{where}: {message}")


# ---------------------------------------------------------------- a stand-in turtle

class Drawing:
    def __init__(self):
        self.clear()

    def clear(self):
        self.mode, self.items = "standard", []


drawing = Drawing()


class FakeTurtle:
    """Enough of turtle to reduce a drawing to its lines and fills."""

    def __init__(self):
        self._start()

    def _start(self):
        self.x = self.y = 0.0
        self.angle = 90.0 if drawing.mode == "logo" else 0.0
        self.down, self.pen, self.fill, self.size, self.path = True, "black", "black", 1, None

    def _go(self, x, y):
        if self.down and (abs(x - self.x) > 1e-9 or abs(y - self.y) > 1e-9):
            drawing.items.append(("line", round(self.x, 1) + 0.0, round(self.y, 1) + 0.0,
                                  round(x, 1) + 0.0, round(y, 1) + 0.0, self.pen, self.size))
        self.x, self.y = x, y
        if self.path is not None:
            self.path.append((round(x, 1) + 0.0, round(y, 1) + 0.0))

    def forward(self, steps):
        self._go(self.x + steps * math.cos(math.radians(self.angle)),
                 self.y + steps * math.sin(math.radians(self.angle)))

    def back(self, steps):
        self.forward(-steps)

    def left(self, degrees):
        self.angle += degrees

    def right(self, degrees):
        self.angle -= degrees

    def setheading(self, degrees):
        self.angle = 90 - degrees if drawing.mode == "logo" else degrees

    def setposition(self, x, y):
        self._go(x, y)

    def home(self):
        self._go(0, 0)
        self.setheading(0)

    def circle(self, radius, extent=360):
        # Python Sponge can't draw a circle with a negative radius
        assert radius > 0, "circle() needs a positive radius"
        for _ in range(36):
            self.left(extent / 72)
            self.forward(2 * radius * math.sin(math.radians(extent / 72)))
            self.left(extent / 72)

    def reset(self):
        drawing.items.clear()
        self._start()

    def begin_fill(self):
        self.path = [(round(self.x, 1), round(self.y, 1))]

    def end_fill(self):
        drawing.items.append(("fill", tuple(self.path), self.fill))
        self.path = None

    def fillcolor(self, colour):
        assert isinstance(colour, str)
        self.fill = colour

    def pencolor(self, colour):
        assert isinstance(colour, str)
        self.pen = colour

    def pensize(self, width):
        self.size = width

    def penup(self):
        self.down = False

    def pendown(self):
        self.down = True

    def speed(self, value):
        assert value in range(11) or value in ("fastest", "fast", "normal", "slow", "slowest")

    def hideturtle(self):
        pass

    def showturtle(self):
        pass


class FakeScreen:
    def setup(self, width, height):
        drawing.items.append(("window", width, height))


def fake_turtle_module():
    module = types.ModuleType("turtle")

    def mode(name):
        assert name in ("standard", "logo")
        drawing.clear()
        drawing.mode = name

    module.Turtle, module.Screen, module.mode, module.done = FakeTurtle, FakeScreen, mode, lambda: None
    return module


# ---------------------------------------------------------------- running a program

class TooManyInputs(Exception):
    pass


class TooLong(Exception):
    pass


class Result:
    def __init__(self):
        self.output, self.error, self.files, self.drawing, self.scope = "", None, {}, [], {}
        self.type_changes = []


def run(code, inputs, files, statements=()):
    """Run a program in an empty folder holding its files, as both sites do."""
    result = Result()
    queue = inputs.split("\n") if inputs else []
    out = io.StringIO()
    seen, steps = {}, [0]
    loop_names = set()
    with contextlib.suppress(SyntaxError):
        for node in ast.walk(ast.parse(code)):
            if isinstance(node, ast.For):
                loop_names |= {n.id for n in ast.walk(node.target) if isinstance(n, ast.Name)}

    def fake_input(prompt=""):
        out.write(str(prompt))
        if not queue:
            raise TooManyInputs("asked for more inputs than the test gives")
        return queue.pop(0)

    def watch(frame, event, arg):
        if frame.f_code.co_filename != "<program>":
            return None
        steps[0] += 1
        if steps[0] > MAX_STEPS:
            raise TooLong("still running after many steps")
        for name, value in frame.f_locals.items():
            if name.startswith("__") or name in loop_names or callable(value) or isinstance(value, types.ModuleType):
                continue
            first = seen.setdefault((frame.f_code.co_name, name), type(value))
            if type(value) is not first:
                result.type_changes.append(f"{name} changes from {first.__name__} to {type(value).__name__}")
                seen[(frame.f_code.co_name, name)] = type(value)
        return watch

    drawing.clear()
    folder, home, sleep = tempfile.mkdtemp(), os.getcwd(), time.sleep
    real_turtle = sys.modules.get("turtle")
    sys.modules["turtle"], time.sleep = fake_turtle_module(), lambda seconds: None
    scope = {"input": fake_input, "__name__": "__main__"}
    os.chdir(folder)
    try:
        for name, text in files.items():
            # Python Sponge adds a space to the end of every file that it mounts
            with open(name, "w", encoding="utf-8", newline="") as file:
                file.write(text + " ")
        try:
            with contextlib.redirect_stdout(out):
                program = compile(code, "<program>", "exec")
                sys.settrace(watch)
                try:
                    exec(program, scope)
                finally:
                    sys.settrace(None)
        except Exception as error:
            result.error = f"{type(error).__name__}: {error}"
        if not result.error and queue and queue != [""]:
            result.error = "not all of the test's inputs were used"
        result.output = out.getvalue()
        result.drawing = list(drawing.items)
        for name in os.listdir("."):
            with open(name, encoding="utf-8") as file:
                result.files[name] = file.read()
        result.statements = {}
        for statement in statements:
            try:
                result.statements[statement] = str(eval(statement, scope))
            except Exception as error:
                result.statements[statement] = f"__ERR__:{error}"
    finally:
        os.chdir(home)
        time.sleep = sleep
        if real_turtle:
            sys.modules["turtle"] = real_turtle
        else:
            del sys.modules["turtle"]
        for value in scope.values():
            if isinstance(value, io.IOBase):
                value.close()
        shutil.rmtree(folder, ignore_errors=True)
    return result


# ---------------------------------------------------------------- marking, as each site does it

def sponge_text(wanted, text):
    pattern = re.escape(wanted).replace("\\\n", r"\n").replace(r"\.\*", ".*") + r"\n*$"
    return bool(re.match(pattern, text))


def coder_text(wanted, text):
    pattern = "".join(r"[\s\S]*?" if part == ".*" else re.escape(part) for part in re.split(r"(\.\*)", wanted))
    return bool(re.search(pattern + r"\n*\Z", text.rstrip("\n") + "\n"))


def mark(test, code, result, solution):
    """The marks given by Python Sponge and by Coder."""
    wanted = test["out"]
    if isinstance(wanted, str):
        return not result.error and sponge_text(wanted, result.output), coder_text(wanted, result.output)
    marks = [not result.error, True]
    for need in wanted:
        kind, pattern = need.get("typ", "+"), need.get("pattern", "")
        if kind == "t":
            good = bool(result.drawing) and result.drawing == solution.drawing
            marks = [marks[0] and good, marks[1] and good]
            continue
        source = {"c": code, "f": result.files.get(need.get("filename")),
                  "s": result.statements.get(need.get("statement"))}.get(kind[0], result.output)
        for site, flags in enumerate((re.DOTALL, 0)):
            if source is None or source.startswith("__ERR__:"):
                marks[site] = False
                continue
            # JavaScript's $ is the very end of the text, which is \Z in Python
            regex = pattern if site == 0 else re.sub(r"(?<!\\)\$", r"\\Z", pattern)
            found = bool(re.search(regex, source, flags))
            marks[site] = marks[site] and (found if "+" in kind else not found)
    return tuple(marks)


def lint_tests(where, tests):
    for test in tests:
        if set(test) - {"in", "out"}:
            problem(where, f"unexpected test settings {set(test) - {'in', 'out'}}")
        if not isinstance(test["out"], list):
            continue
        for need in test["out"]:
            if need.get("typ", "+") not in ("+", "-", "c+", "c-", "f+", "f-", "s+", "s-", "t"):
                problem(where, f"unknown test type {need['typ']}")
            if "p" in need.get("ignore", "") or "regex" in need:
                problem(where, "the two sites treat ignore: p and regex differently")
        if any(need.get("typ") == "t" for need in test["out"]) and len(test["out"]) > 1:
            problem(where, "Python Sponge only looks at a turtle requirement if there is one")


# ---------------------------------------------------------------- what a program uses

def features(code):
    """The PLS items in a program, and the things in it which are not in the PLS."""
    tree = ast.parse(code)
    used, outside = set(), set()
    defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
    imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    files, lists, strings = set(), set(), set()
    layouts = [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            name, value = node.targets[0].id, node.value
            if isinstance(value, ast.List) or (isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id == "list"):
                lists.add(name)
            if isinstance(value, ast.Constant) and isinstance(value.value, str):
                strings.add(name)
            if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id == "open":
                files.add(name)
            if name.isupper():
                used.add("constant")

    operators = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.FloorDiv: "//", ast.Mod: "%", ast.Pow: "**",
                 ast.Eq: "==", ast.NotEq: "!=", ast.Gt: ">", ast.GtE: ">=", ast.Lt: "<", ast.LtE: "<=",
                 ast.And: "and", ast.Or: "or", ast.Not: "not"}

    def is_text(n):
        return (isinstance(n, ast.Constant) and isinstance(n.value, str)) or (isinstance(n, ast.Name) and n.id in strings) \
            or (isinstance(n, ast.Subscript) and is_text(n.value)) or (isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add) and is_text(n.left)) \
            or (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("str", "input", "chr"))

    allowed = (ast.Module, ast.Import, ast.alias, ast.Assign, ast.Expr, ast.Name, ast.Constant, ast.Load, ast.Store,
               ast.Del, ast.Call, ast.Attribute, ast.BinOp, ast.UnaryOp, ast.USub, ast.UAdd, ast.BoolOp, ast.Compare,
               ast.If, ast.While, ast.For, ast.FunctionDef, ast.arguments, ast.arg, ast.Return, ast.List,
               ast.Subscript, ast.Slice, ast.Delete) + tuple(operators)
    names = {ast.AugAssign: "+=", ast.Break: "break", ast.In: "in", ast.keyword: "keyword argument", ast.JoinedStr: "f-string"}
    for node in ast.walk(tree):
        if not isinstance(node, allowed):
            outside.add(names.get(type(node), type(node).__name__))
        if type(node) in operators:
            used.add(operators[type(node)])
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Mult) and (is_text(node.left) or is_text(node.right)):
                used.add("string * n")
            if isinstance(node.op, ast.Add) and (is_text(node.left) or is_text(node.right)):
                used.add("concatenation")
        elif isinstance(node, ast.If):
            used.add("if")
            nested = [n for child in node.body for n in ast.walk(child)]
            if node.orelse:
                is_elif = len(node.orelse) == 1 and isinstance(node.orelse[0], ast.If) and node.orelse[0].col_offset == node.col_offset
                used.add("elif" if is_elif else "else")
                if not is_elif:
                    nested += [n for child in node.orelse for n in ast.walk(child)]
            if any(isinstance(n, ast.If) for n in nested):
                used.add("nested if")
        elif isinstance(node, ast.While):
            used.add("while")
            if isinstance(node.test, ast.Constant):
                outside.add("while True")
        elif isinstance(node, ast.For):
            over = node.iter
            if any(isinstance(n, ast.For) for child in node.body for n in ast.walk(child)):
                used.add("nested for")
            if isinstance(over, ast.Call) and isinstance(over.func, ast.Name) and over.func.id == "range":
                used.add("for in range")
                used.add(f"range {len(over.args)} argument" + "s" * (len(over.args) > 1))
                if len(over.args) == 3 and isinstance(over.args[2], ast.UnaryOp):
                    used.add("range negative step")
            elif isinstance(over, ast.Name):
                used.add("for line in file" if over.id in files else "for item in list" if over.id in lists else "for character in string")
        elif isinstance(node, ast.FunctionDef):
            used.add("parameters" if node.args.args else "no parameters")
            used.add("function" if any(isinstance(n, ast.Return) for n in ast.walk(node)) else "procedure")
            if any(isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) for n in node.body):
                used.add("local variables")
        elif isinstance(node, ast.Return):
            used.add("return")
        elif isinstance(node, ast.Delete):
            used.add("del")
        elif isinstance(node, ast.List) and not node.elts:
            used.add("empty list")
        elif isinstance(node, ast.Subscript):
            index = node.slice
            if isinstance(index, ast.Slice):
                used.add("slice")
                if index.step:
                    outside.add("slice with a step")
                parts = [index.lower, index.upper]
            else:
                parts = [index]
                used.add("2D index" if isinstance(node.value, ast.Subscript) else "string index" if is_text(node.value) else "1D index")
            if any(isinstance(p, ast.UnaryOp) and isinstance(p.op, ast.USub) for p in parts):
                outside.add("negative index")
        elif isinstance(node, ast.Call):
            func, count = node.func, len(node.args)
            if isinstance(func, ast.Name) and func.id not in defined:
                used.add(f"{func.id}()")
                if func.id not in BUILT_INS:
                    outside.add(f"{func.id}()")
                if func.id == "open":
                    used.add(f'open "{node.args[1].value}"')
                if func.id == "list" and not node.args:
                    used.add("empty list")
            elif isinstance(func, ast.Attribute) and not (isinstance(func.value, ast.Name) and func.value.id in imported):
                used.add(f".{func.attr}()")
                if func.attr not in STRING_METHODS | LIST_METHODS | FILE_METHODS | TURTLE_METHODS:
                    outside.add(f".{func.attr}()")
                if func.attr == "find" and count > 1:
                    used.add("find with start")
                if func.attr == "strip" and count:
                    used.add("strip with character")
                if func.attr == "circle" and count > 1:
                    used.add("circle with extent")
                if func.attr == "replace" and count > 2:
                    outside.add("replace with a count")
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id in imported:
            used.add(f"{node.value.id}.{node.attr}")
            if node.attr not in LIBRARY.get(node.value.id, ()):
                outside.add(f"{node.value.id}.{node.attr}")
    for layout in layouts:
        if ".format()" not in used:
            break
        for index, spec in re.findall(r"\{(\w*)(?::([^{}]*))?\}", layout):
            if index:
                outside.add("numbered placeholder")
            parts = re.fullmatch(r"([<>^]?)([+]?)(\d*)(\.\d+)?([sdf]?)", spec)
            if not parts:
                outside.add(f"format {spec}")
                continue
            align, sign, width, precision, kind = parts.groups()
            used |= {f"format {x}" for x in (align, sign, kind) if x}
            if width:
                used.add("format width")
            if precision:
                used.add("format precision")
    if re.search(r"\\\n", code) or re.search(r"(,|\band|\bor)\n", code):
        used.add("line continuation")
    return used, outside


# ---------------------------------------------------------------- house style

def check_headings(where, code):
    found = [line for line in code.split("\n") if line in HEADINGS]
    if found != [h for h in HEADINGS if h in found]:
        problem(where, f"headings repeated or out of order: {found}")
    if "# MAIN" not in found:
        problem(where, "no # MAIN heading")
    for line in code.split("\n"):
        if re.fullmatch(r"# [A-Z ]+", line) and line not in HEADINGS:
            problem(where, f"unknown heading {line}")
        if line != line.rstrip() or "\t" in line:
            problem(where, f"tab or trailing space: {line!r}")
        if len(line) > MAX_LINE:
            problem(where, f"line longer than {MAX_LINE}: {line}")
    if not code.endswith("\n") or code.endswith("\n\n"):
        problem(where, "should end with one new line")


def check_style(where, code):
    """The house style, for a program which is known to be valid Python."""
    lines = code.split("\n")
    tree = ast.parse(code)
    at = {h: lines.index(h) + 1 for h in HEADINGS if h in lines}
    fresh = {"open", "Turtle", "Screen"}

    def section(node):
        before = [h for h, n in at.items() if n < node.lineno]
        return before[-1] if before else None

    def creates_object(value):
        func = getattr(value, "func", None)
        return getattr(func, "id", getattr(func, "attr", None)) in fresh

    def names_assigned(nodes):
        for top in nodes:
            for node in ast.walk(top):
                if isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            yield target.id, node

    for heading, line in at.items():
        rest = [n for n in tree.body if section(n) == heading]
        if not rest:
            problem(where, f"nothing under {heading}")
        if line > 1 and lines[line - 2] != "":
            problem(where, f"no blank line before {heading}")
    variables, constants = set(), set()
    for node in tree.body:
        place = section(node)
        if place != "# MAIN":
            wanted = {"# LIBRARY IMPORTS": ast.Import, "# SUBPROGRAMS": ast.FunctionDef}.get(place, ast.Assign)
            if not isinstance(node, wanted):
                problem(where, f"line {node.lineno} is in the wrong section")
            elif wanted is ast.Assign:
                name = node.targets[0].id
                (constants if place == "# CONSTANTS" else variables).add(name)
                if name.isupper() != (place == "# CONSTANTS"):
                    problem(where, f"{name} is in the wrong section")
        elif isinstance(node, (ast.Import, ast.FunctionDef)):
            problem(where, f"line {node.lineno} is in the wrong section")
    main = [n for n in tree.body if section(n) == "# MAIN"]
    for name, node in names_assigned(main):
        if name not in variables and not creates_object(node.value):
            problem(where, f"{name} is not initialised under # GLOBAL VARIABLES")
        if name in constants:
            problem(where, f"the constant {name} is changed")
    used = {n.id for top in main for n in ast.walk(top) if isinstance(n, ast.Name)}
    for name in variables - used:
        problem(where, f"the global variable {name} is never used")
    all_used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    for name in constants - all_used:
        problem(where, f"the constant {name} is never used")
    for node in ast.walk(tree):
        name = node.id if isinstance(node, ast.Name) else node.arg if isinstance(node, ast.arg) else getattr(node, "name", None)
        if isinstance(name, str) and not re.fullmatch(r"[a-z][a-z0-9]*(_[a-z0-9]+)*|[A-Z][A-Z0-9]*(_[A-Z0-9]+)*", name):
            problem(where, f"{name} is not snake_case")
        if isinstance(node, ast.Compare) and any(isinstance(c, ast.Constant) and isinstance(c.value, bool) for c in node.comparators):
            problem(where, "compares with True or False")

    for function in [n for n in tree.body if isinstance(n, ast.FunctionDef)]:
        parameters = {a.arg for a in function.args.args}
        for name in parameters:
            if not name.startswith("p_"):
                problem(where, f"parameter {name} should start p_")
        start = lines[function.lineno:function.end_lineno]
        leading = set()
        if "    # local variables" in start:
            if start[0] != "    # local variables":
                problem(where, f"{function.name}: local variables should come first")
            for node in function.body:
                gap = lines[node.lineno - 2].strip() == "" if node is not function.body[0] else False
                if gap or not isinstance(node, ast.Assign) or not isinstance(node.targets[0], ast.Name):
                    break
                leading.add(node.targets[0].id)
        loops = {n.target.id for n in ast.walk(function) if isinstance(n, ast.For)}
        for name, node in names_assigned([function]):
            if name not in leading and not creates_object(node.value):
                problem(where, f"{function.name}: {name} is not initialised under # local variables")
        own = parameters | leading | loops | {n for n, v in names_assigned([function]) if creates_object(v.value)}
        for node in ast.walk(function):
            if isinstance(node, ast.Name) and node.id in variables and node.id not in own:
                problem(where, f"{function.name} uses the global variable {node.id}")
    for line in lines:
        indent = len(line) - len(line.lstrip())
        if indent % 4 and not re.match(r" +[\[\"(]", line):
            problem(where, f"not indented in fours: {line!r}")
        if "'" in re.sub(r'"[^"]*"', "", line.split("#")[0]):
            problem(where, f"single quotes: {line.strip()}")


def check_guide(where, text, title, number, kind, beyond):
    lines = text.split("\n")
    if lines[:2] != [f"# {title}", f"## Exercise {number} ({kind})"]:
        problem(where, f"guide headings are {lines[:2]}")
    if text.count("```") % 2:
        problem(where, "code fence not closed")
    prose = re.sub(r"```.*?```", "", text, flags=re.S)
    for line in prose.split("\n"):
        if re.match(r"\s*([-*]|\d+\.) ", line):
            problem(where, f"Coder can't show lists: {line[:50]}")
        if line.count("`") % 2 or line.count("**") % 2 and "`**`" not in line and "** " not in line:
            problem(where, f"unmatched marks: {line[:60]}")
    if re.search(r"\b(button|to the left|to the right of|&gt;|&lt;|stationary)\b", prose, re.I):
        problem(where, "mentions a button or position, or has a known typo")
    if beyond != ("> **Beyond the PLS:**" in text):
        problem(where, "beyond PLS label and note don't agree")


# ---------------------------------------------------------------- the whole tutorial

def read(path):
    with open(path, encoding="utf-8", newline="") as file:
        return file.read().replace("\r\n", "\n")


def main():
    with open(os.path.join(ROOT, "tools", "published_ids.json"), encoding="utf-8") as file:
        published = json.load(file)
    book = json.loads(read(os.path.join(ROOT, "book.json")))
    seen, named, example_uses, task_uses, tasks, examples = {}, set(), {}, {}, 0, 0

    for part in book["children"]:
        folder = part["bookLink"].split("/")[1]
        section = json.loads(read(os.path.join(ROOT, folder, "book.json")))
        named.add(f"{folder}/book.json")
        for number, item in enumerate(section["children"], 1):
            where = f"{folder} {item['id']}"
            py, guide = (item[key].removeprefix("./") for key in ("py", "guide"))
            named |= {f"{folder}/{py}", f"{folder}/{guide}"}
            if item["id"] in seen:
                problem(where, "id used twice")
            seen[item["id"]] = py
            kind = "task" if "tests" in item else "example"
            beyond = "beyond PLS" in item["name"]
            if item["name"] != f"Ex. {number} ({kind}{', beyond PLS' if beyond else ''})":
                problem(where, f"name is {item['name']}")
            check_guide(where, read(os.path.join(ROOT, folder, guide)), section["name"], number, kind, beyond)
            files = {}
            for extra in item.get("additionalFiles", []):
                # Python Sponge only looks for these at the top of the tutorial
                named.add(extra["filename"])
                path = os.path.join(ROOT, extra["filename"])
                if not os.path.exists(path):
                    problem(where, f"{extra['filename']} is not at the top of the tutorial")
                    continue
                text = read(path)
                if extra["filename"].endswith("_sol.py"):
                    if extra["visible"]:
                        problem(where, "the solution is visible")
                else:
                    files[extra["filename"]] = text
                    if text.endswith("\n"):
                        problem(where, f"{extra['filename']} ends with a new line")

            code = read(os.path.join(ROOT, folder, py))
            check_headings(where + " " + py, code)
            if kind == "example":
                examples += 1
                result = run(code, EXAMPLE_INPUTS.get(item["id"], ""), files)
                if result.error:
                    problem(where, f"example fails: {result.error}")
                final = code
            else:
                tasks += 1
                solution_file = item["sol"]["file"]
                if item["sol"].get("showSolution") is not False:
                    problem(where, "showSolution should be false")
                draws = os.path.exists(os.path.join(ROOT, solution_file))
                named.add(solution_file if draws else f"{folder}/{solution_file}")
                final = read(os.path.join(ROOT, "" if draws else folder, solution_file))
                check_headings(where + " " + solution_file, final)
                lint_tests(where, item["tests"])
                starter_passes = [True, True]
                for case, test in enumerate(item["tests"], 1):
                    statements = [n["statement"] for n in test["out"] if "statement" in n] if isinstance(test["out"], list) else []
                    result = run(final, test["in"], files, statements)
                    marks = mark(test, final, result, result)
                    if result.error or not all(marks):
                        problem(where, f"solution fails case {case} (Python Sponge {marks[0]}, Coder {marks[1]}, "
                                       f"error {result.error}); output was {result.output[-200:]!r}")
                    attempt = run(code, test["in"], files, statements)
                    starter_passes = [a and b for a, b in zip(starter_passes, mark(test, code, attempt, result))]
                if any(starter_passes):
                    problem(where, "the starter code already passes")
            for change in dict.fromkeys(result.type_changes):
                problem(where, change)
            check_style(where, final)
            used, outside = features(final)
            if bool(outside) != beyond and not (beyond and "PLS way" in read(os.path.join(ROOT, folder, guide))):
                problem(where, f"beyond the PLS: {sorted(outside)}" if outside else "labelled beyond the PLS but isn't")
            if not beyond:
                for feature in used:
                    (example_uses if kind == "example" else task_uses).setdefault(feature, item["id"])

    for name, py in published.items():
        if seen.get(name) != py:
            problem(name, f"was published with {py} but is now {seen.get(name)}")
    for missing in sorted(REQUIRED - set(example_uses)):
        problem("PLS coverage", f"no example uses {missing}")
    for missing in sorted(REQUIRED - set(task_uses)):
        problem("PLS coverage", f"no task uses {missing}")
    for folder, _, names in os.walk(ROOT):
        relative = os.path.relpath(folder, ROOT).replace("\\", "/")
        if relative.split("/")[0] in (".git", ".github", "tools"):
            continue
        for name in names:
            path = name if relative == "." else f"{relative}/{name}"
            if path not in named and path not in ("book.json", "LICENSE", "README.md", ".gitattributes", ".gitignore"):
                problem(path, "is not used by any exercise")

    print(f"{len(book['children'])} sections, {examples} examples, {tasks} tasks")
    for line in problems:
        print(" ", line)
    print("all good" if not problems else f"{len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
