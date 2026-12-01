import ctypes
import re
import sys
from collections.abc import Callable
from pathlib import Path

ROOT = Path(__file__).parent
YEAR_PREFIX = "year_"
DAY_PREFIX = "day_"
FIRST_YEAR = 2000
FIRST_DAY = 1
LAST_DAY = 25

UTILS_TEMPLATE = """from pathlib import Path


def load_data() -> list[str]:
    return Path("input_data.txt").read_text().splitlines()
"""

PART_TEMPLATE = """from utils import load_data


def main():
    data = load_data()


if __name__ == '__main__':
    main()
"""

DAY_FILES = {
    "input_data.txt": "",
    "utils.py": UTILS_TEMPLATE,
    "part_1.py": PART_TEMPLATE,
    "part_2.py": PART_TEMPLATE,
}

UP = "up"
DOWN = "down"
ENTER = "enter"
BACKSPACE = "backspace"
INTERRUPT = "interrupt"

BOLD = "\x1b[1m"
DIM = "\x1b[2m"
CYAN = "\x1b[36m"
GREEN = "\x1b[32m"
RED = "\x1b[31m"
RESET = "\x1b[0m"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
CLEAR_BELOW = "\x1b[J"

STANDARD_OUTPUT_HANDLE_ID = -11
ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004


def translate_key(key: str) -> str:
    named_keys = {
        "\r": ENTER,
        "\n": ENTER,
        "\x08": BACKSPACE,
        "\x7f": BACKSPACE,
        "\x03": INTERRUPT,
    }
    return named_keys.get(key, key)


if sys.platform == "win32":
    import msvcrt

    def read_key() -> str:
        key = msvcrt.getwch()
        if key in ("\x00", "\xe0"):
            return {"H": UP, "P": DOWN}.get(msvcrt.getwch(), "")
        return translate_key(key)

else:
    import termios
    import tty

    def read_key() -> str:
        stdin_descriptor = sys.stdin.fileno()
        original_settings = termios.tcgetattr(stdin_descriptor)
        try:
            tty.setraw(stdin_descriptor)
            key = sys.stdin.read(1)
            if key == "\x1b":
                return {"[A": UP, "[B": DOWN}.get(sys.stdin.read(2), "")
            return translate_key(key)
        finally:
            termios.tcsetattr(stdin_descriptor, termios.TCSADRAIN, original_settings)


class Menu:
    def __init__(
        self,
        question: str,
        options: list[tuple[str, int]],
        custom_placeholder: str,
        validate_custom: Callable[[int], str | None],
    ):
        self.question = question
        self.options = options
        self.custom_placeholder = custom_placeholder
        self.validate_custom = validate_custom
        self.selected = 0
        self.custom_text = ""
        self.error = ""
        self.rendered_line_count = 0

    @property
    def custom_index(self) -> int:
        return len(self.options)

    @property
    def is_custom_selected(self) -> bool:
        return self.selected == self.custom_index

    def run(self) -> int:
        sys.stdout.write(HIDE_CURSOR)
        try:
            while True:
                self.render()
                answer = self.handle_key(read_key())
                if answer is not None:
                    self.render_answer(answer)
                    return answer
        finally:
            sys.stdout.write(SHOW_CURSOR)
            sys.stdout.flush()

    def handle_key(self, key: str) -> int | None:
        self.error = ""
        if key == INTERRUPT:
            raise KeyboardInterrupt
        if key == UP:
            self.selected = (self.selected - 1) % (self.custom_index + 1)
        elif key == DOWN:
            self.selected = (self.selected + 1) % (self.custom_index + 1)
        elif key == ENTER:
            return self.confirm()
        elif self.is_custom_selected:
            self.edit_custom_text(key)
        return None

    def edit_custom_text(self, key: str) -> None:
        if key == BACKSPACE:
            self.custom_text = self.custom_text[:-1]
        elif key.isdigit():
            self.custom_text += key
        elif key.isprintable():
            self.error = "Only digits are allowed."

    def confirm(self) -> int | None:
        if not self.is_custom_selected:
            return self.options[self.selected][1]
        if not self.custom_text:
            self.error = "Type a number first."
            return None
        value = int(self.custom_text)
        self.error = self.validate_custom(value) or ""
        return None if self.error else value

    def option_line(self, index: int, label: str) -> str:
        if index == self.selected:
            return f"{CYAN}{BOLD}> {label}{RESET}"
        return f"  {label}"

    def custom_line(self) -> str:
        if self.custom_text:
            text = self.custom_text
        else:
            text = f"{DIM}{self.custom_placeholder}{RESET}"
        if self.is_custom_selected:
            return f"{CYAN}{BOLD}> {RESET}{text}{CYAN}_{RESET}"
        return f"  {text}"

    def lines(self) -> list[str]:
        lines = [f"{BOLD}{self.question}{RESET}"]
        lines += [
            self.option_line(index, label)
            for index, (label, _) in enumerate(self.options)
        ]
        lines.append(self.custom_line())
        if self.error:
            lines.append(f"{RED}{self.error}{RESET}")
        return lines

    def clear_previous_render(self) -> None:
        if self.rendered_line_count:
            sys.stdout.write(f"\x1b[{self.rendered_line_count}F{CLEAR_BELOW}")

    def render(self) -> None:
        self.clear_previous_render()
        lines = self.lines()
        sys.stdout.write("".join(f"{line}\n" for line in lines))
        sys.stdout.flush()
        self.rendered_line_count = len(lines)

    def render_answer(self, answer: int) -> None:
        self.clear_previous_render()
        sys.stdout.write(f"{BOLD}{self.question}{RESET} {GREEN}{answer}{RESET}\n")
        sys.stdout.flush()


def extract_number(folder: Path, prefix: str) -> int | None:
    match = re.fullmatch(rf"{prefix}(\d+)", folder.name)
    return int(match.group(1)) if match else None


def numbered_folders(parent: Path, prefix: str) -> dict[int, Path]:
    if not parent.is_dir():
        return {}
    return {
        number: folder
        for folder in parent.iterdir()
        if folder.is_dir() and (number := extract_number(folder, prefix)) is not None
    }


def last_modified_time(folder: Path) -> float:
    return max(
        (path.stat().st_mtime for path in folder.rglob("*")),
        default=folder.stat().st_mtime,
    )


def years_by_recent_activity() -> list[int]:
    year_folders = numbered_folders(ROOT, YEAR_PREFIX)
    return sorted(
        year_folders,
        key=lambda year: last_modified_time(year_folders[year]),
        reverse=True,
    )


def existing_days(year_folder: Path) -> set[int]:
    return set(numbered_folders(year_folder, DAY_PREFIX))


def validate_year(year: int) -> str | None:
    if year < FIRST_YEAR:
        return f"Year can't be before {FIRST_YEAR}."
    return None


def ask_year() -> int:
    options = [
        (str(year), year)
        for year in years_by_recent_activity()
        if validate_year(year) is None
    ]
    return Menu("Which year?", options, "type a year...", validate_year).run()


def day_validator(taken_days: set[int]) -> Callable[[int], str | None]:
    def validate_day(day: int) -> str | None:
        if not FIRST_DAY <= day <= LAST_DAY:
            return f"Day must be between {FIRST_DAY} and {LAST_DAY}."
        if day in taken_days:
            return f"Day {day} already exists."
        return None

    return validate_day


def ask_day(year_folder: Path) -> int:
    taken_days = existing_days(year_folder)
    next_day = max(taken_days, default=FIRST_DAY - 1) + 1
    options = [(f"Next day ({next_day})", next_day)] if next_day <= LAST_DAY else []
    return Menu("Which day?", options, "type a day...", day_validator(taken_days)).run()


def create_day(day_folder: Path) -> None:
    day_folder.mkdir(parents=True)
    for file_name, content in DAY_FILES.items():
        (day_folder / file_name).write_text(content)


def enable_terminal_escape_codes() -> None:
    if sys.platform != "win32":
        return
    kernel32 = ctypes.windll.kernel32
    standard_output_handle = kernel32.GetStdHandle(STANDARD_OUTPUT_HANDLE_ID)
    console_mode = ctypes.c_uint32()
    if kernel32.GetConsoleMode(standard_output_handle, ctypes.byref(console_mode)):
        kernel32.SetConsoleMode(
            standard_output_handle,
            console_mode.value | ENABLE_VIRTUAL_TERMINAL_PROCESSING,
        )


def main():
    enable_terminal_escape_codes()
    try:
        year = ask_year()
        year_folder = ROOT / f"{YEAR_PREFIX}{year}"
        day = ask_day(year_folder)
    except KeyboardInterrupt:
        print("Cancelled.")
        return

    day_folder = year_folder / f"{DAY_PREFIX}{day}"
    create_day(day_folder)
    print(f"Created {day_folder.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
