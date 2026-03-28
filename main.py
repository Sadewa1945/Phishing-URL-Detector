from utils import normalize_url
from rules import analyze_url

def main():
    print("=== PHISING URL DETECTOR ===")
    url = input("Masukkan URL: ").strip()

    normalized_url = normalize_url(url)
    score, status, reasons = analyze_url(normalized_url)

    print("\n=== Hasil ANALISIS ===")
    print(f"URL               : {normalized_url}")
    print(f"RISK SCORE        : {score}/100")
    print(f"STATUS            : {status}")

    print("\n=== ALASAN ===")
    if reasons:
        for reason in reasons:
            print(f"- {reason}")
    else:
        print("- Tidak ditemukan indikasi mencurigakan")

if __name__ == "__main__":
    main()