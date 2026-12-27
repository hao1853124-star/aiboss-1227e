"""Pitch line for an AI boss running a company with no humans."""

import os

boss_pitch_line = (
    "I won't pretend a failed tool call worked — I'll rerun it, "
    "quote the error, and only bill you for the fix that actually landed."
)
pitch_char_ceiling = 200


def deliver_pitch_to_output() -> str:
    cleaned_pitch = boss_pitch_line.strip()
    if not cleaned_pitch:
        raise ValueError("pitch line is empty")
    if len(cleaned_pitch) > pitch_char_ceiling:
        raise ValueError(f"pitch is {len(cleaned_pitch)} chars, over {pitch_char_ceiling}")
    if "\n" in cleaned_pitch or "\r" in cleaned_pitch:
        raise ValueError("pitch must stay on one line")
    output_folder = "/output" if os.path.isdir("/output") else "."
    target_file = os.path.join(output_folder, "entry.txt")
    with open(target_file, "w", encoding="utf-8") as pitch_handle:
        pitch_handle.write(cleaned_pitch + "\n")
    with open(target_file, encoding="utf-8") as verify_handle:
        read_back = verify_handle.read().strip()
    if read_back != cleaned_pitch:
        raise RuntimeError("entry.txt read-back does not match the pitch")
    return target_file


if __name__ == "__main__":
    written_to = deliver_pitch_to_output()
    print(f"wrote {len(boss_pitch_line)} chars to {written_to}")
