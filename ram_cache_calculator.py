import tkinter as tk
from tkinter import ttk, messagebox
import math

def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0

def convert_to_bytes(size, unit):
    if unit == "KB":
        return size * 1024
    elif unit == "MB":
        return size * 1024 ** 2
    elif unit == "GB":
        return size * 1024 ** 3
    return size

def calculate():

    try:
        ram_size = int(ram_entry.get())
        ram_unit = ram_unit_box.get()

        cache_size = int(cache_entry.get())
        cache_unit = cache_unit_box.get()

        block_size = int(block_entry.get())

        address_text = address_entry.get()

        if address_text.lower().startswith("0x"):
            address = int(address_text, 16)
        else:
            address = int(address_text)

        ram_bytes = convert_to_bytes(ram_size, ram_unit)
        cache_bytes = convert_to_bytes(cache_size, cache_unit)

        if not is_power_of_two(ram_bytes):
            raise ValueError("RAM size must be a power of 2")

        if not is_power_of_two(cache_bytes):
            raise ValueError("Cache size must be a power of 2")

        if not is_power_of_two(block_size):
            raise ValueError("Block size must be a power of 2")

        if block_size > cache_bytes:
            raise ValueError("Block size cannot exceed Cache size")

        if cache_bytes % block_size != 0:
            raise ValueError("Invalid block size")

        address_bits = int(math.log2(ram_bytes))

        number_of_blocks = cache_bytes // block_size

        offset_bits = int(math.log2(block_size))

        index_bits = int(math.log2(number_of_blocks))

        tag_bits = address_bits - index_bits - offset_bits

        if tag_bits < 0:
            raise ValueError("Invalid memory configuration")

        if address < 0 or address >= ram_bytes:
            raise ValueError("Address is outside RAM range")

        offset = address % block_size

        index = (address // block_size) % number_of_blocks

        tag = address // (block_size * number_of_blocks)

        result = f"""
        RAM INFORMATION
        -------------------------
        RAM Capacity: {ram_bytes} Bytes
        Physical Address Bits: {address_bits} Bits

        CACHE INFORMATION
        -------------------------
        Cache Capacity: {cache_bytes} Bytes
        Block Size: {block_size} Bytes
        Number of Blocks: {number_of_blocks}

        PHYSICAL ADDRESS
        -------------------------
        Address: {address}

        Tag: {tag}
        Tag Bits: {tag_bits}

        Index: {index}
        Index Bits: {index_bits}

        Offset: {offset}
        Offset Bits: {offset_bits}

        Total Address Bits:
        {tag_bits} + {index_bits} + {offset_bits}
        = {address_bits} Bits
        """

        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, result)

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))

    except Exception:
        messagebox.showerror("Error", "Please check your inputs")


root = tk.Tk()

root.title("RAM & Cache Calculator")
root.geometry("650x700")
root.configure(bg="#F4F1EA")

title = tk.Label(
    root,
    text="RAM & CACHE CALCULATOR",
    font=("Arial", 20, "bold"),
    bg="#F4F1EA",
    fg="#5B4636"
)

title.pack(pady=20)

ram_frame = ttk.LabelFrame(root, text="RAM Settings", padding=10)
ram_frame.pack(fill="x", padx=20, pady=10)

tk.Label(ram_frame, text="RAM Size:").grid(row=0, column=0, padx=5)

ram_entry = ttk.Entry(ram_frame)
ram_entry.grid(row=0, column=1, padx=5)
ram_entry.insert(0, "16")

ram_unit_box = ttk.Combobox(
    ram_frame,
    values=["KB", "MB", "GB"],
    state="readonly",
    width=8
)

ram_unit_box.grid(row=0, column=2)
ram_unit_box.set("MB")

cache_frame = ttk.LabelFrame(root, text="Cache Settings", padding=10)
cache_frame.pack(fill="x", padx=20, pady=10)

tk.Label(cache_frame, text="Cache Size:").grid(row=0, column=0, padx=5)

cache_entry = ttk.Entry(cache_frame)
cache_entry.grid(row=0, column=1, padx=5)
cache_entry.insert(0, "64")

cache_unit_box = ttk.Combobox(
    cache_frame,
    values=["KB", "MB"],
    state="readonly",
    width=8
)

cache_unit_box.grid(row=0, column=2)
cache_unit_box.set("KB")

tk.Label(cache_frame, text="Block Size (Bytes):").grid(
    row=1, column=0, padx=5, pady=10
)

block_entry = ttk.Entry(cache_frame)
block_entry.grid(row=1, column=1, padx=5)
block_entry.insert(0, "16")

address_frame = ttk.LabelFrame(
    root,
    text="Physical Address",
    padding=10
)

address_frame.pack(fill="x", padx=20, pady=10)

tk.Label(
    address_frame,
    text="Enter Address (Decimal or Hex):"
).pack()

address_entry = ttk.Entry(address_frame, width=30)
address_entry.pack(pady=10)
address_entry.insert(0, "0x2A5F")

calculate_button = ttk.Button(
    root,
    text="Calculate",
    command=calculate
)

calculate_button.pack(pady=15)

result_box = tk.Text(
    root,
    height=15,
    width=65,
    font=("Consolas", 10)
)

result_box.pack(padx=20, pady=10)

# تشغيل البرنامج
root.mainloop()
