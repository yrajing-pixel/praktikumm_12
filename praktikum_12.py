"""Implementasi Binary Heap (MinHeap, MaxHeap), Heap Sort, dan TaskPriorityQueue."""

from __future__ import annotations


class MinHeap:
    """Implementasi Min-Heap kustom berbasis Array 1D (0-based index)."""

    def __init__(self) -> None:
        self._heap: list = []

    def __len__(self) -> int:
        return len(self._heap)

    def is_empty(self) -> bool:
        return len(self._heap) == 0

    def _parent(self, i: int) -> int:
        return (i - 1) // 2

    def _left(self, i: int) -> int:
        return 2 * i + 1

    def _right(self, i: int) -> int:
        return 2 * i + 2

    def peek(self):
        """Mengintip elemen terkecil (Root) tanpa menghapusnya O(1)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")
        return self._heap[0]

    def insert(self, value) -> None:
        """Menyisipkan elemen baru dan menjaga sifat Min-Heap O(log N)."""
        self._heap.append(value)
        self._heapify_up(len(self._heap) - 1)

    def _heapify_up(self, i: int) -> None:
        while i > 0 and self._heap[i] < self._heap[self._parent(i)]:
            parent_idx = self._parent(i)
            self._heap[i], self._heap[parent_idx] = (
                self._heap[parent_idx],
                self._heap[i],
            )
            i = parent_idx

    def extract_min(self):
        """Menghapus dan mengembalikan elemen terkecil (Root) O(log N)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")

        min_val = self._heap[0]
        last_val = self._heap.pop()

        if not self.is_empty():
            self._heap[0] = last_val
            self._heapify_down(0)

        return min_val

    def _heapify_down(self, i: int) -> None:
        n = len(self._heap)
        while True:
            smallest = i
            left_idx = self._left(i)
            right_idx = self._right(i)

            if left_idx < n and self._heap[left_idx] < self._heap[smallest]:
                smallest = left_idx
            if right_idx < n and self._heap[right_idx] < self._heap[smallest]:
                smallest = right_idx

            if smallest == i:
                break

            self._heap[i], self._heap[smallest] = (
                self._heap[smallest],
                self._heap[i],
            )
            i = smallest


class MaxHeap:
    """Implementasi Max-Heap kustom berbasis Array 1D (0-based index)."""

    def __init__(self) -> None:
        self._heap: list = []

    def __len__(self) -> int:
        return len(self._heap)

    def is_empty(self) -> bool:
        return len(self._heap) == 0

    def _parent(self, i: int) -> int:
        return (i - 1) // 2

    def _left(self, i: int) -> int:
        return 2 * i + 1

    def _right(self, i: int) -> int:
        return 2 * i + 2

    def peek(self):
        """Mengintip elemen terbesar (Root) tanpa menghapusnya O(1)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")
        return self._heap[0]

    def insert(self, value) -> None:
        """Menyisipkan elemen baru dan menjaga sifat Max-Heap O(log N)."""
        self._heap.append(value)
        self._heapify_up(len(self._heap) - 1)

    def _heapify_up(self, i: int) -> None:
        while i > 0 and self._heap[i] > self._heap[self._parent(i)]:
            parent_idx = self._parent(i)
            self._heap[i], self._heap[parent_idx] = (
                self._heap[parent_idx],
                self._heap[i],
            )
            i = parent_idx

    def extract_max(self):
        """Menghapus dan mengembalikan elemen terbesar (Root) O(log N)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")

        max_val = self._heap[0]
        last_val = self._heap.pop()

        if not self.is_empty():
            self._heap[0] = last_val
            self._heapify_down(0)

        return max_val

    def _heapify_down(self, i: int) -> None:
        n = len(self._heap)
        while True:
            largest = i
            left_idx = self._left(i)
            right_idx = self._right(i)

            if left_idx < n and self._heap[left_idx] > self._heap[largest]:
                largest = left_idx
            if right_idx < n and self._heap[right_idx] > self._heap[largest]:
                largest = right_idx

            if largest == i:
                break

            self._heap[i], self._heap[largest] = (
                self._heap[largest],
                self._heap[i],
            )
            i = largest


def heap_sort_ascending(data_list: list) -> list:
    """Mengurutkan daftar angka dari kecil ke besar menggunakan MinHeap."""
    heap = MinHeap()
    for item in data_list:
        heap.insert(item)

    sorted_result = []
    while not heap.is_empty():
        sorted_result.append(heap.extract_min())
    return sorted_result


class TaskPriorityQueue:
    """ADT Priority Queue untuk penjadwalan tugas CPU berbasis MinHeap."""

    def __init__(self) -> None:
        self._heap = MinHeap()
        self._counter = 0  # Tie-breaker FIFO jika prioritas sama

    def is_empty(self) -> bool:
        return self._heap.is_empty()

    def insert_task(self, priority: int, task_name: str) -> None:
        """Menambahkan tugas dengan nilai prioritas (angka kecil lebih tinggi)."""
        self._heap.insert((priority, self._counter, task_name))
        self._counter += 1

    def get_highest_priority_task(self) -> tuple[int, str]:
        """Mengambil dan menghapus tugas paling mendesak."""
        if self.is_empty():
            raise IndexError("Antrean tugas kosong!")
        priority, _, task_name = self._heap.extract_min()
        return (priority, task_name)


if __name__ == "__main__":
    # Tugas 1: MinHeap
    min_heap = MinHeap()
    for num in [40, 20, 60, 10, 50, 30]:
        min_heap.insert(num)

    print("=== Tugas 1: MinHeap ===")
    print("Isi _heap setelah insert:", min_heap._heap)
    print("extract_min #1:", min_heap.extract_min())
    print("extract_min #2:", min_heap.extract_min())
    print("Isi _heap tersisa:", min_heap._heap)

    # Tugas 2: MaxHeap & Heap Sort
    raw_data = [38, 27, 43, 3, 9, 82, 10]
    print("\n=== Tugas 2: Heap Sort Ascending ===")
    print("Input :", raw_data)
    print("Output:", heap_sort_ascending(raw_data))

    # Tugas 3: CPU Task Scheduling
    pq = TaskPriorityQueue()
    tasks = [
        (3, "Compile Kode User"),
        (1, "Interrupt Keyboard"),
        (5, "Update Antivirus"),
        (1, "Handle Memory Fault"),
        (2, "Render Frame UI"),
    ]
    for prio, name in tasks:
        pq.insert_task(prio, name)

    print("\n=== Tugas 3: Eksekusi TaskPriorityQueue ===")
    while not pq.is_empty():
        print(pq.get_highest_priority_task())