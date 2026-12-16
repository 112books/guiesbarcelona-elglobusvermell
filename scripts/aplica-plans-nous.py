#!/usr/bin/env python3
"""
aplica-plans-nous.py
Posa al web els PDFs, les portades i els retalls «en paper» que va enviar
en Xavi el 15/12/2026 (carpeta «Plànols APP»), amb els noms que espera el tema.

Per defecte NO escriu res: només ensenya què faria (--dry-run implícit).
Cal passar --aplica per escriure.

Què fa per a cada plànol:
  * PDF       -> static/pdf/<slug>_<idioma>.pdf
  * Portada   -> static/img/publicacions/<slug>-<idioma>.jpg
  * Retall    -> static/img/publicacions/portada-paper/<slug>.jpg
                 i afegeix `portada_paper:` al front matter del plànol
                 (la columna esquerra de «en paper» la fa servir; si no
                 existeix, cau a `foto:`, com fins ara)
Les imatges es reencoden (JPEG q85 progressiu) si així pesen menys.
Abans de substituir un fitxer existent en desa una còpia a
../entrega-client/backup-plans-<data>/ (fora de git). No esborra res.

Dos grups (vegeu .ai/informe-pla-mail-xavi-2026-12-16.md §4.3):
  CLAR     relació nou <-> web sense dubtes. S'aplica sempre.
  DUBTE    esperen confirmació d'ells. Només amb --inclou-dubtosos.

Després d'aplicar cal regenerar les portades mitjanes (<slug>-560.jpg):
  python3 scripts/genera-portades-mitjanes.py

Ús:
  python3 scripts/aplica-plans-nous.py                       # veure què faria
  python3 scripts/aplica-plans-nous.py --aplica              # només els CLARS
  python3 scripts/aplica-plans-nous.py --slug biblioteques --aplica
  python3 scripts/aplica-plans-nous.py --inclou-dubtosos     # veure també els dubtosos
"""
import argparse
import datetime
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ARREL = Path(__file__).resolve().parent.parent
STATIC = ARREL / "static"
PDF_DIR = STATIC / "pdf"
IMG_DIR = STATIC / "img" / "publicacions"
PAPER_DIR = IMG_DIR / "portada-paper"
CONTINGUT = ARREL / "content" / "ca" / "publicacions"
ORIGEN_DEFECTE = ARREL.parent / "Plànols APP"
BACKUP_ARREL = ARREL.parent / "entrega-client"

IDIOMES = ("cat", "esp", "eng")


def tres(fmt):
    """{'cat': fmt.format(L='CAT'), ...} amb L en majúscules (PDFs) o minúscules."""
    return {i: fmt.format(L=i.upper(), l=i) for i in IDIOMES}


# slug del web -> fitxers de la carpeta nova
CLAR = {
    "biblioteques": dict(
        carpeta="Plànol-guia_Biblioteques BCN",
        pdf=tres("biblios bcn_{L}_web.pdf"),
        portada=tres("biblioteques_{l}-640x946.jpg"),
        retall="biblioteques_en-paper.jpg",
    ),
    "gatcpac": dict(
        carpeta="Plànol-guia_GATCPAC+Sert",
        pdf=tres("GATCPAC+Sert_2026_{L}_2e_web.pdf"),
        portada=tres("gatpac_{l}-640x946.jpg"),  # (sic) «gatpac» al nom d'en Xavi
        retall="gatpac_en-paper.jpg",
    ),
    "masies": dict(
        carpeta="Plànol-guia_Masies BCN",
        pdf=tres("masies bcn_{L}_web.pdf"),
        portada=tres("masies_{l}-640x946.jpg"),
        retall="masies_en-paper.jpg",
    ),
    "new-babylon": dict(
        carpeta="Plànol-guia_New_Babylon BCN",
        pdf=tres("New_Babylon_BCN_{L}_web.pdf"),
        portada=tres("new-babylon_{l}-640x946.jpg"),
        retall="new-babylon_en-paper.jpg",
    ),
    # La Marina: només portada (única, sense idioma) i retall. Sense PDF nou.
    # Només té PDF en català, així que la portada nova va a marina-cat.jpg.
    "marina": dict(
        carpeta="Plànol-guia_La Marina",
        portada={"cat": "La-Marina-640x946.jpg"},
        retall="la-marina_en-paper.jpg",
        base_des_de="cat",  # marina.jpg (203x300, descentrada) es substitueix
    ),
    # Només retall: el PDF i la portada actuals es mantenen (pendent de confirmar).
    "barceloneta": dict(carpeta="Plànol-guia_Barceloneta", retall="barceloneta_en-paper.jpg"),
    "mercats": dict(carpeta="Plànol-guia_Mercats", retall="mercats_en-paper.jpg"),
    "tapies": dict(carpeta="Plànol-guia_Tàpies", retall="tapies_en-paper.jpg"),
}

DUBTE = {
    # Nom nou 2010-2025 / web «09-25»: cal confirmar que és el mateix plànol.
    "09-25": dict(
        carpeta="Plànol-guia_Arq 2010-2025",
        pdf=tres("Arq_BCN_2010_2025_{L}_web.pdf"),
        portada=tres("10-25_{l}-640x946.jpg"),
        retall="10-25_en-paper.jpg",
    ),
    # Nom nou 1975-2008 / web «76-08»: cal confirmar.
    "76-08": dict(
        carpeta="Plànol-guia_Arq 1975-2008",
        pdf=tres("Arq_BCN_1975-2008_{L}_web.pdf"),
        portada=tres("75-08_{l}-640x946.jpg"),
        retall="75-08_en-paper.jpg",
    ),
    # Només ENG. La portada «75_eng» és apaïsada (1740x1177): NO s'aplica fins que
    # la confirmin. Es manté el PDF i la portada actuals en CAT/ESP.
    "50-75": dict(
        carpeta="Plànol-guia_Arq 1950-1975",
        pdf={"eng": "Arq_BCN_1950-1975_ENG_2e_web.pdf"},
        retall="50-75_en-paper.jpg",
    ),
}


def nfc(s):
    return unicodedata.normalize("NFC", s)


def troba(carpeta_origen, nom_carpeta, nom_fitxer):
    """Localitza un fitxer sense que importin NFC/NFD (macOS) ni majúscules."""
    obj_c = nfc(nom_carpeta).lower()
    for c in carpeta_origen.iterdir():
        if c.is_dir() and nfc(c.name).lower() == obj_c:
            obj_f = nfc(nom_fitxer).lower()
            for f in c.iterdir():
                if f.is_file() and nfc(f.name).lower() == obj_f:
                    return f
    return None


def mida(p):
    return f"{p.stat().st_size / 1024:,.0f} KB".replace(",", ".")


def dim_imatge(p):
    try:
        from PIL import Image

        with Image.open(p) as im:
            return im.size
    except Exception:
        return None


def copia_optimitzada(src, dst, qualitat=85):
    """Copia una imatge reencodant-la (JPEG progressiu) només si pesa menys."""
    try:
        from PIL import Image
    except ImportError:
        shutil.copy2(src, dst)
        return
    with Image.open(src) as im:
        im = im.convert("RGB")
        im.save(dst, "JPEG", quality=qualitat, optimize=True, progressive=True)
    if dst.stat().st_size >= src.stat().st_size:
        shutil.copy2(src, dst)


class Pla:
    def __init__(self, origen, aplica, backup):
        self.origen, self.aplica, self.backup = origen, aplica, backup
        self.accions, self.avisos, self.manca = [], [], []

    def copia(self, src, dst, tipus):
        if src is None:
            self.manca.append((tipus, str(dst.name)))
            return
        if tipus.startswith("PDF") and src.read_bytes()[:5] != b"%PDF-":
            self.avisos.append(f"{src.name}: no sembla un PDF vàlid, NO es copia")
            return
        if tipus.startswith(("portada", "retall", "base")):
            d = dim_imatge(src)
            if d and d[0] > d[1] and tipus != "retall":
                self.avisos.append(f"{src.name}: imatge APAÏSADA {d[0]}x{d[1]} (una portada és vertical), NO es copia")
                return
        existeix = dst.exists()
        self.accions.append((tipus, src, dst, existeix))
        if not self.aplica:
            return
        if existeix:
            b = self.backup / dst.relative_to(ARREL)
            b.parent.mkdir(parents=True, exist_ok=True)
            if not b.exists():
                shutil.copy2(dst, b)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if tipus.startswith(("portada", "retall", "base")):
            copia_optimitzada(src, dst)
        else:
            shutil.copy2(src, dst)

    def afegeix_portada_paper(self, slug):
        md = CONTINGUT / slug / "_index.md"
        if not md.is_file():
            self.avisos.append(f"{slug}: no hi ha {md.relative_to(ARREL)}")
            return
        t = md.read_text(encoding="utf-8")
        if re.search(r"^portada_paper:", t, re.M):
            return
        linia = f"portada_paper: /img/publicacions/portada-paper/{slug}.jpg\n"
        m = re.search(r"^foto:.*\n", t, re.M)
        if not m:
            self.avisos.append(f"{slug}: sense `foto:` al front matter; afegeix portada_paper a mà")
            return
        self.accions.append(("front matter", None, md, True))
        if self.aplica:
            md.write_text(t[: m.end()] + linia + t[m.end():], encoding="utf-8")


def processa(pla, grup):
    for slug, c in grup.items():
        carp = c["carpeta"]
        for idioma, nom in c.get("pdf", {}).items():
            pla.copia(troba(pla.origen, carp, nom), PDF_DIR / f"{slug}_{idioma}.pdf", f"PDF {idioma}")
        for idioma, nom in c.get("portada", {}).items():
            pla.copia(troba(pla.origen, carp, nom), IMG_DIR / f"{slug}-{idioma}.jpg", f"portada {idioma}")
        if "base_des_de" in c:
            nom = c["portada"][c["base_des_de"]]
            pla.copia(troba(pla.origen, carp, nom), IMG_DIR / f"{slug}.jpg", "base")
        if "retall" in c:
            src = troba(pla.origen, carp, c["retall"])
            pla.copia(src, PAPER_DIR / f"{slug}.jpg", "retall")
            if src is not None:
                pla.afegeix_portada_paper(slug)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--origen", type=Path, default=ORIGEN_DEFECTE, help="carpeta «Plànols APP»")
    ap.add_argument("--aplica", action="store_true", help="escriu de debò (sense això, només es mostra)")
    ap.add_argument("--inclou-dubtosos", action="store_true", help="inclou el grup DUBTE (pendent de confirmar)")
    ap.add_argument("--slug", action="append", help="només aquest plànol (es pot repetir)")
    args = ap.parse_args()

    if not args.origen.is_dir():
        sys.exit(f"No trobo la carpeta d'origen: {args.origen}")
    backup = BACKUP_ARREL / f"backup-plans-{datetime.date.today().isoformat()}"
    grup = dict(CLAR)
    if args.inclou_dubtosos:
        grup.update(DUBTE)
    if args.slug:
        desconeguts = [s for s in args.slug if s not in grup]
        if desconeguts:
            sys.exit(f"Slug fora del grup seleccionat: {desconeguts} (els dubtosos necessiten --inclou-dubtosos)")
        grup = {s: grup[s] for s in args.slug}

    pla = Pla(args.origen, args.aplica, backup)
    processa(pla, grup)

    print(("APLICAT" if args.aplica else "SIMULACIÓ (res escrit; usa --aplica)") + f" · plànols: {', '.join(grup)}\n")
    for tipus, src, dst, existeix in pla.accions:
        rel = dst.relative_to(ARREL)
        if src is None:
            print(f"  {tipus:<12} {rel}  (afegeix portada_paper)")
        else:
            estat = f"substitueix ({mida(dst)} → {mida(src)})" if existeix else f"NOU ({mida(src)})"
            print(f"  {tipus:<12} {src.name}  →  {rel}   {estat}")
    for tipus, nom in pla.manca:
        print(f"  ! no trobo el fitxer d'origen ({tipus}) per a {nom}")
    for a in pla.avisos:
        print(f"  ⚠ {a}")
    n_subst = sum(1 for _, s, _, e in pla.accions if e and s is not None)
    print(f"\n{len(pla.accions)} accions ({n_subst} substitueixen fitxers existents; còpia a {backup if args.aplica else '(només amb --aplica)'})")
    if args.aplica:
        print("Ara executa: python3 scripts/genera-portades-mitjanes.py")
    return 1 if pla.manca else 0


if __name__ == "__main__":
    sys.exit(main())
