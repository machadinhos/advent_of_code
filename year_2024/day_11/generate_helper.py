import shutil
from collections.abc import Generator
from multiprocessing import Pool, cpu_count
from pathlib import Path
from time import perf_counter

from utils import get_next_str, load_data


def generate_and_save_after_n_iter(num: str, iterations: int) -> None:
    i_list = [num]
    if iterations == 1:
        i_str = " ".join([new_num for num in i_list for new_num in get_next_str(num)])
        Path(f"helper/nums_after_1/{num}.txt").write_text(i_str)
        return
    for _ in range(1, iterations + 1):
        i_list = [new_num for num in i_list for new_num in get_next_str(num)]
    i_str = " ".join(i_list)
    Path(f"helper/nums_after_{iterations}/{num}.txt").write_text(i_str)


def handle_chunks(chunk: list[str], iterations: int) -> None:
    for num in chunk:
        generate_and_save_after_n_iter(num, iterations)


def chunk_list_for_cpus(num_list: list[str]):
    num_cpus = cpu_count()
    num_items = len(num_list)

    if num_cpus >= num_items:
        return [[item] for item in num_list]

    base_chunk_size = num_items // num_cpus
    remainder = num_items % num_cpus

    chunks = []
    start_idx = 0
    for i in range(num_cpus):
        chunk_size = base_chunk_size + (1 if i < remainder else 0)
        chunks.append(num_list[start_idx : start_idx + chunk_size])
        start_idx += chunk_size

    return chunks


def main(future_iterations: int, clear_helper_folder=False):
    path = Path(f"helper/nums_after_{future_iterations}/")
    if clear_helper_folder and path.exists() and path.is_dir():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)

    print("starting range to include calculation...")
    start = perf_counter()
    initial_data = load_data()
    l_data = initial_data
    for _ in range(future_iterations):
        l_data = [new_num for num in l_data for new_num in get_next_str(num)]
    end = perf_counter()
    print(f"it took {end - start}s to calculate the range to include")

    l_data = list(set(l_data + initial_data))

    print("number of unique nums to include:", len(l_data))

    input_data: Generator[(list[str], int)] = (
        (chunk, future_iterations) for chunk in chunk_list_for_cpus(l_data)
    )

    print("starting pool...")
    start = perf_counter()
    with Pool() as pool:
        pool.starmap(handle_chunks, input_data)
    end = perf_counter()
    print(f"it took {end - start}s to process all data")
    print("done")


if __name__ == "__main__":
    # CAREFUL THIS USES ALL YOUR SYSTEM RESOURCES, CAN TAKE A WHILE TO RUN AND CAN OCCUPIES A LOT OF DISK SPACE
    main(37)
