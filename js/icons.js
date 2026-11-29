// Small SVG glyphs (24x24 viewBox, stroke icons) for categories. Original drawings.
window.LeonidaIcons = {
  chev:'<path d="M9 6l6 6-6 6"/>',
  star:'<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z" fill="currentColor" stroke="none"/>',
  quest:'<path d="M9 9a3 3 0 1 1 4.2 2.7c-.8.4-1.2 1-1.2 1.8V15"/><circle cx="12" cy="18.5" r="1.2" fill="currentColor" stroke="none"/>',
  flag:'<path d="M6 21V4M6 4h11l-2 4 2 4H6"/>',
  card:'<rect x="6" y="3.5" width="12" height="17" rx="2"/><path d="M9 8h6M9 12h6"/>',
  car:'<path d="M4 16v-3l2-5h12l2 5v3z"/><circle cx="8" cy="16.5" r="1.6" fill="currentColor"/><circle cx="16" cy="16.5" r="1.6" fill="currentColor"/>',
  gun:'<circle cx="12" cy="12" r="7"/><path d="M12 2v5M12 17v5M2 12h5M17 12h5"/>',
  cash:'<path d="M15.5 7.5c-.8-1-2-1.5-3.5-1.5-2 0-3.5 1-3.5 2.6 0 3.6 7.2 2 7.2 5.6 0 1.6-1.6 2.8-3.7 2.8-1.6 0-3-.6-3.8-1.7M12 3.5v17"/>',
  eye:'<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8" fill="currentColor"/>',
  home:'<path d="M4 11l8-7 8 7v9H4z"/><path d="M10 20v-5h4v5"/>',
  pin:'<path d="M12 21s-6-6-6-11a6 6 0 1 1 12 0c0 5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2" fill="currentColor"/>',
  building:'<path d="M5 21V5l7-2v18M12 8l7 2v11M8 8h1M8 12h1M8 16h1M15 13h1M15 17h1"/>',
  check:'<path d="M5 12.5l4.5 4.5L19 7.5"/>',
  layers:'<path d="M12 3l9 5-9 5-9-5zM3 13l9 5 9-5"/>',
  search:'<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
  sun:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  moon:'<path d="M20.5 13.5A8.5 8.5 0 1 1 10.5 3.5a6.6 6.6 0 0 0 10 10z"/>',
  menu:'<path d="M4 7h16M4 12h16M4 17h16"/>',
  filter:'<path d="M3 6h18M6 12h12M10 18h4"/>',
  close:'<path d="M6 6l12 12M18 6L6 18"/>',
};
window.LeonidaIcon = (name, size=18) => `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${window.LeonidaIcons[name]||window.LeonidaIcons.pin}</svg>`;
