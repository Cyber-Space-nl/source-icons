(function () {
  'use strict';
  // The CSS and font live next to this script, on jsDelivr or your own server.
  var script = document.currentScript;
  if (!script || !script.src) return;
  var cssUrl = new URL('source-icons.css', script.src).href;
  var fontUrl = new URL('source-icons.woff2', script.src).href;

  // Preload the font once. crossorigin matches the browser's font request.
  var fontLoaded = Array.prototype.some.call(document.querySelectorAll('link[rel="preload"][as="font"]'), function (link) {
    return link.href === fontUrl;
  });
  if (!fontLoaded) {
    var preload = document.createElement('link');
    preload.rel = 'preload';
    preload.setAttribute('as', 'font');
    preload.type = 'font/woff2';
    preload.crossOrigin = 'anonymous';
    preload.href = fontUrl;
    document.head.appendChild(preload);
  }

  // The stylesheet defines the icon classes and references the same font URL.
  var cssLoaded = Array.prototype.some.call(document.querySelectorAll('link[rel="stylesheet"]'), function (link) {
    return link.href === cssUrl;
  });
  if (!cssLoaded) {
    var stylesheet = document.createElement('link');
    stylesheet.rel = 'stylesheet';
    stylesheet.href = cssUrl;
    document.head.appendChild(stylesheet);
  }
}());
