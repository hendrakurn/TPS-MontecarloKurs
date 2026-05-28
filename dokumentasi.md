Cell 1 — Markdown: Header Bagian 2 + tabel overview parameter

  Cell 2 — Markdown: Penjelasan scraping PIHPS

  Cell 3 — Code: scrape_pihps()
  - Coba 3 endpoint JSON hargapangan.id
  - Fallback ke referensi BPS Mei 2026 jika gagal (sangat mungkin terjadi karena
   PIHPS perlu JavaScript)
   
  Cell 4 — Code: Merge + tampilkan harga bahan baku

  Cell 5 — Markdown: Penjelasan cost structure matrix

  Cell 6 — Code: COST_STRUCTURE + kalkulasi P₀
  - Porsi gram/ml tiap bahan per paket makan (berdasarkan DKBM)
  - OVERHEAD_RATE = 1.80 → total = bahan × 2.8× (food cost 36%, realistis
  warung)
  
  Cell 7 — Markdown + Code: Kalkulasi αⱼ
  - Tabel kandungan impor tiap bahan (C_IMPOR) dengan referensi BPS/Kemenperin
  - Hitung average tertimbang per paket → koreksi elastisitas 0.85

  Cell 8 — Code: λ, σ_lok, q, σ_logistik
  - σ_lok dinamis dihitung dari SIGMA kurs (bukan hardcoded)
  
  Cell 9 — Code: Kompilasi GOODS_PARAMS + tabel + B₀

  Cell 10 — Code: Visualisasi bar chart P₀ dan αⱼ per paket
