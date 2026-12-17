# Fletxes i índex lateral — mail d'en Xavi del 17/12/2026

Nota de treball: inventari de les fletxes que caldrà unificar i hipòtesi del bug de l'índex lateral tallat per la portada.

## Fletxes a tota la web — inventari

### 1. Portada (hero) — la que a Xavi li agrada i cal "recordar"

Xavi: «A mi la que hi ha ara, que es mou una mica i dona dinamisme, ja m'agradava, però sembla que a l'equip no.»

Si la unifiquem, aquesta és la que desapareix. **Si l'equip es fa enrere, cal poder-la recuperar.** La deixo aquí tal com és ara:

**HTML** — `themes/guiesbcn-elglobusvermell/layouts/index.html` (línies 43-45):

```html
<a href="#portada-mapa" class="pa-hero-fletxa" aria-label="Baixa al mapa">
  <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><line x1="12" y1="4" x2="12" y2="20"/><polyline points="6 14 12 20 18 14"/></svg>
</a>
```

**CSS** — `themes/guiesbcn-elglobusvermell/assets/css/main.css` (línies 2706-2721, 2740-2743):

```css
/* Fletxa cap avall en lloc del botó «Saber més» (Xavi, 21/10). */
.portada .pa-hero-fletxa {
  display: inline-flex; align-items: center; justify-content: center;
  margin: var(--space-lg) auto 0;
  color: var(--color-text); opacity: 0.7; text-decoration: none;
  transition: opacity 0.15s, transform 0.15s;
}
.portada .pa-hero-fletxa:hover,
.portada .pa-hero-fletxa:focus-visible { opacity: 1; transform: translateY(3px); }
@media (prefers-reduced-motion: no-preference) {
  .portada .pa-hero-fletxa svg { animation: pa-fletxa 2.4s ease-in-out infinite; }
}
@keyframes pa-fletxa {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(6px); }
}
@media (prefers-reduced-motion: reduce) {
  html:has(.portada) { scroll-snap-type: none; }
  .portada .pa-hero-fletxa svg { animation: none; }
}
```

**Característiques distintives:**
- SVG pròpi (línia vertical + "V" cap avall, no un chevron sol).
- Sense cercle de fons: només el traç negre amb opacitat 0.7.
- Animació pròpia `pa-fletxa` de 2.4s (bob vertical de 6 px), respectada per `prefers-reduced-motion`.
- En hover/focus: opacitat 1 + `translateY(3px)`.
- Mida: 30×30.

### 2. Carrusel de plànols — la que es vol replicar a tot arreu

Aquesta és la de referència: «cercle blanc translúcid amb la fletxa a sobre, com als carrusels».

**HTML** — `themes/guiesbcn-elglobusvermell/layouts/partials/carrusel-plans.html` (línies 27-28):

```html
<button type="button" class="en-paper-carroussel-fletxa en-paper-carroussel-prev" data-carroussel-prev aria-label="Plànol anterior">‹</button>
<button type="button" class="en-paper-carroussel-fletxa en-paper-carroussel-next" data-carroussel-next aria-label="Plànol següent">›</button>
```

**CSS** — `themes/guiesbcn-elglobusvermell/assets/css/main.css` (línies 2849-2878):

```css
.en-paper-carroussel-fletxa {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 2.75rem;
  height: 2.75rem;
  border: 0;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.85);
  color: var(--color-text);
  font-size: 1.5rem;
  line-height: 1;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 1px 6px rgba(0, 0, 0, 0.22);
  z-index: 2;
  opacity: 0.6;
  transition: opacity 0.15s ease;
}
.en-paper-carroussel-fletxa:hover { background: #fff; }
.en-paper-carroussel-prev { left: 0.25rem; }
.en-paper-carroussel-next { right: 0.25rem; }
.en-paper-carroussel-fletxa:focus-visible { outline: 3px solid #1a5fb4; outline-offset: 2px; }
.en-paper-carroussel-embolcall:hover .en-paper-carroussel-fletxa,
.en-paper-carroussel-embolcall:focus-within .en-paper-carroussel-fletxa { opacity: 1; }
@media (max-width: 480px) {
  .en-paper-carroussel-fletxa { width: 2.1rem; height: 2.1rem; font-size: 1.25rem; }
}
```

**Característiques distintives:**
- Cercle 2.75rem (2.1rem a mòbil), `border-radius: 50%`, `background: rgba(255,255,255,0.85)`.
- Caràcters `‹` / `›` com a contingut (no SVG), mida 1.5rem.
- Opacitat inicial 0.6 → 1 en hover/focus del contenidor pare.

### 3. Índexs laterals (menús laterals) i fletxes de grup

- `.llistat-grup-fletxa` (chevron SVG) — s'injecta des de `assets/js/mapa.js` línies 1028 i 1369 com a SVG de chevron (`polyline 6 9, 12 15, 18 9`). Marca si un grup està obert o tancat al llistat cronològic.
- A `.pub2c` (plànol en dues columnes, opció A) està amagada: `.pub2c .llistat-grup-fletxa { display: none; }` (main.css l2948).
- Xavi al mail anterior demanava una fletxa de cercle blanc translúcid "a l'índex lateral"; ara, però, ha corregit: **«no la posis encara»**, perquè el problema real era un altre (l'índex tallat per la portada — vegeu secció següent).

## Pla de la unificació (futur, no ara)

Quan Joan doni OK explícit:

1. Substituir el contingut de `.pa-hero-fletxa` (portada) per un cercle blanc translúcid com el del carrusel, mantenint l'enllaç a `#portada-mapa`. Decidir si manté l'animació `pa-fletxa` (dóna dinamisme) o la perd per uniformitat estricta.
2. No tocar `.llistat-grup-fletxa` ni l'índex lateral: Xavi ha dit explícitament «no la posis encara».
3. Si l'equip demana tornar a la fletxa d'abans a la portada, aplicar només el bloc guardat a la secció 1 d'aquest document.

## Bug nou — índex lateral tallat per la portada

Xavi (17/12): «en plànols amb molts temes, l'índex estava estàtic, i no es veia sencer. Això passa a 75-08 […] quan comences a fer scroll, sí que es mou una mica l'índex, però té com a límit la part superior de la portada, de manera que quan un índex és llarg, ja mai l'arribes a veure sencer. Es pot fer que la portada no sigui limitant, i que es pugui seguir fent scroll a l'índex?»

Joan, provant amb iPhone SE simulat a Safari, no reprodueix el problema. **Pendent que Xavi digui quin dispositiu / mida fa servir.**

### CSS implicat — `main.css` línies 2935-2954

```css
.publicacio.pub2c { display: grid; grid-template-columns: minmax(12rem, 1fr) minmax(0, 3fr); gap: 2.5rem; align-items: start; }
.pub2c-lateral { position: sticky; top: 6rem; }
.pub2c-portada { display: block; width: 100%; height: auto; margin-bottom: 1.25rem; box-shadow: 0 1px 4px rgba(0,0,0,.15); }
.pub2c-index { list-style: none; margin: 0; padding: 0; }
```

### Hipòtesi

El contenidor `.pub2c-lateral` conté la **portada + l'índex** i és `position: sticky; top: 6rem`. Si la suma d'alçades (portada + índex) excedeix `100vh - 6rem`, l'índex queda tallat per sota del viewport mentre la portada ocupa la part superior. L'usuari no pot veure el final de l'índex perquè l'scroll de la pàgina principal afecta la columna dreta, no el sticky.

### Direccions a explorar (quan es reprodueixi)

Una d'aquestes tres, segons el que Xavi prefereixi visualment:

1. **Scroll intern a l'índex quan és més llarg que el viewport.** Afegir a `.pub2c-lateral`:
   ```css
   max-height: calc(100vh - 6rem);
   overflow-y: auto;
   ```
   Pros: l'índex sempre és visible i scrollable. Contres: no és el que demana Xavi literalment («que la portada no sigui limitant»); apareix una barra interna.

2. **Fer sticky només l'índex, no la portada.** Separar l'estructura: la portada queda estàtica dins la columna lateral i només `.pub2c-index` és `position: sticky`. En baixar prou, la portada desapareix amunt i l'índex queda enganxat sol. Això és el que Xavi descriu: «la portada queda tallada, però veiem tot l'índex».
   Requereix revisar el markup de la plantilla (probablement `layouts/en-paper/list.html` o el partial de la columna lateral).

3. **Combinar les dues.** Sticky només l'índex + `max-height` per si l'índex sol encara supera el viewport.

Recomanat: opció 2, si el markup ho permet, perquè és el que Xavi demana. Validar primer que reprodueixo el problema.

### Plantilla / markup a revisar quan es faci

Localitzar quin layout genera `.pub2c-lateral`. Candidats: `themes/guiesbcn-elglobusvermell/layouts/en-paper/list.html` o un partial que inclogui portada + índex (buscar `pub2c-lateral` amb grep). A `publicacions/term.html` (pàgina individual del plànol) no hi és.
