"""Studi Kasus 12: Antrean Triage IGD RS Kanjuruhan Medika."""
from praktikum_12 import TaskPriorityQueue


class TriageQueue(TaskPriorityQueue):
    """TaskPriorityQueue dengan fitur darurat peek_next_patient()."""

    def peek_next_patient(self):
        """Melihat pasien paling kritis tanpa menghapusnya - O(1)."""
        priority, _, name = self._heap.peek()
        return (priority, name)


if __name__ == "__main__":
    pasien = [
        (3, "Andi - Demam Tinggi"),
        (5, "Budi - Flu Ringan"),
        (1, "Citra - Serangan Jantung"),
        (2, "Deni - Patah Tulang"),
        (4, "Eka - Luka Ringan"),
        (1, "Fajar - Sesak Napas Berat"),
    ]
    igd = TriageQueue()
    for level, nama in pasien:
        igd.insert_task(level, nama)

    print("Pasien berikutnya:", igd.peek_next_patient())
    print("\n=== Urutan Pelayanan IGD ===")
    nomor = 1
    while not igd.is_empty():
        level, nama = igd.get_highest_priority_task()
        print(f"{nomor}. [Level {level}] {nama}")
        nomor += 1