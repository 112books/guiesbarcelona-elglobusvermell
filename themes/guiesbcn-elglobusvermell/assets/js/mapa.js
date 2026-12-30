(function () {
  var punts    = window.MAPA_PUNTS   || [];
  var pubs     = window.PUBLICACIONS  || {};
  var temes    = window.TEMES_TRANSVERSALS || [];
  var cols     = window.COLLECCIONS   || [];
  var L        = window.L;

  // ══════════════════════════════════════════════════════════════════════════
  //  DADES
  // ══════════════════════════════════════════════════════════════════════════

  // Tots els elements (amb i sense coordenades): usa TOTS_ELEMENTS si el
  // template el publica (pàgines de publicació), si no, usa MAPA_PUNTS
  var totsElsElements = window.TOTS_ELEMENTS || punts.slice();

  // Elements amb coordenades vàlides (pel mapa): sempre des de MAPA_PUNTS
  // (TOTS_ELEMENTS no té lat/long, per això no s'usa aquí)
  var elementsMapa = punts.filter(function (p) {
    var lat = parseFloat(p.lat);
    var lng = parseFloat(p.long);
    return isFinite(lat) && isFinite(lng) && !(lat === 0 && lng === 0);
  });

  // Funcions del mapa que la cerca necessita (s'assignen dins el bloc del mapa)
  var mapaFiltra = null;
  var mapaAjusta = null;

  // ══════════════════════════════════════════════════════════════════════════
  //  SECCIÓ 1: MAPA + FILTRES DE MAPA
  // ══════════════════════════════════════════════════════════════════════════

  var mapaEl     = document.getElementById("mapa");
  var filtreMapa = document.getElementById("mapa-filtres");

  // Estat dels filtres de mapa
  var filtresMapa = {
    pub: {},
    tema: {},
    col: null // col·lecció activa (slug), excloent; null = cap
  };
  // Publicacions: comencen totes desactivades. Els punts es veuen atenuats
  // però no invisibles, perquè es percebi el volum. Activar una publicació
  // ressalta els seus punts.
  Object.keys(pubs).forEach(function (s) { filtresMapa.pub[s] = false; });
  // Temes: comencen tots a false (cap filtre aplicat). Activar-ne un mostra
  // únicament els elements d'aquell tema.
  temes.forEach(function (t) { filtresMapa.tema[t.slug] = false; });

  if (mapaEl && L && elementsMapa.length > 0) {

    // ── Tema visual ──────────────────────────────────────────────────────
    // Whitelist de temes vàlids (els del tiles): un valor aliè a la URL no
    // ha de generar classes arbitràries ni trencar classList.add (i el mapa).
    var temaBrut = (new URLSearchParams(window.location.search).get('tema') || 'a').toLowerCase();
    var tema = ['a', 'b', 'c'].indexOf(temaBrut) !== -1 ? temaBrut : 'a';
    var contenidor = document.getElementById('mapa-contenidor');
    if (contenidor) contenidor.classList.add('tema-' + tema);
    document.documentElement.classList.add('tema-' + tema);

    document.querySelectorAll('.proposta-btn').forEach(function (btn) {
      if (btn.getAttribute('data-tema') === tema) btn.classList.add('actiu');
    });

    // ── Tile layers ──────────────────────────────────────────────────────
    var STADIA_ATTR = '&copy; <a href="https://stadiamaps.com/" target="_blank">Stadia Maps</a> &copy; <a href="https://www.openstreetmap.org/copyright" target="_blank">OpenStreetMap</a>';
    var tiles = {
      a: 'https://tiles.stadiamaps.com/tiles/alidade_smooth/{z}/{x}/{y}{r}.png',
      b: 'https://tiles.stadiamaps.com/tiles/alidade_smooth_dark/{z}/{x}/{y}{r}.png',
      c: 'https://tiles.stadiamaps.com/tiles/outdoors/{z}/{x}/{y}{r}.png'
    };

    // zoomSnap: 0 permet que fitBounds triï un zoom fraccionari i que tots els
    // punts quedin ajustats al màxim (sense l'espai que deixa l'arrodoniment
    // a nivell enter de zoom).
    var map = L.map(mapaEl, { scrollWheelZoom: false, gestureHandling: true, zoomSnap: 0 });
    L.tileLayer(tiles[tema] || tiles.a, {
      attribution: STADIA_ATTR,
      maxZoom: 20,
      updateWhenZooming: false
    }).addTo(map);

    // ── Marcadors ────────────────────────────────────────────────────────
    function markerOpts(color, radius) {
      var r = radius || 6;
      if (tema === 'b') return { radius: r, fillColor: color, color: color, weight: 0, opacity: 0, fillOpacity: 0.92 };
      if (tema === 'c') return { radius: r + 1, fillColor: color, color: '#fff', weight: 2, opacity: 1, fillOpacity: 0.9 };
      return { radius: r, fillColor: color, color: '#fff', weight: 1.5, opacity: 1, fillOpacity: 0.85 };
    }

    function colorPub(slug) {
      return (pubs[slug] && pubs[slug].color) ? pubs[slug].color : '#888';
    }

    // Offset per separar els cercles d'un punt amb múltiples publicacions.
    // A prop del centre perquè es percebin com un sol punt doble.
    var MULTI_OFFSET = 0.000018;

    function offsetsPerComptar(n) {
      if (n <= 1) return [[0, 0]];
      if (n === 2) return [[-MULTI_OFFSET, 0], [MULTI_OFFSET, 0]];
      if (n === 3) return [[-MULTI_OFFSET, MULTI_OFFSET * 0.6], [MULTI_OFFSET, MULTI_OFFSET * 0.6], [0, -MULTI_OFFSET * 0.8]];
      var offsets = [];
      for (var i = 0; i < n; i++) {
        var angle = (i / n) * Math.PI * 2;
        offsets.push([Math.cos(angle) * MULTI_OFFSET, Math.sin(angle) * MULTI_OFFSET]);
      }
      return offsets;
    }

    // R3/M3 — els punts que pertanyen a més d'un plànol es pinten amb un sol
    // pin partit en meitats (2 plànols) o en pastís (3 o més), amb els colors
    // dels seus plànols (Xavi, qüestionari 21/10, confirmat el 21/12/2026:
    // «serien pastissos de diversos colors»). Abans era una prova darrere de
    // ?pins=multicolor; ara és el comportament de sempre.
    var patronsPins = {};
    function fillMulti(slugs) {
      var id = 'pin-' + slugs.join('--').replace(/[^a-z0-9-]/gi, '');
      patronsPins[id] = slugs.map(colorPub);
      return 'url(#' + id + ')';
    }
    function creaPatronsPins() {
      var svg = mapaEl.querySelector('.leaflet-overlay-pane svg');
      if (!svg) return;
      if (svg.querySelector('defs.pins-multicolor')) return; // ja els ha creat
      var NS = 'http://www.w3.org/2000/svg';
      var defs = document.createElementNS(NS, 'defs');
      defs.setAttribute('class', 'pins-multicolor');
      Object.keys(patronsPins).forEach(function (id) {
        var colors = patronsPins[id];
        var pat = document.createElementNS(NS, 'pattern');
        pat.setAttribute('id', id);
        pat.setAttribute('width', '1');
        pat.setAttribute('height', '1');
        pat.setAttribute('patternContentUnits', 'objectBoundingBox');
        var n = colors.length;
        colors.forEach(function (col, i) {
          var a0 = (i / n) * Math.PI * 2 - Math.PI / 2;
          var a1 = ((i + 1) / n) * Math.PI * 2 - Math.PI / 2;
          var d = 'M0.5,0.5 L' + (0.5 + Math.cos(a0)) + ',' + (0.5 + Math.sin(a0)) +
            ' A1,1 0 ' + ((a1 - a0) > Math.PI ? 1 : 0) + ',1 ' + (0.5 + Math.cos(a1)) + ',' + (0.5 + Math.sin(a1)) + ' Z';
          var path = document.createElementNS(NS, 'path');
          path.setAttribute('d', d);
          path.setAttribute('fill', col);
          pat.appendChild(path);
        });
        defs.appendChild(pat);
      });
      svg.insertBefore(defs, svg.firstChild);
    }

    var allMarkers = [];
    elementsMapa.forEach(function (p) {
      var lat = parseFloat(p.lat);
      var lng = parseFloat(p.long);
      var publis = (p.publicacions && p.publicacions.length) ? p.publicacions : [null];
      var offsets = offsetsPerComptar(publis.length);
      var circles = [];
      var featureGroup = L.featureGroup();

      if (publis.length > 1) {
        var cm = L.circleMarker([lat, lng], markerOpts(fillMulti(publis), 7));
        cm._pubSlug = publis[0];
        circles.push(cm);
        featureGroup.addLayer(cm);
        publis = [];
      }
      publis.forEach(function (pubSlug, idx) {
        var color = pubSlug ? colorPub(pubSlug) : '#888';
        var off = offsets[idx] || [0, 0];
        var c = L.circleMarker([lat + off[1], lng + off[0]], markerOpts(color));
        c._pubSlug = pubSlug;
        circles.push(c);
        featureGroup.addLayer(c);
      });

      var popupEl = document.createElement('div');
      var popupLink = document.createElement('a');
      popupLink.href = p.url;
      popupLink.textContent = p.title;
      popupEl.appendChild(popupLink);
      if (p.adreca) {
        var popupAdr = document.createElement('span');
        popupAdr.className = 'leaflet-popup-adreca';
        popupAdr.textContent = p.adreca;
        popupEl.appendChild(popupAdr);
      }
      featureGroup.bindPopup(popupEl);
      featureGroup._dades = p;
      featureGroup.on('popupopen', function (e) {
        // Enllaça amb el color del cercle concret que s'ha clicat (si el punt
        // pertany a diversos mapes), perquè la fitxa s'obri amb la identitat
        // visual del mapa que s'estava mirant.
        var slug = e.layer && e.layer._pubSlug;
        if (slug) {
          var hex = colorPub(slug).replace('#', '');
          var sep = p.url.indexOf('?') === -1 ? '?' : '&';
          popupLink.href = p.url + sep + 'color=' + encodeURIComponent(hex);
        } else {
          popupLink.href = p.url;
        }
        if (window.goatcounter && window.goatcounter.count) {
          window.goatcounter.count({ path: 'mapa-click' + p.url, title: p.title });
        }
      });
      allMarkers.push(featureGroup);
    });

    // ── Zoom inicial ─────────────────────────────────────────────────────
    var group = L.featureGroup(allMarkers).addTo(map);
    map.whenReady(function () { setTimeout(creaPatronsPins, 0); });

    // ── Accessibilitat: marcadors navegables per teclat ──────────────────
    // Cada circleMarker rep tabindex, role i aria-label; Enter/Espai obre
    // el popup (WCAG 2.1 AA §2.1.1, informe 30/8 §2.2).
    allMarkers.forEach(function (fg) {
      var dades = fg._dades;
      if (!dades) return;
      fg.eachLayer(function (layer) {
        if (!layer._path) return;
        var el = layer._path;
        el.setAttribute('tabindex', '0');
        el.setAttribute('role', 'button');
        el.setAttribute('aria-label', dades.title + (dades.adreca ? ', ' + dades.adreca : ''));
        el.addEventListener('keydown', function (e) {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            fg.openPopup();
          }
        });
      });
    });

    // Staticrypt carrega el CSS asíncronament: el contenidor pot tenir
    // amplada 0 fins que el CSS s'aplica. Esperem que tingui una amplada
    // real (> 200px) abans de fer fitBounds, per evitar tiles parcials.
    // Marge del primer ajust: 8px al mapa general. Les pàgines que volen més
    // aire (fitxa d'arquitecte, 6/11) el declaren amb window.MAPA_PADDING.
    var MAPA_PADDING = parseInt(window.MAPA_PADDING, 10);
    if (!(MAPA_PADDING >= 0)) MAPA_PADDING = 8;
    function fitMap() {
      map.invalidateSize();
      if (allMarkers.length === 1) {
        map.setView(allMarkers[0].getBounds().getCenter(), 16);
      } else if (allMarkers.length > 1) {
        map.fitBounds(group.getBounds(), { padding: [MAPA_PADDING, MAPA_PADDING] });
      }
    }
    function fitWhenReady(attempt) {
      if (attempt > 20) { fitMap(); return; } // màxim 4s, llavors forcem
      if (mapaEl.offsetWidth > 200) {
        fitMap();
      } else {
        setTimeout(function () { fitWhenReady(attempt + 1); }, 200);
      }
    }
    fitWhenReady(0);

    // ── Botó de pantalla completa ────────────────────────────────────────
    // En dispositius tàctils s'usa sempre el pseudo-fullscreen CSS: evita el
    // missatge del navegador ("arrosega des de la part superior…") que tapa
    // els botons de navegació quan s'invoca la Fullscreen API nativa.
    var isTouchDevice = ('ontouchstart' in window) || (navigator.maxTouchPoints > 0);
    var nativeFs = !isTouchDevice && !!(document.fullscreenEnabled || document.webkitFullscreenEnabled);
    var pseudoFs = false;

    // En pantalla completa, el gestureHandling ja no és necessari: l'usuari
    // ha maximitzat el mapa deliberadament i pot fer zoom i desplaçar-se
    // directament (roda del ratolí i un sol dit al mòbil).
    function setGestureMode(fullscreen) {
      if (map.gestureHandling && map.gestureHandling.disable) {
        if (fullscreen) { map.gestureHandling.disable(); map.scrollWheelZoom.enable(); }
        else            { map.gestureHandling.enable();  map.scrollWheelZoom.disable(); }
      }
    }

    var SVG_EXPAND   = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3H5a2 2 0 0 0-2 2v3m18 0V5a2 2 0 0 0-2-2h-3m0 18h3a2 2 0 0 0 2-2v-3M3 16v3a2 2 0 0 0 2 2h3"/></svg>';
    var SVG_COMPRESS = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3v3a2 2 0 0 1-2 2H3m18 0h-3a2 2 0 0 1-2-2V3m0 18v-3a2 2 0 0 1 2-2h3M3 16h3a2 2 0 0 1 2 2v3"/></svg>';

    var fsCtrl = L.control({ position: 'topleft' });
    fsCtrl.onAdd = function () {
      var btn = L.DomUtil.create('button', 'mapa-btn-fs');
      btn.setAttribute('aria-label', 'Pantalla completa');
      btn.setAttribute('title', 'Pantalla completa');

      function isFs() {
        if (nativeFs) return document.fullscreenElement === mapaEl || document.webkitFullscreenElement === mapaEl;
        return pseudoFs;
      }
      function updateIcon() {
        btn.innerHTML = isFs() ? SVG_COMPRESS : SVG_EXPAND;
        btn.setAttribute('aria-label', isFs() ? 'Sortir de pantalla completa' : 'Pantalla completa');
        btn.setAttribute('title', isFs() ? 'Sortir de pantalla completa' : 'Pantalla completa');
      }
      updateIcon();

      L.DomEvent.on(btn, 'click', function (e) {
        L.DomEvent.stopPropagation(e);
        if (nativeFs) {
          if (isFs()) {
            (document.exitFullscreen || document.webkitExitFullscreen).call(document);
          } else {
            (mapaEl.requestFullscreen || mapaEl.webkitRequestFullscreen).call(mapaEl);
          }
        } else {
          pseudoFs = !pseudoFs;
          mapaEl.classList.toggle('mapa-pseudo-fs', pseudoFs);
          updateIcon();
          setGestureMode(pseudoFs);
          setTimeout(function () { map.invalidateSize(); }, 100);
        }
      });

      function onFsChange() { updateIcon(); setGestureMode(isFs()); setTimeout(function () { map.invalidateSize(); }, 100); }
      mapaEl.addEventListener('fullscreenchange', onFsChange);
      mapaEl.addEventListener('webkitfullscreenchange', onFsChange);

      return btn;
    };
    fsCtrl.addTo(map);

    // ── Botó de geolocalització ──────────────────────────────────────────
    // Errors de geolocalització (timeout, posició no disponible) són sovint
    // transitoris — un segon intent immediat resol la majoria de casos sense
    // que l'usuari hagi de tornar a clicar. maximumAge permet reaprofitar
    // una ubicació recent en lloc de forçar sempre una lectura nova.
    if ('geolocation' in navigator) {
      var geoBtnLabel = 'Centrar al meu lloc';
      var geoCtrl = L.control({ position: 'bottomright' });
      var geoBtn;
      var geoReintentant = false;

      function localitza() {
        map.locate({ setView: true, maxZoom: 17, timeout: 10000, maximumAge: 60000 });
      }

      geoCtrl.onAdd = function () {
        geoBtn = L.DomUtil.create('button', 'mapa-btn-geo');
        geoBtn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><line x1="12" y1="2" x2="12" y2="6"/><line x1="12" y1="18" x2="12" y2="22"/><line x1="2" y1="12" x2="6" y2="12"/><line x1="18" y1="12" x2="22" y2="12"/></svg>';
        geoBtn.setAttribute('aria-label', geoBtnLabel);
        geoBtn.setAttribute('title', geoBtnLabel);
        L.DomEvent.on(geoBtn, 'click', function (e) {
          L.DomEvent.stopPropagation(e);
          geoReintentant = false;
          geoBtn.setAttribute('title', 'Cercant la teva ubicació…');
          geoBtn.classList.add('mapa-btn-geo--cercant');
          localitza();
        });
        return geoBtn;
      };
      geoCtrl.addTo(map);

      var userMarker = null;
      var userAccuracy = null;

      map.on('locationfound', function (e) {
        geoReintentant = false;
        geoBtn.classList.remove('mapa-btn-geo--cercant');
        geoBtn.setAttribute('title', geoBtnLabel);
        if (userMarker) { map.removeLayer(userMarker); }
        if (userAccuracy) { map.removeLayer(userAccuracy); }
        userMarker = L.circleMarker(e.latlng, {
          radius: 7, fillColor: '#2563eb', color: '#fff', weight: 2, opacity: 1, fillOpacity: 1
        }).addTo(map).bindPopup('Ets aquí (aproximadament)');
        userAccuracy = L.circle(e.latlng, { radius: e.accuracy, color: '#2563eb', weight: 1, fillOpacity: 0.08 }).addTo(map);
      });

      map.on('locationerror', function (e) {
        var motiu = (e && e.message) ? e.message : 'Error desconegut';
        console.error('Geolocalització:', motiu);

        if (!geoReintentant) {
          // Primer intent fallit: reintenta un cop en silenci abans de
          // rendir-se — molts errors (timeout, posició no disponible) es
          // resolen sols a la segona lectura.
          geoReintentant = true;
          localitza();
          return;
        }

        geoReintentant = false;
        geoBtn.classList.remove('mapa-btn-geo--cercant');
        geoBtn.setAttribute('title', 'No s\'ha pogut obtenir la ubicació: ' + motiu + '. Comprova que tens la localització activada.');
        geoBtn.classList.add('mapa-btn-geo--error');
        setTimeout(function () {
          geoBtn.setAttribute('title', geoBtnLabel);
          geoBtn.classList.remove('mapa-btn-geo--error');
        }, 5000);
      });
    }

    // ── Filtrar mapa ─────────────────────────────────────────────────────
    // Opacitats: en seleccionar un plànol o un tema, només es veuen els seus
    // punts i la resta desapareixen (decisió de Xavi, 30/9/2026).
    var OPACITAT_RESSALTADA = tema === 'b' ? { opacity: 0, fillOpacity: 0.92 }
                            : tema === 'c' ? { opacity: 1, fillOpacity: 0.9 }
                                           : { opacity: 1, fillOpacity: 0.85 };
    var OPACITAT_ATENUADA   = { opacity: 0, fillOpacity: 0 };

    function setOpacity(markerGroup, opacity, actiu) {
      markerGroup.eachLayer(function (layer) {
        if (layer.setStyle) layer.setStyle(opacity);
        // Els punts filtrats (amagats) no han de rebre clics ni focus:
        // si no, es poden clicar per accident punts invisibles (Xavi, 9/10).
        if (layer._path) {
          layer._path.classList.toggle('leaflet-interactive', actiu);
          if (actiu) {
            layer._path.setAttribute('tabindex', '0');
            layer._path.removeAttribute('aria-hidden');
          } else {
            layer._path.setAttribute('tabindex', '-1');
            layer._path.setAttribute('aria-hidden', 'true');
          }
        }
      });
    }

    function filtraMapa() {
      var hiHaPubs = Object.values(filtresMapa.pub).some(Boolean);
      var hiHaTemes = temes.some(function (t) { return filtresMapa.tema[t.slug]; });

      allMarkers.forEach(function (m) {
        var p = m._dades;

        // Filtre per publicació
        var actiuPerPub = true;
        if (hiHaPubs) {
          actiuPerPub = p.publicacions && p.publicacions.some(function (pub) { return filtresMapa.pub[pub]; });
        }

        // Filtre per tema transversal
        var actiuPerTema = true;
        if (hiHaTemes) {
          actiuPerTema = p.temes_transversals && p.temes_transversals.some(function (t) { return filtresMapa.tema[t]; });
        }

        // Filtre per cerca (text, època, arquitecte)
        var actiuPerCerca = !cercaActivaGlobal() || coincideixCerca(p);

        var ressaltat = actiuPerPub && actiuPerTema && actiuPerCerca;
        if (cercaActivaGlobal()) {
          setOpacity(m, ressaltat ? OPACITAT_RESSALTADA : { opacity: 0, fillOpacity: 0 }, ressaltat);
        } else {
          setOpacity(m, ressaltat ? OPACITAT_RESSALTADA : OPACITAT_ATENUADA, ressaltat);
        }
      });

      // Actualitzar estat dels botons de publicació
      filtreMapa.querySelectorAll('[data-pub]').forEach(function (btn) {
        var slug = btn.getAttribute('data-pub');
        var actiu = !!filtresMapa.pub[slug];
        btn.classList.toggle('actiu', actiu);
        btn.style.opacity = actiu ? '1' : '0.45';
      });

      // Actualitzar estat del botó "Tots/Cap"
      var totsBtn = filtreMapa.querySelector('.filtre-tots');
      if (totsBtn) {
        var algunaActiva = Object.values(filtresMapa.pub).some(Boolean);
        totsBtn.classList.toggle('actiu', !algunaActiva);
        totsBtn.style.opacity = !algunaActiva ? '1' : '0.45';
        var totsLabel = totsBtn.querySelector('.filtre-tots-label');
        if (totsLabel) totsLabel.textContent = algunaActiva ? 'Cap ' : 'Tots ';
      }

      // Actualitzar estat dels botons de temes transversals
      var hiHaAlgunTemaActiu = temes.some(function (t) { return filtresMapa.tema[t.slug]; });
      filtreMapa.querySelectorAll('[data-tema]').forEach(function (btn) {
        var slug = btn.getAttribute('data-tema');
        var actiu = !!filtresMapa.tema[slug];
        btn.classList.toggle('actiu', actiu);
        btn.style.opacity = (!hiHaAlgunTemaActiu || actiu) ? '1' : '0.4';
      });

      // Actualitzar estat dels botons de col·lecció
      filtreMapa.querySelectorAll('[data-col]').forEach(function (btn) {
        var slug = btn.getAttribute('data-col');
        var actiu = filtresMapa.col === slug;
        btn.classList.toggle('actiu', actiu);
        btn.style.opacity = (!filtresMapa.col || actiu) ? '1' : '0.4';
      });
    }

    function ajustaCerca(llista) {
      var fgs = [];
      allMarkers.forEach(function (m) { if (llista.indexOf(m._dades) >= 0) fgs.push(m); });
      if (!fgs.length) return;
      if (fgs.length === 1) { map.setView(fgs[0].getBounds().getCenter(), Math.max(map.getZoom(), 15)); }
      else { map.fitBounds(L.featureGroup(fgs).getBounds(), { padding: [40, 40] }); }
    }
    mapaFiltra = filtraMapa;
    mapaAjusta = ajustaCerca;

    // ── Construir filtres de mapa ────────────────────────────────────────
    if (filtreMapa) {
      // Publicacions
      var pubsGrup = document.createElement('div');
      pubsGrup.className = 'filtre-grup';
      pubsGrup.setAttribute('role', 'group');
      pubsGrup.setAttribute('aria-labelledby', 'filtre-pub-label');
      var pubsLabel = document.createElement('span');
      pubsLabel.id = 'filtre-pub-label';
      pubsLabel.className = 'filtre-grup-label';
      pubsLabel.textContent = 'Publicacions';
      pubsGrup.appendChild(pubsLabel);
      var pubsBtns = document.createElement('div');
      pubsBtns.className = 'filtre-botos';

      var btnTots = document.createElement('button');
      btnTots.className = 'filtre-btn filtre-tots actiu';
      var btnTotsLabel = document.createElement('span');
      btnTotsLabel.className = 'filtre-tots-label';
      btnTotsLabel.textContent = 'Cap ';
      btnTots.appendChild(btnTotsLabel);
      var btnTotsCount = document.createElement('span');
      btnTotsCount.className = 'filtre-btn-count';
      btnTotsCount.textContent = '(' + totsElsElements.length + ')';
      btnTots.appendChild(btnTotsCount);
      btnTots.addEventListener('click', function () {
        var algunaActiva = Object.values(filtresMapa.pub).some(Boolean);
        // Si n'hi ha alguna activa, desactivem totes (tornem a l'estat inicial).
        // Si cap no està activa, activem totes.
        var nouEstat = !algunaActiva;
        Object.keys(filtresMapa.pub).forEach(function (s) { filtresMapa.pub[s] = nouEstat; });
        filtresMapa.col = null; // surt del mode col·lecció
        filtraMapa();
      });
      pubsBtns.appendChild(btnTots);

      // Precomputar nombre d'elements per publicació
      var comptesPerPub = {};
      elementsMapa.forEach(function (p) {
        (p.publicacions || []).forEach(function (s) {
          comptesPerPub[s] = (comptesPerPub[s] || 0) + 1;
        });
      });

      // Ordre de les etiquetes: per any d'edició (Xavi, 21/12/2026). L'ordre
      // arriba de list.html (window.PUBLICACIONS_ORDRE); si faltés algun slug,
      // es queda al final en l'ordre de les claus.
      var ordrePubs = (window.PUBLICACIONS_ORDRE || []).filter(function (s) { return pubs[s]; });
      Object.keys(pubs).forEach(function (s) { if (ordrePubs.indexOf(s) < 0) ordrePubs.push(s); });
      ordrePubs.forEach(function (slug) {
        var wrap = document.createElement('div');
        wrap.className = 'filtre-btn-wrap';
        wrap.style.setProperty('--pub-color', pubs[slug].color || '#888');

        var btn = document.createElement('button');
        btn.setAttribute('data-pub', slug);
        btn.className = 'filtre-btn';

        // Parteix el títol en dos línies per ". " (separador editorial natural)
        var titol = pubs[slug].titol || slug;
        var dotIdx = titol.indexOf('. ');
        var l1text = dotIdx > 0 ? titol.slice(0, dotIdx + 1) : titol;
        var l2text = dotIdx > 0 ? titol.slice(dotIdx + 2) : null;

        var n = comptesPerPub[slug] || 0;
        var textWrap = document.createElement('span');
        textWrap.className = 'filtre-btn-text';

        var l1 = document.createElement('span');
        l1.textContent = l1text;
        textWrap.appendChild(l1);

        if (l2text) {
          var l2 = document.createElement('span');
          l2.className = 'filtre-btn-l2';
          l2.textContent = l2text;
          if (n) {
            var c2 = document.createElement('span');
            c2.className = 'filtre-btn-count';
            c2.textContent = ' (' + n + ')';
            l2.appendChild(c2);
          }
          textWrap.appendChild(l2);
        } else if (n) {
          var c1 = document.createElement('span');
          c1.className = 'filtre-btn-count';
          c1.textContent = ' (' + n + ')';
          l1.appendChild(c1);
        }

        btn.appendChild(textWrap);
        btn.addEventListener('click', function () {
          filtresMapa.pub[slug] = !filtresMapa.pub[slug];
          filtresMapa.col = null; // tocar una publicació individual surt del mode col·lecció
          filtraMapa();
          if (window.goatcounter && window.goatcounter.count) {
            window.goatcounter.count({ path: 'mapa-filtre-pub/' + slug, title: 'Filtre pub: ' + slug });
          }
        });
        wrap.appendChild(btn);

        if (pubs[slug].url) {
          var info = document.createElement('a');
          info.className = 'filtre-btn-info';
          info.href = pubs[slug].url;
          var infoLabel = 'Veure la pàgina de "' + titol + '"';
          info.setAttribute('aria-label', infoLabel);
          info.setAttribute('title', infoLabel);
          info.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>';
          var srInfo = document.createElement('span');
          srInfo.className = 'sr-only';
          srInfo.textContent = infoLabel;
          info.appendChild(srInfo);
          info.addEventListener('click', function (e) {
            e.stopPropagation();
            if (window.goatcounter && window.goatcounter.count) {
              window.goatcounter.count({ path: 'mapa-info-pub/' + slug, title: 'Info pub: ' + slug });
            }
          });
          wrap.appendChild(info);
          // Només els botons amb el cercle d'informació porten el cantó dret pla
          // enganxat a la rodona; la resta (col·leccions, temes) són rodons als
          // dos cantons (Xavi, 21/12/2026).
          wrap.classList.add('amb-info');
        }

        pubsBtns.appendChild(wrap);
      });
      pubsGrup.appendChild(pubsBtns);
      filtreMapa.appendChild(pubsGrup);

      // Col·leccions (filtra les publicacions per agrupació temàtica).
      // Clicar una col·lecció encén les publicacions del grup i apaga la
      // resta (pubs + temes). Excloent: només una col·lecció activa alhora.
      if (cols.length > 0) {
        var colsGrup = document.createElement('div');
        colsGrup.className = 'filtre-grup';
        colsGrup.setAttribute('role', 'group');
        colsGrup.setAttribute('aria-labelledby', 'filtre-col-label');
        var colsLabel = document.createElement('span');
        colsLabel.id = 'filtre-col-label';
        colsLabel.className = 'filtre-grup-label';
        colsLabel.textContent = 'Filtrar publicacions per col·lecció';
        colsGrup.appendChild(colsLabel);
        var colsBtns = document.createElement('div');
        colsBtns.className = 'filtre-botos';
        var COL_GRIS = '#5a5a5a';
        cols.forEach(function (c) {
          var wrap = document.createElement('span');
          wrap.className = 'filtre-btn-wrap';
          var btn = document.createElement('button');
          btn.setAttribute('data-col', c.slug);
          btn.className = 'filtre-btn';
          btn.style.setProperty('--pub-color', COL_GRIS);
          btn.textContent = c.titol || c.slug;
          btn.addEventListener('click', function () {
            if (filtresMapa.col === c.slug) {
              // Re-clicar la col·lecció activa: sortir del mode col·lecció
              filtresMapa.col = null;
              Object.keys(filtresMapa.pub).forEach(function (s) { filtresMapa.pub[s] = false; });
            } else {
              // Activar aquesta col·lecció: clear everything + encén les seves pubs
              filtresMapa.col = c.slug;
              Object.keys(filtresMapa.pub).forEach(function (s) { filtresMapa.pub[s] = false; });
              (c.pubs || []).forEach(function (s) {
                if (filtresMapa.pub.hasOwnProperty(s)) filtresMapa.pub[s] = true;
              });
              temes.forEach(function (t) { filtresMapa.tema[t.slug] = false; });
            }
            filtraMapa();
            if (window.goatcounter && window.goatcounter.count) {
              window.goatcounter.count({ path: 'mapa-filtre-col/' + c.slug, title: 'Filtre col·lecció: ' + c.slug });
            }
          });
          wrap.appendChild(btn);
          colsBtns.appendChild(wrap);
        });
        colsGrup.appendChild(colsBtns);
        filtreMapa.appendChild(colsGrup);
      }

      // Temes transversals
      if (temes.length > 0) {
        var temesGrup = document.createElement('div');
        temesGrup.className = 'filtre-grup';
        temesGrup.setAttribute('role', 'group');
        temesGrup.setAttribute('aria-labelledby', 'filtre-temes-label');
        var temesLabel = document.createElement('span');
        temesLabel.id = 'filtre-temes-label';
        temesLabel.className = 'filtre-grup-label';
        temesLabel.textContent = 'Temes transversals';
        temesGrup.appendChild(temesLabel);
        var temesBtns = document.createElement('div');
        var TEMA_GRIS = '#5a5a5a';
        temesBtns.className = 'filtre-botos';
        var temesInfo = document.createElement('div');
        temesInfo.className = 'tema-info-wrap';
        temes.forEach(function (t) {
          var wrap = document.createElement('span');
          wrap.className = 'filtre-btn-wrap';
          var btn = document.createElement('button');
          btn.setAttribute('data-tema', t.slug);
          btn.className = 'filtre-btn';
          // M5 (Xavi 21/10): els temes transversals no tenen color propi → gris.
          btn.style.setProperty('--pub-color', TEMA_GRIS);
          btn.textContent = t.titol || t.slug;
          btn.addEventListener('click', function () {
            filtresMapa.tema[t.slug] = !filtresMapa.tema[t.slug];
            filtraMapa();
            if (window.goatcounter && window.goatcounter.count) {
              window.goatcounter.count({ path: 'mapa-filtre-tema/' + t.slug, title: 'Filtre tema: ' + t.slug });
            }
          });
          wrap.appendChild(btn);
          if (t.url) {
            // R2 — en lloc del botó (i), enllaç a la pàgina del tema.
            var info = document.createElement('a');
            info.className = 'filtre-btn-info filtre-btn-info--tema';
            info.href = t.url;
            var infoLabel = 'Pàgina del tema "' + (t.titol || t.slug) + '"';
            info.setAttribute('aria-label', infoLabel);
            info.setAttribute('title', infoLabel);
            info.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>';
            wrap.appendChild(info);
          } else if (t.info) {
            var info = document.createElement('button');
            info.type = 'button';
            info.className = 'filtre-btn-info filtre-btn-info--tema';
            var infoLabel = 'Informació sobre "' + (t.titol || t.slug) + '"';
            info.setAttribute('aria-label', infoLabel);
            info.setAttribute('title', infoLabel);
            info.setAttribute('aria-expanded', 'false');
            info.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>';
            var panell = document.createElement('div');
            panell.className = 'tema-info';
            panell.hidden = true;
            panell.style.setProperty('--pub-color', TEMA_GRIS);
            panell.textContent = t.info;
            info.addEventListener('click', function (e) {
              e.stopPropagation();
              var obert = !panell.hidden;
              temesInfo.querySelectorAll('.tema-info').forEach(function (p) { p.hidden = true; });
              temesInfo.querySelectorAll('.filtre-btn-info').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
              if (!obert) { panell.hidden = false; info.setAttribute('aria-expanded', 'true'); }
              if (window.goatcounter && window.goatcounter.count) {
                window.goatcounter.count({ path: 'mapa-info-tema/' + t.slug, title: 'Info tema: ' + t.slug });
              }
            });
            wrap.appendChild(info);
            temesInfo.appendChild(panell);
          }
          // Igual que els botons de publicacions: quan el botó porta el cercle
          // d'informació al costat, el conjunt és una sola peça arrodonida al
          // començament del títol i al final de la (i) (Joan, 22/12/2026).
          if (wrap.querySelector('.filtre-btn-info')) wrap.classList.add('amb-info');
          temesBtns.appendChild(wrap);
        });
        temesGrup.appendChild(temesBtns);
        if (temesInfo.children.length) temesGrup.appendChild(temesInfo);
        filtreMapa.appendChild(temesGrup);
      }
    }

    // ── Pre-filtre per URL: ?pub=slug (des de les fitxes al mapa) ─────────
    var urlPub = new URLSearchParams(window.location.search).get('pub');
    if (urlPub && filtresMapa.pub.hasOwnProperty(urlPub)) {
      Object.keys(filtresMapa.pub).forEach(function (s) { filtresMapa.pub[s] = false; });
      filtresMapa.pub[urlPub] = true;
      filtraMapa();
    }
  }

  // ══════════════════════════════════════════════════════════════════════════
  //  SECCIÓ 2: FILTRES DE CERCA + LLISTAT ALFABÈTIC
  // ══════════════════════════════════════════════════════════════════════════

  var cercaFiltres = document.getElementById("cerca-filtres");
  var llistatIndex = document.getElementById("llistat-index");
  var llistatGrups = document.getElementById("llistat-grups");

  // Estat dels filtres de cerca
  var grupPer = window.LLISTAT_GRUP || 'lletra'; // 'lletra' o 'any'

  var filtresCerca = {
    texte: '',
    decada: '',
    arquitecte: ''
  };

  // Recollir dades úniques per als selectors
  var decadesSet = {};
  var arquitectesSet = {};
  totsElsElements.forEach(function (p) {
    if (p.any) {
      var any = parseInt(p.any);
      if (!isNaN(any)) {
        var decada = Math.floor(any / 10) * 10;
        decadesSet[decada] = true;
      }
    }
    if (p.arquitectes && p.arquitectes.length) {
      p.arquitectes.forEach(function (a) { arquitectesSet[a] = true; });
    }
  });
  var decades = Object.keys(decadesSet).sort();
  var arquitectes = Object.keys(arquitectesSet).sort();

  // ── Construir filtres de cerca ─────────────────────────────────────────
  if (cercaFiltres) {
    var controls = document.createElement('div');
    controls.className = 'filtre-controls';

    // Cerca
    var cercaGrup = document.createElement('div');
    cercaGrup.className = 'filtre-grup';
    var cercaLabel = document.createElement('label');
    cercaLabel.className = 'filtre-grup-label';
    cercaLabel.textContent = 'Cerca';
    cercaLabel.htmlFor = 'cerca-input';
    cercaGrup.appendChild(cercaLabel);
    var cercaInput = document.createElement('input');
    cercaInput.id = 'cerca-input';
    cercaInput.type = 'text';
    cercaInput.placeholder = "Nom d'element...";
    cercaInput.className = 'filtre-input';
    var cercaDebounce = null;
    cercaInput.addEventListener('input', function () {
      var val = this.value.toLowerCase();
      clearTimeout(cercaDebounce);
      cercaDebounce = setTimeout(function () { filtresCerca.texte = val; aplicaCerca(); }, 160);
    });
    cercaGrup.appendChild(cercaInput);
    controls.appendChild(cercaGrup);

    // Època
    if (decades.length > 0) {
      var decadaGrup = document.createElement('div');
      decadaGrup.className = 'filtre-grup';
      var decadaLabel = document.createElement('label');
      decadaLabel.className = 'filtre-grup-label';
      decadaLabel.textContent = 'Dècada';
      decadaLabel.htmlFor = 'cerca-decada';
      decadaGrup.appendChild(decadaLabel);
      var decadaSelect = document.createElement('select');
      decadaSelect.id = 'cerca-decada';
      decadaSelect.className = 'filtre-select';
      var optTotes = document.createElement('option');
      optTotes.value = '';
      optTotes.textContent = 'Totes';
      decadaSelect.appendChild(optTotes);
      decades.forEach(function (d) {
        var opt = document.createElement('option');
        opt.value = d;
        opt.textContent = d + 's';
        decadaSelect.appendChild(opt);
      });
      decadaSelect.addEventListener('change', function () {
        filtresCerca.decada = this.value;
        aplicaCerca();
      });
      decadaGrup.appendChild(decadaSelect);
      controls.appendChild(decadaGrup);
    }

    // Arquitecte
    if (arquitectes.length > 0) {
      var arqGrup = document.createElement('div');
      arqGrup.className = 'filtre-grup';
      var arqLabel = document.createElement('label');
      arqLabel.className = 'filtre-grup-label';
      arqLabel.textContent = 'Arquitectes';
      arqLabel.htmlFor = 'cerca-arquitecte';
      arqGrup.appendChild(arqLabel);
      var arqSelect = document.createElement('select');
      arqSelect.id = 'cerca-arquitecte';
      arqSelect.className = 'filtre-select';
      var optTots = document.createElement('option');
      optTots.value = '';
      optTots.textContent = 'Tots';
      arqSelect.appendChild(optTots);
      arquitectes.forEach(function (a) {
        var opt = document.createElement('option');
        opt.value = a;
        opt.textContent = a;
        arqSelect.appendChild(opt);
      });
      arqSelect.addEventListener('change', function () {
        filtresCerca.arquitecte = this.value;
        aplicaCerca();
      });
      arqGrup.appendChild(arqSelect);
      controls.appendChild(arqGrup);
    }

    cercaFiltres.appendChild(controls);

    var resultatsEl = document.createElement('div');
    resultatsEl.className = 'cerca-resultats';
    resultatsEl.hidden = true;
    resultatsEl.setAttribute('aria-live', 'polite');
    cercaFiltres.appendChild(resultatsEl);

    // Cerca enllaçable: /mapa/?cerca=...
    var urlCerca = new URLSearchParams(window.location.search).get('cerca');
    if (urlCerca) {
      cercaInput.value = urlCerca;
      filtresCerca.texte = urlCerca.toLowerCase();
      aplicaCerca();
    }
  }


  function cercaActivaGlobal() {
    if (!filtresCerca) return false;
    return !!(filtresCerca.texte || filtresCerca.decada || filtresCerca.arquitecte);
  }

  function coincideixCerca(p) {
    if (filtresCerca.texte) {
      var t = (p.title || '').toLowerCase();
      if (t.indexOf(filtresCerca.texte) === -1) return false;
    }
    if (filtresCerca.decada) {
      var any = parseInt(p.any);
      if (isNaN(any) || String(Math.floor(any / 10) * 10) !== filtresCerca.decada) return false;
    }
    if (filtresCerca.arquitecte) {
      if (!p.arquitectes || p.arquitectes.indexOf(filtresCerca.arquitecte) === -1) return false;
    }
    return true;
  }

  function esc(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function pintaResultats(llista) {
    if (!resultatsEl) return;
    if (!cercaActivaGlobal()) { resultatsEl.hidden = true; resultatsEl.innerHTML = ''; return; }
    resultatsEl.hidden = false;
    var MAX = 30;
    var visibles = llista.slice(0, MAX);
    var html = '<p class="cerca-resultats-comptador">' + llista.length + (llista.length === 1 ? ' element' : ' elements') + '</p>';
    html += '<ul class="cerca-resultats-llista">';
    visibles.forEach(function (p) {
      var pubs = (p.publicacions || []).map(function (slug) {
        var pub = (window.PUBLICACIONS || {})[slug];
        return '<span class="cerca-resultat-xip" style="--pub-color:' + esc(pub ? pub.color : '#888') + '">' + esc(pub ? pub.titol : slug) + '</span>';
      }).join('');
      html += '<li><a class="cerca-resultat" href="' + esc(p.url) + '">' +
        '<span class="cerca-resultat-titol">' + esc(p.title) + '</span>' +
        '<span class="cerca-resultat-meta">' + pubs +
        (p.adreca ? '<span class="cerca-resultat-adreca">' + esc(p.adreca) + '</span>' : '') +
        '</span></a></li>';
    });
    html += '</ul>';
    if (llista.length > MAX) html += '<p class="cerca-resultats-mes">Es mostren els primers ' + MAX + ' resultats.</p>';
    resultatsEl.innerHTML = html;
  }

  function aplicaCerca() {
    var llista = totsElsElements.filter(coincideixCerca);
    pintaResultats(llista);
    if (mapaFiltra) mapaFiltra();
    if (cercaActivaGlobal() && mapaAjusta) {
      var ambCoords = llista.filter(function (p) {
        var lat = parseFloat(p.lat), lng = parseFloat(p.long);
        return isFinite(lat) && isFinite(lng) && !(lat === 0 && lng === 0);
      });
      mapaAjusta(ambCoords);
    }
  }

  // Ordre oficial dels 10 districtes de Barcelona
  var ORDRE_DISTRICTES = [
    'Ciutat Vella', 'Eixample', 'Sants-Montjuïc', 'Les Corts',
    'Sarrià-Sant Gervasi', 'Gràcia', 'Horta-Guinardó',
    'Nou Barris', 'Sant Andreu', 'Sant Martí'
  ];

  // Zones del plànol de mercats (estructura del plànol en paper)
  var ORDRE_ZONES_MERCATS = [
    'Ciutat Vella', 'Eixample',
    'Antics municipis', 'Sants', 'Sarrià', 'Sant Gervasi', 'Gràcia',
    'Sant Martí de Provençals', 'Horta', 'Sant Andreu',
    'Nous barris', 'Mercats no alimentaris'
  ];

  // Sub-zones que s'agrupa sota "Antics municipis" al llistat de mercats
  var SUB_ZONES_ANTICS_MUNICIPIS = [
    'Sants', 'Sarrià', 'Sant Gervasi', 'Gràcia',
    'Sant Martí de Provençals', 'Horta', 'Sant Andreu'
  ];

  // ── Construir llistat (alfabètic, per any o per districte) ───────────
  function construeixLlistat() {
    if (!llistatGrups) return;

    // T08: mode pla per a la pàgina d'arquitecte — llista única, sense
    // etiquetes d'any ni acordions (cap clic addicional).
    if (grupPer === 'plana') {
      llistatGrups.innerHTML = '';
      var plans = totsElsElements.slice().sort(function (a, b) {
        return a.title.localeCompare(b.title, 'ca');
      });
      var llistaPlana = buildLlistatUl('llistat-pla', plans);
      llistaPlana.classList.add('llistat-incrustat');
      llistatGrups.appendChild(llistaPlana);
      return;
    }

    var grups = {};
    var ordreClaus = [];

    if (grupPer === 'any') {
      // Agrupar per any, ordenat cronològicament
      totsElsElements.forEach(function (p) {
        var clau = p.any ? String(p.any) : 'sense-any';
        if (!grups[clau]) { grups[clau] = []; ordreClaus.push(clau); }
        grups[clau].push(p);
      });
      ordreClaus.sort(function (a, b) {
        var na = parseInt(a), nb = parseInt(b);
        if (isNaN(na) && isNaN(nb)) return 0;
        if (isNaN(na)) return 1;
        if (isNaN(nb)) return -1;
        return na - nb;
      });
    } else if (grupPer === 'districte') {
      // Agrupar per districte, ordenat per ordre oficial de Barcelona
      totsElsElements.forEach(function (p) {
        // Biblioteques fora de la Xarxa: apartat propi al final (Xavi, 30/12/2026)
        var clau = p.fora_xarxa ? 'Altres biblioteques'
          : (p.districte ? String(p.districte) : 'sense-districte');
        if (!grups[clau]) { grups[clau] = []; ordreClaus.push(clau); }
        grups[clau].push(p);
      });
      // Ordenar grups per ordre oficial; els desconeguts al final
      ordreClaus.sort(function (a, b) {
        var ia = ORDRE_DISTRICTES.indexOf(a);
        var ib = ORDRE_DISTRICTES.indexOf(b);
        if (a === 'sense-districte') return 1;
        if (b === 'sense-districte') return -1;
        if (ia === -1 && ib === -1) return a.localeCompare(b, 'ca');
        if (ia === -1) return 1;
        if (ib === -1) return -1;
        return ia - ib;
      });
      // Ordenar elements dins de cada grup alfabèticament per títol
      ordreClaus.forEach(function (clau) {
        grups[clau].sort(function (a, b) {
          return a.title.localeCompare(b.title, 'ca');
        });
      });
    } else if (grupPer === 'zona') {
      // Agrupar per zona del plànol en paper (mercats)
      totsElsElements.forEach(function (p) {
        var clau = p.zona ? String(p.zona) : 'sense-zona';
        if (!grups[clau]) { grups[clau] = []; ordreClaus.push(clau); }
        grups[clau].push(p);
      });
      ordreClaus.sort(function (a, b) {
        var ia = ORDRE_ZONES_MERCATS.indexOf(a);
        var ib = ORDRE_ZONES_MERCATS.indexOf(b);
        if (a === 'sense-zona') return 1;
        if (b === 'sense-zona') return -1;
        if (ia === -1 && ib === -1) return a.localeCompare(b, 'ca');
        if (ia === -1) return 1;
        if (ib === -1) return -1;
        return ia - ib;
      });
      // Ordenar elements dins de cada grup per ordre del plànol (camp 'ordre'),
      // desempat alfabètic; elements sense ordre, al final
      ordreClaus.forEach(function (clau) {
        grups[clau].sort(function (a, b) {
          var oa = parseInt(a.ordre, 10), ob = parseInt(b.ordre, 10);
          if (isNaN(oa)) oa = 999999;
          if (isNaN(ob)) ob = 999999;
          if (oa !== ob) return oa - ob;
          return a.title.localeCompare(b.title, 'ca');
        });
      });
    } else {
      // Agrupar per primera lletra
      totsElsElements.forEach(function (p) {
        var clau = p.title.charAt(0).toUpperCase();
        if (!/^[A-Z]$/.test(clau)) clau = '#';
        if (!grups[clau]) { grups[clau] = []; ordreClaus.push(clau); }
        grups[clau].push(p);
      });
      ordreClaus.sort();
    }

    // Index de lletres (sols en mode alfabètic)
    if (llistatIndex) {
      llistatIndex.innerHTML = '';
      if (grupPer !== 'any' && grupPer !== 'zona') {
        ordreClaus.forEach(function (clau) {
          if (clau === '#') return;
          var link = document.createElement('a');
          link.href = '#grup-' + clau;
          link.className = 'llistat-lletra';
          link.setAttribute('data-lletra', clau);
          link.innerHTML = clau + '<span class="llistat-lletra-count">' + grups[clau].length + '</span>';
          llistatIndex.appendChild(link);
        });
      }
    }

    // Grups
    llistatGrups.innerHTML = '';

    var SVG_FLETXA = '<svg class="llistat-grup-fletxa" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"/></svg>';

    // Crea la llista <ul> d'elements (fulles de l'acordió)
    function buildLlistatUl(cosId, elements) {
      var llista = document.createElement('ul');
      llista.id = cosId;
      llista.className = 'llistat-grup-elements';
      llista.setAttribute('role', 'list');

      elements.forEach(function (p) {
        var li = document.createElement('li');
        li.className = 'llistat-element';
        li.setAttribute('data-title', p.title.toLowerCase());
        li.setAttribute('data-any', p.any || '');
        li.setAttribute('data-arquitectes', (p.arquitectes || []).join(','));

        var a = document.createElement('a');
        a.href = p.url;
        if (window.PUBLICACIO_COLOR) {
          var sepLlista = a.href.indexOf('?') === -1 ? '?' : '&';
          a.href += sepLlista + 'color=' + encodeURIComponent(window.PUBLICACIO_COLOR.replace('#', ''));
        }
        a.className = 'llistat-element-link';

        var titolEl = document.createElement('span');
        titolEl.className = 'llistat-element-titol';
        titolEl.textContent = p.title;
        a.appendChild(titolEl);

        var metaEl = document.createElement('span');
        metaEl.className = 'llistat-element-meta';
        if (p.adreca) {
          var adrEl = document.createElement('span');
          adrEl.className = 'llistat-element-adreca';
          adrEl.textContent = p.adreca;
          metaEl.appendChild(adrEl);
        }
        if (grupPer !== 'any' && grupPer !== 'plana' && p.any) {
          var anyEl = document.createElement('span');
          anyEl.className = 'llistat-element-any';
          anyEl.textContent = String(p.any);
          metaEl.appendChild(anyEl);
        }
        a.appendChild(metaEl);
        li.appendChild(a);

        // Arquitectes amb enllaç a la pàgina de cada arquitecte
        if (p.arquitectes && p.arquitectes.length) {
          var arqsEl = document.createElement('span');
          arqsEl.className = 'llistat-element-arquitectes';
          var arqUrls = p.arquitectes_urls || [];
          p.arquitectes.forEach(function (aName, idx) {
            if (idx > 0) arqsEl.appendChild(document.createTextNode(', '));
            /* URL calculada per Hugo (urlize), no reproduïda en JS: evita
               desajustos amb noms accentuats o amb puntuació poc habitual.
               Si no arriba cap URL (p. ex. un nom sense fitxa), el nom es
               mostra com a text: abans enllaçava a /arquitectes/ i confonia
               (Xavi, 16/11 — pàgina de Joan Amigó i Barriga). */
            var urlArq = arqUrls[idx];
            var arqLink;
            if (urlArq) {
              arqLink = document.createElement('a');
              arqLink.href = urlArq;
            } else {
              arqLink = document.createElement('span');
              arqLink.className = 'llistat-element-arquitecte llistat-element-arquitecte--sense-enllac';
            }
            arqLink.textContent = aName;
            if (!arqLink.className) arqLink.className = 'llistat-element-arquitecte';
            arqsEl.appendChild(arqLink);
          });
          li.appendChild(arqsEl);
        }

        if (grupPer !== 'any' && grupPer !== 'plana' && p.publicacions && p.publicacions.length) {
          var pubsEl = document.createElement('span');
          pubsEl.className = 'llistat-element-pubs';
          p.publicacions.forEach(function (slug) {
            var c = (pubs[slug] && pubs[slug].color) ? pubs[slug].color : '#888';
            var dot = document.createElement('span');
            dot.className = 'llistat-element-pub';
            dot.style.background = c;
            pubsEl.appendChild(dot);
          });
          li.appendChild(pubsEl);
        }

        llista.appendChild(li);
      });
      return llista;
    }

    // Crea un sub-acordió per a una sub-zona d'Antics municipis
    function buildSubGrup(subZona) {
      var els = grups[subZona];
      var subGrup = document.createElement('div');
      subGrup.className = 'llistat-grup';
      subGrup.id = 'grup-' + subZona.replace(/\s/g, '_');
      var subCosId = 'grup-cos-' + subZona.replace(/\s/g, '_');
      var subCap = document.createElement('button');
      subCap.className = 'llistat-grup-capsalera';
      subCap.setAttribute('aria-expanded', 'false');
      subCap.setAttribute('aria-controls', subCosId);
      subCap.innerHTML =
        '<span class="llistat-grup-any">' + subZona + '</span>' +
        '<span class="llistat-grup-count">' + els.length + ' element' + (els.length !== 1 ? 's' : '') + '</span>' +
        SVG_FLETXA;
      var subLlista = buildLlistatUl(subCosId, els);
      if (grupPer !== 'lletra') {   // desplegat per defecte als plànols (Xavi, 19/11)
        subCap.setAttribute('aria-expanded', 'true');
        subGrup.classList.add('obert');
        subLlista.style.maxHeight = '9999px';
      }
      subCap.addEventListener('click', function () {
        var expanded = this.getAttribute('aria-expanded') === 'true';
        this.setAttribute('aria-expanded', String(!expanded));
        subGrup.classList.toggle('obert', !expanded);
        subLlista.style.maxHeight = expanded ? '' : '9999px';
      });
      subGrup.appendChild(subCap);
      subGrup.appendChild(subLlista);
      return subGrup;
    }

    var anticsMunicisRendered = false;

    ordreClaus.forEach(function (clau) {
      var elements = grups[clau];

      // Zona mode: sub-zones niuades sota el grup pare "Antics municipis"
      if (grupPer === 'zona') {
        var esSubZona = SUB_ZONES_ANTICS_MUNICIPIS.indexOf(clau) !== -1;
        var esAnticsMunicis = clau === 'Antics municipis';

        if (esSubZona || esAnticsMunicis) {
          if (anticsMunicisRendered) return;
          anticsMunicisRendered = true;

          var subZonesPresents = SUB_ZONES_ANTICS_MUNICIPIS.filter(function (z) { return !!grups[z]; });
          var directElems = grups['Antics municipis'] || [];
          var totalElems = directElems.length + subZonesPresents.reduce(function (s, z) { return s + grups[z].length; }, 0);

          var parentGrup = document.createElement('div');
          parentGrup.className = 'llistat-grup';
          parentGrup.id = 'grup-Antics_municipis';
          var parentCosId = 'grup-cos-Antics_municipis';
          var parentCap = document.createElement('button');
          parentCap.className = 'llistat-grup-capsalera';
          parentCap.setAttribute('aria-expanded', 'false');
          parentCap.setAttribute('aria-controls', parentCosId);
          parentCap.innerHTML =
            '<span class="llistat-grup-any">Antics municipis</span>' +
            '<span class="llistat-grup-count">' + totalElems + ' element' + (totalElems !== 1 ? 's' : '') + '</span>' +
            SVG_FLETXA;

          var parentCos = document.createElement('div');
          parentCos.id = parentCosId;
          parentCos.className = 'llistat-grup-elements';

          if (directElems.length > 0) {
            parentCos.appendChild(buildLlistatUl(parentCosId + '-direct', directElems));
          }
          subZonesPresents.forEach(function (subZona) {
            parentCos.appendChild(buildSubGrup(subZona));
          });

          // Als plànols els grups surten desplegats (Xavi, 19/11): plegats són massa clics.
          if (grupPer !== 'lletra') {
            parentCap.setAttribute('aria-expanded', 'true');
            parentGrup.classList.add('obert');
            parentCos.style.maxHeight = '9999px';
          }

          parentCap.addEventListener('click', function () {
            var expanded = this.getAttribute('aria-expanded') === 'true';
            this.setAttribute('aria-expanded', String(!expanded));
            parentGrup.classList.toggle('obert', !expanded);
            parentCos.style.maxHeight = expanded ? '' : '9999px';
          });

          parentGrup.appendChild(parentCap);
          parentGrup.appendChild(parentCos);
          llistatGrups.appendChild(parentGrup);
          return;
        }
      }

      // Rendering estàndard per a la resta de grups
      var grup = document.createElement('div');
      grup.className = 'llistat-grup';
      grup.id = 'grup-' + clau;

      var cosId = 'grup-cos-' + clau;

      var capsalera = document.createElement('button');
      capsalera.className = 'llistat-grup-capsalera';
      capsalera.setAttribute('aria-expanded', 'false');
      capsalera.setAttribute('aria-controls', cosId);

      if (grupPer === 'any') {
        var etiquetaAny = clau === 'sense-any' ? 'Data desconeguda' : clau;
        capsalera.innerHTML =
          '<span class="llistat-grup-any">' + etiquetaAny + '</span>' +
          '<span class="llistat-grup-count">' + elements.length + ' element' + (elements.length !== 1 ? 's' : '') + '</span>' +
          SVG_FLETXA;
      } else if (grupPer === 'districte') {
        var etiquetaDistricte = clau === 'sense-districte' ? 'Sense districte' : clau;
        capsalera.innerHTML =
          '<span class="llistat-grup-any">' + etiquetaDistricte + '</span>' +
          '<span class="llistat-grup-count">' + elements.length + ' element' + (elements.length !== 1 ? 's' : '') + '</span>' +
          SVG_FLETXA;
      } else if (grupPer === 'zona') {
        var etiquetaZona = clau === 'sense-zona' ? 'Sense zona' : clau;
        capsalera.innerHTML =
          '<span class="llistat-grup-any">' + etiquetaZona + '</span>' +
          '<span class="llistat-grup-count">' + elements.length + ' element' + (elements.length !== 1 ? 's' : '') + '</span>' +
          SVG_FLETXA;
      } else {
        capsalera.innerHTML =
          '<span class="llistat-grup-lletra">' + clau + '</span>' +
          '<span class="llistat-grup-count">' + elements.length + ' elements</span>' +
          SVG_FLETXA;
      }

      var llista = buildLlistatUl(cosId, elements);

      // Desplegats per defecte als plànols (Xavi, 19/11): «preferim que estigui
      // desplegat quan cliques a llistat; si no, són massa clics». A la llista
      // general d'elements (grupPer 'lletra') es queden plegats.
      if (grupPer !== 'lletra') {
        capsalera.setAttribute('aria-expanded', 'true');
        grup.classList.add('obert');
        llista.style.maxHeight = '9999px';
      }

      capsalera.addEventListener('click', function () {
        var expanded = this.getAttribute('aria-expanded') === 'true';
        this.setAttribute('aria-expanded', String(!expanded));
        grup.classList.toggle('obert', !expanded);
        llista.style.maxHeight = expanded ? '' : '9999px';
      });
      grup.appendChild(capsalera);
      grup.appendChild(llista);
      llistatGrups.appendChild(grup);
    });
  }

  // ── Filtrar llistat ────────────────────────────────────────────────────
  function filtraLlistat() {
    // Abast document sencer: els .llistat-element poden viure dins dels
    // acordions de #llistat-grups o incrustats sota els encapçalaments
    // del text explicatiu (mode zona)
    var elements = document.querySelectorAll('.llistat-element');
    var grupsVisibles = {};

    elements.forEach(function (li) {
      var title = li.getAttribute('data-title') || '';
      var any = li.getAttribute('data-any') || '';
      var arquitectes = li.getAttribute('data-arquitectes') || '';
      var visible = true;

      // Cerca per text
      if (filtresCerca.texte && title.indexOf(filtresCerca.texte) === -1) {
        visible = false;
      }

      // Època
      if (visible && filtresCerca.decada && any) {
        var anyNum = parseInt(any);
        if (!isNaN(anyNum)) {
          var decada = Math.floor(anyNum / 10) * 10;
          if (String(decada) !== filtresCerca.decada) visible = false;
        } else {
          visible = false;
        }
      } else if (visible && filtresCerca.decada && !any) {
        visible = false;
      }

      // Arquitecte
      if (visible && filtresCerca.arquitecte) {
        if (arquitectes.indexOf(filtresCerca.arquitecte) === -1) {
          visible = false;
        }
      }

      li.style.display = visible ? '' : 'none';

      // Recollir grups visibles
      if (visible) {
        var grup = li.closest('.llistat-grup');
        if (grup) grupsVisibles[grup.id] = true;
      }
    });

    // Amagar grups sense elements visibles (només els acordions del
    // llistat dinàmic; els de la descripció queden al marge)
    if (llistatGrups) {
      llistatGrups.querySelectorAll('.llistat-grup').forEach(function (grup) {
        var téVisibles = grup.querySelector('.llistat-element:not([style*="display: none"])');
        grup.style.display = téVisibles ? '' : 'none';
      });
    }

    // Llistes incrustades sota encapçalaments (mode zona): amaga les buides
    document.querySelectorAll('.llistat-grup-elements.llistat-incrustat').forEach(function (ul) {
      var téVisibles = ul.querySelector('.llistat-element:not([style*="display: none"])');
      ul.style.display = téVisibles ? '' : 'none';
    });

    // Actualitzar comptadors de l'índex
    if (llistatIndex) {
      llistatIndex.querySelectorAll('.llistat-lletra').forEach(function (link) {
        var lletra = link.getAttribute('data-lletra');
        var grupId = 'lletra-' + lletra;
        link.style.opacity = grupsVisibles[grupId] ? '1' : '0.3';
      });
    }
  }

  // ── Acordió de la descripció de publicació ──────────────────────────────
  // Converteix els <h2> del .publicacio-descripcio en seccions plegables.
  // Funciona a les pàgines de publicació (grupPer 'any' o 'districte').
  function construeixDescripcioAccordio() {
    var desc = document.querySelector('.publicacio-descripcio');
    if (!desc) return;
    var h2s = Array.from(desc.querySelectorAll('h2'));
    if (h2s.length === 0) return;

    h2s.forEach(function (h2, i) {
      var grup = document.createElement('div');
      // llistat-grup--seccio: els títols de secció del plànol-guia van en H2
      // (Mar, 24/12/2026), no al tamany dels grups interiors del llistat.
      grup.className = 'llistat-grup llistat-grup--seccio';

      var cosId = 'desc-cos-' + i;

      var btn = document.createElement('button');
      btn.className = 'llistat-grup-capsalera';
      btn.setAttribute('aria-expanded', 'false');
      btn.setAttribute('aria-controls', cosId);
      btn.innerHTML =
        '<span class="llistat-grup-any">' + h2.textContent.trim() + '</span>' +
        '<svg class="llistat-grup-fletxa" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"/></svg>';

      var cos = document.createElement('div');
      cos.id = cosId;
      cos.className = 'llistat-grup-elements';
      cos.style.padding = '0 0 0.5rem';

      // Mou tots els nodes fins al proper h2 dins de cos
      var next = h2.nextSibling;
      while (next && !(next.nodeType === 1 && next.tagName === 'H2')) {
        var toMove = next;
        next = next.nextSibling;
        cos.appendChild(toMove);
      }

      btn.addEventListener('click', function () {
        var expanded = this.getAttribute('aria-expanded') === 'true';
        this.setAttribute('aria-expanded', String(!expanded));
        grup.classList.toggle('obert', !expanded);
        // Valor generós fix (no scrollHeight exacte): aquesta secció pot
        // contenir el llistat dinàmic per any, que canvia d'alçada quan
        // s'obren/tanquen els seus propis grups interiors.
        cos.style.maxHeight = expanded ? '' : '9999px';
      });

      grup.appendChild(btn);
      grup.appendChild(cos);
      h2.parentNode.replaceChild(grup, h2);
    });
  }

  // ── Mode zona: text i llistat units ────────────────────────────────────
  // Col·loca la llista de mercats de cada zona just després del text
  // explicatiu del seu encapçalament (h3) dins del cos de "Llistat";
  // les sub-zones (Sants, Sarrià...) van sota els seus h4.
  // Els grups sense encapçalament coincident es queden al bloc #llistat,
  // que es col·loca al final del cos (comportament de reserva).
  function injectaZonesSotaEncapcalaments(cos, listatEl) {
    function trobaEncapcalament(nom, tag) {
      var caps = cos.querySelectorAll(tag);
      for (var i = 0; i < caps.length; i++) {
        if (caps[i].textContent.trim() === nom) return caps[i];
      }
      return null;
    }

    // Insereix el node després de l'últim contingut que segueix
    // l'encapçalament (text explicatiu), abans del següent encapçalament
    function insereixSota(cap, node) {
      var ultim = cap;
      var seguent = cap.nextElementSibling;
      while (seguent && !/^(H[1-6])$/.test(seguent.tagName)) {
        ultim = seguent;
        seguent = seguent.nextElementSibling;
      }
      ultim.parentNode.insertBefore(node, ultim.nextSibling);
    }

    // Extreu l'<ul> d'un grup i el marca com a incrustat (visible)
    function extreuUl(grup) {
      var ul = grup.querySelector('ul');
      if (!ul) return null;
      ul.classList.add('llistat-incrustat');
      ul.style.maxHeight = '';
      return ul;
    }

    var grupsTop = Array.prototype.slice.call(llistatGrups.children);

    grupsTop.forEach(function (grup) {
      var nomEl = grup.querySelector('.llistat-grup-any');
      if (!nomEl) return;
      var nom = nomEl.textContent.trim();

      if (nom === 'Antics municipis') {
        // Grup pare: elements directes sota l'h3; sub-zones sota els h4
        var capPare = trobaEncapcalament(nom, 'h3');
        var cosPare = grup.querySelector('.llistat-grup-elements');
        var colocat = !!(capPare && cosPare);
        if (colocat) {
          var ulDirecte = cosPare.querySelector(':scope > ul');
          if (ulDirecte) {
            ulDirecte.classList.add('llistat-incrustat');
            insereixSota(capPare, ulDirecte);
          }
          var subGrups = Array.prototype.slice.call(cosPare.querySelectorAll('.llistat-grup'));
          subGrups.forEach(function (sub) {
            var subNomEl = sub.querySelector('.llistat-grup-any');
            if (!subNomEl) { colocat = false; return; }
            var capSub = trobaEncapcalament(subNomEl.textContent.trim(), 'h4');
            if (capSub) {
              var subUl = extreuUl(sub);
              if (subUl) insereixSota(capSub, subUl);
              else colocat = false;
            } else {
              colocat = false;
            }
          });
        }
        if (colocat) grup.parentNode.removeChild(grup);
      } else {
        // Grup estàndard: llista plana sota l'h3
        var cap = trobaEncapcalament(nom, 'h3');
        if (cap) {
          var ul = extreuUl(grup);
          if (ul) {
            insereixSota(cap, ul);
            grup.parentNode.removeChild(grup);
          }
        }
      }
    });

    // Grups restants (sense encapçalament): bloc de reserva al final
    if (llistatGrups.children.length > 0) {
      cos.appendChild(listatEl);
    } else if (listatEl.parentNode) {
      listatEl.parentNode.removeChild(listatEl);
    }
  }

  // ── Inicialitzar ────────────────────────────────────────────────────────
  construeixLlistat();
  if (grupPer === 'any' || grupPer === 'districte' || grupPer === 'zona') {
    construeixDescripcioAccordio();

    // Injecta el llistat dinàmic (#llistat) dins l'acordió amb títol "Llistat"
    var listatEl = document.getElementById('llistat');
    if (listatEl) {
      var descGrups = document.querySelectorAll('.publicacio-descripcio .llistat-grup');
      var listatGrup = null;
      descGrups.forEach(function (g) {
        var title = g.querySelector('.llistat-grup-any');
        if (title && /llistat/i.test(title.textContent.trim())) listatGrup = g;
      });
      if (listatGrup) {
        var listatCos = listatGrup.querySelector('.llistat-grup-elements');
        if (listatCos) {
          listatEl.removeAttribute('aria-hidden');

          if (grupPer === 'zona' && llistatGrups) {
            // Mode zona: cada llista sota el text del seu encapçalament
            injectaZonesSotaEncapcalaments(listatCos, listatEl);
          } else {
            // Resta de modes: tot el bloc al final (comportament anterior)
            listatCos.appendChild(listatEl);
          }
        }
      }
    }

    // La primera secció de la descripció es mostra expandida per defecte
    var primerGrupDesc = document.querySelector('.publicacio-descripcio .llistat-grup');
    if (primerGrupDesc) {
      var primerBtn = primerGrupDesc.querySelector('.llistat-grup-capsalera');
      var primerCos = primerGrupDesc.querySelector('.llistat-grup-elements');
      primerBtn.setAttribute('aria-expanded', 'true');
      primerGrupDesc.classList.add('obert');
      if (primerCos) primerCos.style.maxHeight = '9999px';
    }
  }

  // ── Plànol «en paper» en dues columnes (Xavi, 15/12/2026: opció A) ─────
  // Només als plànols-guia: la marca data-planol-guia la posa únicament la
  // plantilla publicacions/term.html. Els temes transversals i les fitxes
  // d'arquitectes també són article.publicacio, però no l'han de portar
  // (Xavi, 17/12/2026: «allà no s'havia d'aplicar»).
  // A l'esquerra la portada i l'índex de temes (els <h2> del text); a la
  // dreta el mapa i tots els textos desplegats. Índex estret (1:3), sense
  // barra de desplaçament, sense línies entre temes i amb lletra més petita
  // (retocs de Xavi, 19/11). Abans era una prova amb ?columnes=1|2.
  (function duesColumnes() {
    var art = document.querySelector('article.publicacio[data-planol-guia]');
    if (!art) return;

    var grups = art.querySelectorAll('.publicacio-descripcio > .llistat-grup');
    var index = [];
    grups.forEach(function (g, i) {
      g.id = 'tema-' + (i + 1);
      g.classList.add('obert');
      var btn = g.querySelector('.llistat-grup-capsalera');
      var cos = g.querySelector('.llistat-grup-elements');
      if (btn) { btn.setAttribute('aria-expanded', 'true'); btn.disabled = true; }
      if (cos) cos.style.maxHeight = 'none';
      var t = g.querySelector('.llistat-grup-any');
      index.push({ id: g.id, text: t ? t.textContent.trim() : ('Tema ' + (i + 1)) });
    });

    var principal = document.createElement('div');
    principal.className = 'pub2c-principal';
    while (art.firstChild) principal.appendChild(art.firstChild);

    var aside = document.createElement('aside');
    aside.className = 'pub2c-lateral';
    aside.setAttribute('aria-label', 'Índex del plànol-guia');
    var portada = art.getAttribute('data-portada');
    var img = null;
    if (portada) {
      img = document.createElement('img');
      img.src = portada; img.alt = 'Portada del plànol-guia en paper';
      img.className = 'pub2c-portada';
      aside.appendChild(img);
    }
    var nav = document.createElement('nav');
    // Títol del plànol-guia a dalt de l'índex (Xavi, 17/12/2026): així es té
    // present mentre es navega. Va dins del nav perquè acompanya l'índex
    // quan aquest queda enganxat en fer scroll (position: sticky).
    // És un <p> i no un <h2> perquè el títol de la pàgina ja és l'<h1> del
    // capçal i no volem duplicar encapçalaments.
    var titol = null;
    var capcal = principal.querySelector('.publicacio-cap h1');
    if (capcal && capcal.textContent.trim()) {
      titol = document.createElement('p');
      titol.className = 'pub2c-titol';
      titol.textContent = capcal.textContent.trim();
      nav.appendChild(titol);
    }
    var ul = document.createElement('ol');
    ul.className = 'pub2c-index';
    var mapaSec = principal.querySelector('.publicacio-edificis');
    if (mapaSec) { mapaSec.id = 'tema-mapa'; index.unshift({ id: 'tema-mapa', text: 'Mapa' }); }
    var desc = principal.querySelector('.publicacio-descarregues');
    if (desc) { desc.id = 'tema-descarregues'; index.push({ id: 'tema-descarregues', text: 'Descarregar el plànol-guia' }); }
    index.forEach(function (e) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + e.id; a.textContent = e.text;
      li.appendChild(a); ul.appendChild(li);
    });
    nav.appendChild(ul);
    aside.appendChild(nav);

    // El títol només surt quan la portada ja ha sortit de la pantalla (Joan,
    // 17/12/2026): mentre es veu la portada, el títol ja és a la columna de la
    // dreta i no cal repetir-lo. Si no hi ha portada, es mostra sempre.
    if (titol) {
      if (img && 'IntersectionObserver' in window) {
        new IntersectionObserver(function (entrades) {
          aside.classList.toggle('pub2c-titol-visible', !entrades[0].isIntersecting);
        }, { threshold: 0 }).observe(img);
      } else {
        aside.classList.add('pub2c-titol-visible');
      }
    }

    art.classList.add('pub2c');
    art.appendChild(aside);
    art.appendChild(principal);
    if (window.dispatchEvent) window.dispatchEvent(new Event('resize'));
  })();
})();
