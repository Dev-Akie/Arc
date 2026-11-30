# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class IRType:
    name: str
    element: "IRType | None" = None

    @property
    def is_array(self) -> bool:
        return self.element is not None

    def display(self) -> str:
        return f"{self.element.display()}[]" if self.element else self.name


IR_INT = IRType("int")
IR_FLOAT = IRType("float")
IR_BOOL = IRType("bool")
IR_STRING = IRType("string")
IR_CHAR = IRType("char")
IR_VOID = IRType("void")
IR_UNKNOWN = IRType("unknown")


def ir_array(element: IRType) -> IRType:
    return IRType("array", element)


@dataclass(frozen=True)
class IRValue:
    id: str
    type: IRType
    name: str | None = None


@dataclass
class IRInstruction:
    opcode: str
    result: IRValue | None
    operands: tuple[IRValue, ...] = ()
    attributes: dict[str, object] = field(default_factory=dict)

    def render(self) -> str:
        result = f"{self.result.id} = " if self.result else ""
        if self.opcode == "const":
            value = self.attributes.get("value")
            if self.result and self.result.type == IR_STRING:
                value = repr(value)
            return f"{result}const {self.result.type.display() if self.result else 'unknown'} {value}"
        if self.opcode == "load":
            return f"{result}load {self.attributes.get('slot')}"
        if self.opcode == "store":
            return f"store {self.attributes.get('slot')}, {self.operands[0].id}"
        if self.opcode in {"unary", "binary", "short_circuit"}:
            operator = self.attributes.get("operator")
            operands = ", ".join(value.id for value in self.operands)
            return f"{result}{self.opcode} {operator} ({operands})"
        if self.opcode == "call":
            name = self.attributes.get("name")
            arguments = ", ".join(value.id for value in self.operands)
            return f"{result}call {name}({arguments}) -> {self.attributes.get('return_type', 'void')}"
        if self.opcode == "convert":
            return f"{result}convert {self.operands[0].id} -> {self.attributes.get('target_type')}"
        if self.opcode == "array_make":
            operands = ", ".join(value.id for value in self.operands)
            return f"{result}array_make [{operands}]"
        if self.opcode == "index_load":
            return f"{result}index_load {self.operands[0].id}[{self.operands[1].id}]"
        if self.opcode == "member_length":
            return f"{result}member_length {self.operands[0].id}"
        if self.opcode == "repeat_step":
            return f"{result}repeat_step {self.operands[0].id}, {self.operands[1].id}"
        if self.opcode == "repeat_condition":
            operands = ", ".join(value.id for value in self.operands)
            return f"{result}repeat_condition ({operands})"
        return f"{result}{self.opcode}"


@dataclass
class IRTerminator:
    kind: str
    values: tuple[IRValue, ...] = ()
    targets: tuple[str, ...] = ()

    def render(self) -> str:
        if self.kind == "return":
            return "return" + (f" {self.values[0].id}" if self.values else "")
        if self.kind == "jump":
            return f"jump {self.targets[0]}"
        if self.kind == "branch":
            return f"branch {self.values[0].id}, {self.targets[0]}, {self.targets[1]}"
        return self.kind


@dataclass
class IRBlock:
    label: str
    instructions: list[IRInstruction] = field(default_factory=list)
    terminator: IRTerminator | None = None

    def render(self) -> list[str]:
        lines = [f"{self.label}:"]
        lines.extend(f"  {instruction.render()}" for instruction in self.instructions)
        if self.terminator:
            lines.append(f"  {self.terminator.render()}")
        return lines


@dataclass
class IRFunction:
    name: str
    parameters: tuple[IRValue, ...]
    return_type: IRType
    slots: dict[str, IRType]
    blocks: list[IRBlock]

    def render(self) -> list[str]:
        parameters = ", ".join(
            f"{value.name or value.id}: {value.type.display()}" for value in self.parameters
        )
        lines = [f"fn {self.name}({parameters}) -> {self.return_type.display()} {{"]
        for block in self.blocks:
            lines.extend(f"  {line}" for line in block.render())
        lines.append("}")
        return lines


@dataclass
class IRModule:
    functions: list[IRFunction]
    version: str = "arc-ir-v1"

    def render(self) -> str:
        lines = [f"module {self.version}"]
        for function in self.functions:
            lines.extend(function.render())
        return "\n".join(lines) + "\n"


class IRVerificationError(Exception):
    pass


class IRVerifier:
    @staticmethod
    def assert_valid(module: IRModule) -> None:
        signatures: dict[str, tuple[tuple[IRType, ...], IRType]] = {}
        for function in module.functions:
            if function.name in signatures:
                raise IRVerificationError(f"duplicate function `{function.name}`")
            signatures[function.name] = (tuple(value.type for value in function.parameters), function.return_type)

        for function in module.functions:
            IRVerifier._verify_function(function, signatures)

    @staticmethod
    def _verify_function(function: IRFunction, signatures: dict[str, tuple[tuple[IRType, ...], IRType]]) -> None:
        if not function.blocks:
            raise IRVerificationError(f"function `{function.name}` has no basic blocks")
        labels = [block.label for block in function.blocks]
        if len(labels) != len(set(labels)):
            raise IRVerificationError(f"function `{function.name}` has duplicate basic-block labels")
        if labels[0] != "entry":
            raise IRVerificationError(f"function `{function.name}` must start with an `entry` block")
        if len(function.parameters) != len(set(value.id for value in function.parameters)):
            raise IRVerificationError(f"function `{function.name}` has duplicate parameter values")
        if any(name == "" for name in function.slots):
            raise IRVerificationError(f"function `{function.name}` has an empty local slot name")

        IRVerifier._verify_reachability(function, labels)

        defined = {value.id: value.type for value in function.parameters}
        for block in function.blocks:
            if block.terminator is None:
                raise IRVerificationError(f"function `{function.name}` block `{block.label}` has no terminator")
            for instruction in block.instructions:
                for operand in instruction.operands:
                    if operand.id not in defined:
                        raise IRVerificationError(f"block `{block.label}` uses undefined value `{operand.id}`")
                IRVerifier._verify_instruction(function, instruction, signatures, defined, block.label)
                if instruction.result is not None:
                    if instruction.result.id in defined:
                        raise IRVerificationError(f"value `{instruction.result.id}` is defined more than once")
                    defined[instruction.result.id] = instruction.result.type
            IRVerifier._verify_terminator(function, block, labels, defined)

    @staticmethod
    def _verify_instruction(function, instruction, signatures, defined, block_label) -> None:
        opcode = instruction.opcode
        result = instruction.result
        operands = instruction.operands
        if opcode == "const":
            if result is None or operands:
                raise IRVerificationError(f"invalid const in block `{block_label}`")
            return
        if opcode == "load":
            slot = instruction.attributes.get("slot")
            if result is None or slot not in function.slots or operands:
                raise IRVerificationError(f"invalid load of slot `{slot}`")
            if result.type != function.slots[slot]:
                raise IRVerificationError(f"load type does not match slot `{slot}`")
            return
        if opcode == "store":
            slot = instruction.attributes.get("slot")
            if len(operands) != 1 or slot not in function.slots or result is not None:
                raise IRVerificationError(f"invalid store of slot `{slot}`")
            if operands[0].type != function.slots[slot]:
                raise IRVerificationError(f"store type does not match slot `{slot}`")
            return
        if opcode == "const":
            return
        if opcode == "unary":
            if result is None or len(operands) != 1:
                raise IRVerificationError("unary instruction shape is invalid")
            operator = instruction.attributes.get("operator")
            expected = IR_BOOL if operator == "!" else operands[0].type
            if result.type != expected:
                raise IRVerificationError("unary result type is invalid")
            return
        if opcode in {"binary", "short_circuit"}:
            if result is None or len(operands) != 2:
                raise IRVerificationError(f"{opcode} instruction shape is invalid")
            operator = instruction.attributes.get("operator")
            if opcode == "short_circuit":
                if operands[0].type != IR_BOOL or operands[1].type != IR_BOOL or result.type != IR_BOOL:
                    raise IRVerificationError("short-circuit operands and result must be bool")
                return
            if operator in {"&&", "||", "and", "or", "==", "!=", "<", "<=", ">", ">="}:
                if operands[0].type != operands[1].type or result.type != IR_BOOL:
                    raise IRVerificationError("comparison/logical binary types are invalid")
            elif operator == "+" and operands[0].type == IR_STRING and operands[1].type == IR_STRING:
                if result.type != IR_STRING:
                    raise IRVerificationError("string addition must return string")
            elif operands[0].type != operands[1].type or result.type != operands[0].type:
                raise IRVerificationError("arithmetic binary types are invalid")
            return
        if opcode == "call":
            name = instruction.attributes.get("name")
            return_name = instruction.attributes.get("return_type")
            if name == "print":
                if len(operands) != 1 or result is not None or return_name != "void":
                    raise IRVerificationError("print call signature is invalid")
                return
            if name == "input":
                if len(operands) not in {0, 1} or (operands and operands[0].type != IR_STRING):
                    raise IRVerificationError("input call signature is invalid")
                if result is None or result.type != IR_STRING or return_name != "string":
                    raise IRVerificationError("input result type is invalid")
                return
            if name not in signatures:
                raise IRVerificationError(f"call references unknown function `{name}`")
            parameter_types, return_type = signatures[name]
            if tuple(value.type for value in operands) != parameter_types:
                raise IRVerificationError(f"call argument types for `{name}` are invalid")
            if return_type == IR_VOID:
                if result is not None:
                    raise IRVerificationError(f"void call `{name}` cannot define a result")
            elif result is None or result.type != return_type:
                raise IRVerificationError(f"call result type for `{name}` is invalid")
            if return_name != return_type.display():
                raise IRVerificationError(f"call return metadata for `{name}` is invalid")
            return
        if opcode == "convert":
            if result is None or len(operands) != 1:
                raise IRVerificationError("conversion instruction shape is invalid")
            if result.type.display() != instruction.attributes.get("target_type"):
                raise IRVerificationError("conversion result metadata is invalid")
            return
        if opcode == "array_make":
            if result is None or not result.type.is_array:
                raise IRVerificationError("array construction must produce an array")
            if any(value.type != result.type.element for value in operands):
                raise IRVerificationError("array construction element types are invalid")
            return
        if opcode == "index_load":
            if result is None or len(operands) != 2 or operands[1].type != IR_INT:
                raise IRVerificationError("index load shape is invalid")
            if operands[0].type == IR_STRING:
                if result.type != IR_CHAR:
                    raise IRVerificationError("string index load must produce char")
                return
            if not operands[0].type.is_array or result.type != operands[0].type.element:
                raise IRVerificationError("index load types are invalid")
            return
        if opcode == "member_length":
            if result is None or len(operands) != 1 or result.type != IR_INT:
                raise IRVerificationError("length member shape is invalid")
            if operands[0].type not in {IR_STRING} and not operands[0].type.is_array:
                raise IRVerificationError("length member requires string or array")
            return
        if opcode == "repeat_step":
            if result is None or len(operands) != 2 or any(value.type != IR_INT for value in operands) or result.type != IR_INT:
                raise IRVerificationError("repeat step shape is invalid")
            return
        if opcode == "repeat_condition":
            if result is None or len(operands) != 3 or any(value.type != IR_INT for value in operands) or result.type != IR_BOOL:
                raise IRVerificationError("repeat condition shape is invalid")
            return
        raise IRVerificationError(f"unknown IR opcode `{opcode}`")

    @staticmethod
    def _verify_terminator(function: IRFunction, block: IRBlock, labels: list[str], defined: dict[str, IRType]) -> None:
        terminator = block.terminator
        assert terminator is not None
        if terminator.kind == "return":
            if any(value.id not in defined for value in terminator.values):
                raise IRVerificationError(f"block `{block.label}` returns an undefined value")
            if function.return_type == IR_VOID:
                if terminator.values:
                    raise IRVerificationError(f"void function `{function.name}` returns a value")
            elif len(terminator.values) != 1 or terminator.values[0].type != function.return_type:
                raise IRVerificationError(f"function `{function.name}` return type is invalid")
            if terminator.targets:
                raise IRVerificationError("return terminator cannot have targets")
            return
        if terminator.kind == "jump":
            if len(terminator.targets) != 1 or terminator.targets[0] not in labels or terminator.values:
                raise IRVerificationError("jump terminator is invalid")
            return
        if terminator.kind == "branch":
            if len(terminator.values) != 1 or terminator.values[0].id not in defined or terminator.values[0].type != IR_BOOL or len(terminator.targets) != 2:
                raise IRVerificationError("branch terminator is invalid")
            if any(target not in labels for target in terminator.targets):
                raise IRVerificationError("branch target does not exist")
            return
        raise IRVerificationError(f"unknown terminator `{terminator.kind}`")

    @staticmethod
    def _verify_reachability(function: IRFunction, labels: list[str]) -> None:
        blocks = {block.label: block for block in function.blocks}
        reachable: set[str] = set()
        worklist = [labels[0]]
        while worklist:
            label = worklist.pop()
            if label in reachable:
                continue
            reachable.add(label)
            terminator = blocks[label].terminator
            if terminator is None:
                continue
            for target in terminator.targets:
                if target not in blocks:
                    raise IRVerificationError(f"block `{label}` targets missing block `{target}`")
                worklist.append(target)
        unreachable = [label for label in labels if label not in reachable]
        if unreachable:
            raise IRVerificationError(
                f"function `{function.name}` contains unreachable basic block(s): {', '.join(unreachable)}"
            )
