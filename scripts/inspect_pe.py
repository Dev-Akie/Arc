# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import argparse
import struct
from pathlib import Path


MACHINE_NAMES = {
    0x014C: "x86",
    0x8664: "x86-64/AMD64",
    0xAA64: "AArch64",
}


def inspect_pe(path: Path) -> list[str]:
    data = path.read_bytes()

    def u16(offset: int) -> int:
        return struct.unpack_from("<H", data, offset)[0]

    def u32(offset: int) -> int:
        return struct.unpack_from("<I", data, offset)[0]

    def u64(offset: int) -> int:
        return struct.unpack_from("<Q", data, offset)[0]

    def c_string(offset: int) -> str:
        return data[offset : data.index(b"\0", offset)].decode("ascii", errors="replace")

    if data[:2] != b"MZ":
        raise ValueError("missing DOS MZ signature")
    pe_offset = u32(0x3C)
    if data[pe_offset : pe_offset + 4] != b"PE\0\0":
        raise ValueError("missing PE signature")

    coff = pe_offset + 4
    machine = u16(coff)
    section_count = u16(coff + 2)
    timestamp = u32(coff + 4)
    optional_size = u16(coff + 16)
    characteristics = u16(coff + 18)
    optional = coff + 20
    magic = u16(optional)
    if magic not in (0x10B, 0x20B):
        raise ValueError(f"unsupported optional-header magic: 0x{magic:04x}")

    entry_point_rva = u32(optional + 16)
    image_base = u64(optional + 24) if magic == 0x20B else u32(optional + 28)
    section_alignment = u32(optional + 32)
    file_alignment = u32(optional + 36)
    size_of_image = u32(optional + 56)
    size_of_headers = u32(optional + 60)
    subsystem = u16(optional + 68)
    dll_characteristics = u16(optional + 70)
    directory_start = optional + (112 if magic == 0x20B else 96)
    import_rva = u32(directory_start + 8)
    import_size = u32(directory_start + 12)

    sections: list[dict[str, int | str]] = []
    section_start = optional + optional_size
    for index in range(section_count):
        offset = section_start + index * 40
        sections.append(
            {
                "name": data[offset : offset + 8].rstrip(b"\0").decode("ascii", errors="replace"),
                "virtual_size": u32(offset + 8),
                "virtual_address": u32(offset + 12),
                "raw_size": u32(offset + 16),
                "raw_pointer": u32(offset + 20),
                "characteristics": u32(offset + 36),
            }
        )

    def rva_to_file(rva: int) -> int:
        if rva < size_of_headers:
            return rva
        for section in sections:
            start = int(section["virtual_address"])
            span = max(int(section["virtual_size"]), int(section["raw_size"]))
            if start <= rva < start + span:
                return int(section["raw_pointer"]) + rva - start
        raise ValueError(f"RVA is outside sections: 0x{rva:x}")

    lines = [
        f"file={path}",
        f"bytes={len(data)}",
        f"dos_magic=MZ pe_offset=0x{pe_offset:x} signature={data[pe_offset:pe_offset + 4]!r}",
        f"format={'PE32+' if magic == 0x20B else 'PE32'} magic=0x{magic:04x}",
        f"machine=0x{machine:04x} ({MACHINE_NAMES.get(machine, 'unknown')})",
        f"number_of_sections={section_count} timestamp_raw={timestamp}",
        f"entry_point_rva=0x{entry_point_rva:x} image_base=0x{image_base:x}",
        f"section_alignment=0x{section_alignment:x} file_alignment=0x{file_alignment:x} "
        f"size_of_image=0x{size_of_image:x} size_of_headers=0x{size_of_headers:x}",
        f"subsystem=0x{subsystem:04x} dll_characteristics=0x{dll_characteristics:04x}",
        "sections:",
    ]
    for section in sections:
        lines.append(
            f"  {section['name']} rva=0x{int(section['virtual_address']):x} "
            f"virtual_size=0x{int(section['virtual_size']):x} "
            f"raw_size=0x{int(section['raw_size']):x} "
            f"raw_ptr=0x{int(section['raw_pointer']):x} "
            f"chars=0x{int(section['characteristics']):08x}"
        )

    lines.append(f"import_directory_rva=0x{import_rva:x} size=0x{import_size:x}")
    lines.append("imports:")
    if not import_rva:
        return lines

    descriptor = rva_to_file(import_rva)
    pointer_size = 8 if magic == 0x20B else 4
    ordinal_flag = 1 << (63 if pointer_size == 8 else 31)
    pointer_mask = 0x7FFF_FFFF_FFFF_FFFF if pointer_size == 8 else 0x7FFF_FFFF
    while True:
        original_first_thunk, _timestamp, _forwarder, name_rva, first_thunk = struct.unpack_from(
            "<IIIII", data, descriptor
        )
        if not (original_first_thunk or name_rva or first_thunk):
            break
        dll_name = c_string(rva_to_file(name_rva))
        thunk_rva = original_first_thunk or first_thunk
        imported_names: list[str] = []
        index = 0
        while True:
            thunk_offset = rva_to_file(thunk_rva + index * pointer_size)
            thunk = u64(thunk_offset) if pointer_size == 8 else u32(thunk_offset)
            if thunk == 0:
                break
            if thunk & ordinal_flag:
                imported_names.append(f"ordinal_{thunk & 0xFFFF}")
            else:
                hint_name = rva_to_file(thunk & pointer_mask)
                imported_names.append(c_string(hint_name + 2))
            index += 1
        lines.append(f"  {dll_name}: {', '.join(imported_names)}")
        descriptor += 20

    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect PE headers and direct imports without third-party tools")
    parser.add_argument("executable", type=Path)
    args = parser.parse_args()
    for line in inspect_pe(args.executable):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
