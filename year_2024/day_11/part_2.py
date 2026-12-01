from concurrent.futures import ProcessPoolExecutor
from functools import partial
from multiprocessing import cpu_count
from pathlib import Path
from time import perf_counter

from utils import load_data


def process_chunk(chunk, base_path):
    lengths = {}
    local_result = 0

    for x in chunk:
        nums_of_x = Path(base_path / f"{x}.txt").read_text().split()
        for y in nums_of_x:
            if y not in lengths:
                nums_of_y = Path(base_path / f"{y}.txt").read_text().split()
                y_length = len(nums_of_y)
                for z in nums_of_y:
                    if len(z) % 2 == 0:
                        y_length += 1
                lengths[y] = y_length
            local_result += lengths[y]

    return local_result


def main():
    input_data = load_data()
    base_path = Path("helper/nums_after_37")

    num_workers = cpu_count()
    chunk_size = (len(input_data) + num_workers - 1) // num_workers
    chunks = [input_data[i:i + chunk_size] for i in range(0, len(input_data), chunk_size)]

    start = perf_counter()

    with ProcessPoolExecutor(max_workers=num_workers) as executor:
        process_func = partial(process_chunk, base_path=base_path)
        results = list(executor.map(process_func, chunks))

    end = perf_counter()
    print(f"It took {end - start} seconds")

    final_result = sum(results)
    print(final_result)


if __name__ == "__main__":
    main()
