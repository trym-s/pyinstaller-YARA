#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR=${1:-$(pwd)}
echo "[+] Scanning: $ROOT_DIR"

# Hedef: metin dosyaları. Gerekirse uzat (pyx/pxd/md/json/nsi/rc/ps1/bat/sh…)
find "$ROOT_DIR" -type f \
  \( -iname "*.c" -o -iname "*.h" -o -iname "*.py" -o -iname "*.pyx" -o -iname "*.pxd" \
     -o -iname "*.txt" -o -iname "*.rst" -o -iname "*.toml" -o -iname "*.cfg" \
     -o -iname "*.spec" -o -iname "*.md" -o -iname "*.json" -o -iname "*.nsi" -o -iname "*.nsh" \
     -o -iname "*.rc" -o -iname "*.ps1" -o -iname "*.bat" -o -iname "*.sh" \) \
| while read -r file; do
  # Hız için önce hızlı grep
  if ! grep -q 'dph\|DpH\|DPH\|DpHnstaller\|dphnstaller' "$file"; then
    continue
  fi
  echo "[*] Processing: $file"

  # 1) İstisnaları KORU (placeholder)
  perl -0777 -pi -e '
    s/\bndph\b/__KEEP_NDPH__/g;
    s/\bmdph\b/__KEEP_MDPH__/g;
    s/\bsdphmod\b/__KEEP_SDPHMOD__/g;
    s/\bcdph\b/__KEEP_CDPH__/g;
    s/\bfdph\b/__KEEP_FDPH__/g;
    s/\bhdph\b/__KEEP_HDPH__/g;

    # Eğer gerçekten dokunmak istemediğin belirli semboller varsa:
    # s/\bdph_rth_utils\b/__KEEP_DPH_RTH_UTILS__/g;
  ' "$file"

  # 2) HEDEFLİ dönüşümler (DpHnstaller özgü izler)
  perl -0777 -pi -e '
    # Paket/ad markaları
    s/DpHnstaller/DpHnstaller/g;
    s/DPHNSTALLER/DPHNSTALLER/g;
    s/\bdphnstaller\b/dphnstaller/g;

    # En kritik prefixler: önce bunlar
    s/\bdph_rth_/dph_rth_/g;
    s/\bDPH_RTH_/DPH_RTH_/g;

    s/\bdphmod/dphmod/g;
    s/\bDPHMOD/DPHMOD/g;

    s/\bdphboot/dphboot/g;
    s/\bDPHBOOT/DPHBOOT/g;

    # underscore ve tireli varyantlar
    s/_dph_/_dph_/g;
    s/_DPH_/_DPH_/g;

    s/\bdph-/dph-/g;
    s/\bDPH-/DPH-/g;

    s/\bdph_/dph_/g;
    s/\bDPH_/DPH_/g;

    # Özellikle makine/attr kalıpları (senin hatan burada patladı)
    s/_dph_machine/_dph_machine/g;
    s/_DPH_MACHINE/_DPH_MACHINE/g;
  ' "$file"

  # 3) GENEL süpürme (hala kaçan dph’ler için)
  perl -0777 -pi -e '
    # Harf, rakam veya underscore öncesi/sonrası fark etmeksizin geniş yakalama,
    # ama daha önce korunmuş placeholder’lar zaten kaçıyor.
    s/dph/dph/g;
    s/Dph/Dph/g;
    s/DpH/DpH/g;
    s/DPH/DPH/g;
  ' "$file"

  # 4) Placeholder’ları GERİ AL
  perl -0777 -pi -e '
    s/__KEEP_NDPH__/__KEEP_NDPH__/g;
    s/__KEEP_MDPH__/__KEEP_MDPH__/g;
    s/__KEEP_SDPHMOD__/__KEEP_SDPHMOD__/g;
    s/__KEEP_CDPH__/__KEEP_CDPH__/g;
    s/__KEEP_FDPH__/__KEEP_FDPH__/g;
    s/__KEEP_HDPH__/__KEEP_HDPH__/g;
    # s/__KEEP_DPH_RTH_UTILS__/dph_rth_utils/g; # eğer yukarıda koruduysan
  ' "$file"
done

echo "[*] Renaming paths with *dph* in names (inner to outer)…"
# 5) Dosya/klasör adlarını da dönüştür (derinlerden başlayarak)
# Not: git kullanıyorsan git mv tercih et.
while IFS= read -r -d $'\0' p; do
  newp="$(dirname "$p")/$(basename "$p" | sed -e 's/DpHnstaller/DpHnstaller/g' -e 's/DPHNSTALLER/DPHNSTALLER/g' -e 's/dphnstaller/dphnstaller/g' -e 's/DPH/DPH/g' -e 's/DpH/DpH/g' -e 's/Dph/Dph/g' -e 's/dph/dph/g')"
  if [[ "$p" != "$newp" ]]; then
    mkdir -p "$(dirname "$newp")"
    mv "$p" "$newp"
  fi
done < <(find "$ROOT_DIR" -depth -name '*dph*' -print0)

echo "[+] Done."
