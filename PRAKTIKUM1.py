# List data detak jantung
detak_jantung = [70, 110, 65, 120, 80, 140, 75]

# Function untuk menganalisa kondisi
def analisa_kondisi(bpm):
    if bpm > 100:
        return "Peringatan: Takikardia (Detak Tinggi)"
    else:
        return "Kondisi: Normal"

# Iteration untuk memproses setiap data
for i, bpm in enumerate(detak_jantung, start=1):
    status = analisa_kondisi(bpm)
    print(f"Data ke-{i}: {bpm} BPM -> {status}")