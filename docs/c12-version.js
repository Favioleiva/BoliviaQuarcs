(() => {
  const data = window.C12_RELEASE;
  if (!data) return;
  const wrap = document.createElement('div');
  wrap.className = 'c12-version';
  wrap.innerHTML = '<span id="releaseVersion"></span> <button type="button" id="c12UpdatesOpen" aria-haspopup="dialog" aria-controls="c12Updates"></button>';
  (document.querySelector('nav') || document.body).append(wrap);
  const dialog = document.createElement('dialog');
  dialog.id = 'c12Updates';
  dialog.setAttribute('aria-labelledby', 'c12UpdatesTitle');
  dialog.innerHTML = '<header><h2 id="c12UpdatesTitle"></h2><button type="button" id="c12UpdatesClose"></button></header><div id="c12History"></div>';
  document.body.append(dialog);
  const footer = document.createElement('p');
  footer.className = 'c12-release-footer';
  const citation = document.createElement('p');
  citation.id = 'c12Citation';
  (document.querySelector('footer') || document.body).append(footer);
  const citationBox = document.createElement('section');
  citationBox.id = 'c15CitationBox';
  citationBox.setAttribute('aria-labelledby', 'c15CitationTitle');
  citationBox.innerHTML = '<div class="c15-cite-content"><h2 id="c15CitationTitle"></h2></div><div class="c15-cite-actions"><button type="button" id="c15CopyCitation"></button><span id="c15CitationStatus" role="status" aria-live="polite"></span></div>';
  citationBox.querySelector('.c15-cite-content').append(citation);
  const topbar = document.querySelector('.topbar');
  if (topbar) topbar.after(citationBox); else document.body.prepend(citationBox);
  const citationStyle = document.createElement('style');
  citationStyle.textContent = '#c15CitationBox{display:flex;align-items:center;justify-content:space-between;gap:18px;margin:12px 28px;padding:13px 17px;border:1px solid #57cabe;border-left:4px solid #57cabe;border-radius:10px;background:#102c2e;color:#e8f5f3}#c15CitationBox .c15-cite-content{min-width:0}#c15CitationTitle{font-size:14px;line-height:1.3;margin:0 0 5px;color:#71e0d2;font-weight:750;letter-spacing:0}#c12Citation{font-size:14px;line-height:1.45;margin:0;overflow-wrap:anywhere}#c12Citation a{color:#8ae5dc;text-decoration:underline}#c15CopyCitation{background:#53cfc1;color:#082323;border:1px solid #8ae5dc;border-radius:7px;padding:9px 13px;font:inherit;font-size:13px;font-weight:700;cursor:pointer;white-space:nowrap}#c15CopyCitation:focus-visible{outline:2px solid white;outline-offset:3px}#c15CitationStatus{font-size:12px;display:block;line-height:1.4;margin-top:4px}.c15-cite-actions{flex-shrink:0}@media(max-width:600px){#c15CitationBox{margin:10px 16px;padding:12px;gap:10px;align-items:flex-start;flex-direction:column}#c15CitationBox .c15-cite-actions{display:flex;align-items:center;gap:10px}#c15CitationStatus{margin:0}}';
  document.head.append(citationStyle);
  function citationText() {
    const en = document.documentElement.lang === 'en';
    return 'Leiva, F. (2026). Bolivia Census Observatory, 1976–2024 (' + (en ? 'Version ' : 'Versión ') + data.release.version + ') [Software]. https://github.com/Favioleiva/BoliviaQuarcs';
  }
  document.getElementById('c15CopyCitation').onclick = async () => {
    let copied = false;
    try { await navigator.clipboard.writeText(citationText()); copied = true; } catch (_) {
      const field = document.createElement('textarea'); field.value = citationText(); field.setAttribute('readonly', ''); field.style.cssText = 'position:fixed;left:-9999px;top:0'; document.body.append(field); field.select();
      try { copied = document.execCommand('copy'); } catch (_) { copied = false; }
      field.remove(); document.getElementById('c15CopyCitation').focus({preventScroll:true});
    }
    const en = document.documentElement.lang === 'en';
    document.getElementById('c15CitationStatus').textContent = copied ? (en ? 'Copied' : 'Copiada') : (en ? 'Select and copy the citation.' : 'Seleccione y copie la cita.');
  };
  const esc = value => String(value ?? '').replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
  function render() {
    const lang = document.documentElement.lang === 'en' ? 'en' : 'es', en = lang === 'en';
    document.getElementById('releaseVersion').textContent = 'v' + data.release.version;
    document.getElementById('c12UpdatesOpen').textContent = en ? 'Updates' : 'Actualizaciones';
    document.getElementById('c12UpdatesTitle').textContent = en ? 'Updates' : 'Actualizaciones';
    document.getElementById('c12UpdatesClose').textContent = en ? 'Close' : 'Cerrar';
    document.getElementById('c12History').innerHTML = data.history.map(h => `<article><h3>${h.version ? 'v' + esc(h.version) + ' · ' : ''}${esc(h['title_' + lang])}</h3><small>${esc(h.date)}</small><ul>${h['changes_' + lang].map(c => '<li>' + esc(c) + '</li>').join('')}</ul></article>`).join('');
    footer.textContent = (en ? 'Bolivia Census Observatory' : 'Observatorio Censal de Bolivia') + ' · v' + data.release.version;
    document.getElementById('c15CitationTitle').textContent = en ? 'How to cite — APA 7' : 'Cómo citar — APA 7';
    document.getElementById('c15CopyCitation').textContent = en ? 'Copy citation' : 'Copiar cita';
    document.getElementById('c15CitationStatus').textContent = '';
    citation.innerHTML = 'Leiva, F. (2026). <i>Bolivia Census Observatory, 1976–2024</i> (' + (en ? 'Version ' : 'Versión ') + esc(data.release.version) + ') [Software]. <a href="https://github.com/Favioleiva/BoliviaQuarcs">https://github.com/Favioleiva/BoliviaQuarcs</a>';
  }
  const opener = document.getElementById('c12UpdatesOpen');
  let pagePosition = {left:0, top:0};
  opener.onclick = () => { pagePosition = {left:scrollX, top:scrollY}; render(); dialog.showModal(); dialog.scrollTop = 0; document.getElementById('c12UpdatesClose').focus({preventScroll:true}); window.scrollTo({...pagePosition, behavior:'instant'}); };
  document.getElementById('c12UpdatesClose').onclick = () => dialog.close();
  dialog.addEventListener('close', () => { opener.focus({preventScroll:true}); window.scrollTo({...pagePosition, behavior:'instant'}); });
  new MutationObserver(render).observe(document.documentElement, {attributes:true, attributeFilter:['lang']});
  render();
})();
